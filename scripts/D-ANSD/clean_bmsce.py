"""D-ANSD cleaner: ANSD BMSCE monthly bulletins -> tidy CSVs.

Usage (from the project folder):
    .venv/bin/python -I scripts/D-ANSD/clean_bmsce.py data/raw/ansd scripts/D-ANSD/download_log.csv data/clean [workers]
Test mode (prints parsed cells, writes nothing; last argument = bulletins to parse):
    .venv/bin/python -I scripts/D-ANSD/clean_bmsce.py data/raw/ansd scripts/D-ANSD/download_log.csv - 2 2023_05,2024_08
Rebuild only the monthly file from the vintages file (no PDF reading):
    .venv/bin/python -I scripts/D-ANSD/clean_bmsce.py --from-vintages data/clean

Reads every data/raw/ansd/bmsce_YYYY_MM.pdf (text-layer PDFs, read with pdfplumber) and writes:
  data/clean/ansd_bmsce_vintages.csv  every value as printed in every bulletin (monthly columns and
                                      year-to-date columns), with bulletin, page, table and row label
  data/clean/ansd_bmsce_monthly.csv   one row per month x series x measure: the value from the most
                                      recently posted bulletin that prints that month (see build_main),
                                      plus the first printed value and the revision between them

Tables used (numbers as printed in the bulletins):
  Tableau 1  exports totals, Valeur FAB (FCFA) and Poids net (kg)
  Tableau 2  imports totals, Valeur CAF (FCFA) and Poids net (kg)
  Tableau 11 exports by grouped product, Valeur FAB (millions de FCFA)
  Tableau 12 exports by grouped product, Poids net (milliers de kg)
  Tableau 15 imports by grouped product, Valeur CAF (millions de FCFA)
  Tableau 16 imports by grouped product, Poids net (milliers de kg)
  Tableau 19 exports by HS chapter, Valeur FAB (millions de FCFA), chapter 27
  Tableau 20 exports by HS chapter, Poids net (milliers de kg), chapter 27
Each table prints five monthly columns: the same month a year earlier, then the last four months
(M-12, M-3, M-2, M-1, M). Column months are read from the header and checked against that pattern.
"""
import csv
import datetime as dt
import os
import re
import sys
import unicodedata
from multiprocessing import Pool

import pdfplumber

ISO3 = "SEN"
SOURCE = "ANSD, Bulletin mensuel des statistiques du commerce exterieur (BMSCE)"
TS = {"vertical_strategy": "lines", "horizontal_strategy": "lines"}

# table key -> (title regex, expected page, flow, measure, unit as printed, valuation)
TABLES = {
    "T1": (r"TABLEAU\s*1\s*:", 7, "export", None, None, "FOB"),
    "T11": (r"TABLEAU\s*11\s*:", 13, "export", "value", "million FCFA", "FOB"),
    "T12": (r"TABLEAU\s*12\s*:", 14, "export", "net_weight", "thousand kg", ""),
    "T15": (r"TABLEAU\s*15\s*:", 17, "import", "value", "million FCFA", "CIF"),
    "T16": (r"TABLEAU\s*16\s*:", 19, "import", "net_weight", "thousand kg", ""),
    "T19": (r"TABLEAU\s*19\s*:", 25, "export", "value", "million FCFA", "FOB"),
    "T20": (r"TABLEAU\s*20\s*:", 27, "export", "net_weight", "thousand kg", ""),
}
TABLE_NAME = {"T1": "Tableau 1", "T2": "Tableau 2", "T11": "Tableau 11", "T12": "Tableau 12",
              "T15": "Tableau 15", "T16": "Tableau 16", "T19": "Tableau 19", "T20": "Tableau 20"}

# grouped-product rows (Tableaux 11, 12, 15, 16): regex on the normalised label -> series stem
# Export labels changed over time. "PRODUITS PETROLIERS" (bulletins to Jul 2025) and
# "AUTRES PRODUITS PETROLIERS" (from Aug 2025) are the same line: petroleum products other than
# crude oil. Crude was never inside it (the Jan 2025 bulletin prints crude for Jan 2024 and leaves the
# Jan 2024 products value unchanged). LNG was inside it until the Jan 2026 bulletin printed LNG
# separately ("GAZ LIQUEFIES NATURELS", later "GAZ NATUREL LIQUEFIE").
OTHER_PP_NAME = ("Petroleum products other than crude oil (and other than LNG when the bulletin "
                 "prints LNG separately)")
PRODUCT_ROWS = [
    (r"^HUILES BRUTES DE PETROLE", "crude_oil", "Crude petroleum oil"),
    (r"^AUTRES PRODUITS PETROLIERS", "other_petroleum_products", OTHER_PP_NAME),
    (r"^PRODUITS PETROLIERS", "other_petroleum_products", OTHER_PP_NAME),
    (r"^GAZ\b.*\bNATUREL", "lng", "Liquefied natural gas"),
    (r"^TOTAL$", "total_check", "Total of the grouped-product table (check only)"),
]
CHAPTER_ROWS = [
    (r"^COMBUSTIBLES MINERAUX", "hs27_mineral_fuels",
     "HS chapter 27, mineral fuels, oils and products of their distillation"),
]

FR_MONTHS = {"janv": 1, "jan": 1, "janvier": 1, "fevr": 2, "fev": 2, "fevrier": 2, "mars": 3,
             "avr": 4, "avril": 4, "mai": 5, "juin": 6, "juil": 7, "juillet": 7, "aout": 8,
             "sept": 9, "sep": 9, "oct": 10, "nov": 11, "dec": 12}
ROLE = ["same_month_previous_year", "month_minus_3", "month_minus_2", "month_minus_1",
        "current_month"]


def norm(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s).strip().upper()


def clean_cell(s):
    return re.sub(r"\s+", " ", (s or "").replace("\xa0", " ").replace(" ", " ")).strip()


def parse_num(s):
    """Number as printed -> (float or None, flag). '-' means exactly zero in the BMSCE."""
    t = clean_cell(s)
    if t == "":
        return None, "blank"
    if t in ("-", "–", "—"):
        return 0.0, "dash_exact_zero"
    t2 = re.sub(r"\s+", "", t).replace(",", ".")
    try:
        v = float(t2)
    except ValueError:
        return None, "unparsed:" + t
    return v, ("printed_0_near_zero" if v == 0 else "")


def parse_month(s):
    """Header cell -> (year, month) or None. Handles 'janv-22', 'janv.-22', 'Mai-23' and Excel serials."""
    t = norm(s).lower().replace(".", "").replace(" ", "")
    m = re.match(r"^([a-z]+)-?(\d{2}|\d{4})$", t)
    if m and m.group(1) in FR_MONTHS:
        y = int(m.group(2))
        return (2000 + y if y < 100 else y, FR_MONTHS[m.group(1)])
    digits = re.sub(r"\s", "", s or "")
    if digits.isdigit() and 36000 < int(digits) < 60000:
        d = dt.date(1899, 12, 30) + dt.timedelta(days=int(digits))
        return (d.year, d.month)
    return None


def add_months(y, m, k):
    i = y * 12 + (m - 1) + k
    return i // 12, i % 12 + 1


def top_text(pdf, i, cache):
    """Text of the top fifth of page i (1-based), where table titles sit. Cached."""
    if i not in cache:
        p = pdf.pages[i - 1]
        cache[i] = p.crop((0, 0, p.width, p.height * 0.2)).extract_text() or ""
    return cache[i]


def find_page(pdf, rx, expected, cache):
    n = len(pdf.pages)
    order = [expected + d for d in (0, 1, -1, 2, -2, 3, -3)] + list(range(1, n + 1))
    seen = set()
    for i in order:
        if i < 1 or i > n or i in seen:
            continue
        seen.add(i)
        if re.search(rx, top_text(pdf, i, cache), re.I):
            return i
    return None


def header_columns(table, bulletin_ym):
    """Find the five monthly columns and the year-to-date columns from the header rows."""
    expected = [add_months(*bulletin_ym, k) for k in (-12, -3, -2, -1, 0)]
    best = None
    for r_i, row in enumerate(table[:3]):
        cols = [(j, parse_month(c), clean_cell(c)) for j, c in enumerate(row)]
        hits = [(j, ym, txt) for j, ym, txt in cols if ym]
        if len(hits) >= 4:
            best = (r_i, row)
            break
    if best is None:
        # fall back to positions 1..5 (label in column 0)
        return [(1 + k, expected[k], "", "no_header_parsed") for k in range(5)], {}
    r_i, row = best
    month_cells = []
    for j, c in enumerate(row):
        ym = parse_month(c)
        if ym:
            month_cells.append((j, ym, clean_cell(c)))
    # a header cell may hold an odd value (e.g. an Excel serial); keep the first five month-like cells
    month_cells = month_cells[:5]
    out = []
    if len(month_cells) == 5:
        for k, (j, ym, txt) in enumerate(month_cells):
            chk = "ok" if ym == expected[k] else "header_%04d-%02d_expected_%04d-%02d" % (ym + expected[k])
            if re.sub(r"\s", "", txt).isdigit():
                chk = "excel_serial_in_header" if ym == expected[k] else chk
            out.append((j, expected[k], txt, chk))
    else:
        # fewer than five month cells: use the position after the label and flag
        for k in range(5):
            out.append((1 + k, expected[k], "", "header_incomplete"))
    # year-to-date columns: look one row below the month header for 4-digit years
    ytd = {}
    if r_i + 1 < len(table):
        for j, c in enumerate(table[r_i + 1]):
            t = clean_cell(c)
            if re.fullmatch(r"20\d\d", t):
                ytd[j] = int(t)
    return out, ytd


def extract_rows(pdf, page_no, patterns, table_key, bulletin_ym, ctx, cache, need):
    """Return list of dict rows for the labels that match patterns on this page, and on the next
    page only if that page continues the same table (no 'TABLEAU n' title at its top) and a
    needed row (set `need`) has not been found yet."""
    out, found = [], set()
    for pg in (page_no, page_no + 1):
        if pg > len(pdf.pages):
            break
        if pg > page_no:
            if need <= found or re.search(r"TABLEAU\s*\d+", top_text(pdf, pg, cache), re.I):
                break
        tables = pdf.pages[pg - 1].extract_tables(TS)
        for t in tables:
            if not t:
                continue
            cols, ytd = header_columns(t, bulletin_ym)
            for row in t:
                label = clean_cell(row[0] if row else "")
                nl = norm(label)
                for rx, stem, name_en in patterns:
                    if stem in found or not re.search(rx, nl):
                        continue
                    found.add(stem)
                    for k, (j, ym, hdr, chk) in enumerate(cols):
                        v, flag = parse_num(row[j] if j < len(row) else "")
                        out.append(dict(ctx, table=TABLE_NAME[table_key], pdf_page=pg,
                                        row_label_fr=label, stem=stem, series_name_en=name_en,
                                        period="%04d-%02d" % ym, period_type="month",
                                        column_role=ROLE[k], header_fr=hdr, header_check=chk,
                                        value_raw=clean_cell(row[j] if j < len(row) else ""),
                                        value=v, flag=flag))
                    for j, yr in ytd.items():
                        v, flag = parse_num(row[j] if j < len(row) else "")
                        end = "%04d-%02d" % (yr, bulletin_ym[1])
                        role = "ytd_current_year" if yr == bulletin_ym[0] else "ytd_previous_year"
                        out.append(dict(ctx, table=TABLE_NAME[table_key], pdf_page=pg,
                                        row_label_fr=label, stem=stem, series_name_en=name_en,
                                        period=end, period_type="ytd_%02d_months" % bulletin_ym[1],
                                        column_role=role, header_fr=str(yr), header_check="",
                                        value_raw=clean_cell(row[j] if j < len(row) else ""),
                                        value=v, flag=flag))
                    break
    return out


SHIFT_FLAG = ("pdf_numbers_printed_one_line_below_label_corrected: numbers taken from the next "
              "line, checked value/weight = printed unit value")


def totals_rows(pdf, page_no, bulletin_ym, ctx, log):
    """Tableaux 1 and 2 sit on one page: exports (Valeur FAB) and imports (Valeur CAF).

    One bulletin (Feb 2025) prints every number one line below its label: the 'Valeur' line is
    empty, the FCFA values sit beside 'Poids Net (Kg)', the weights beside 'VU', the unit values
    beside 'Variation'. When the 'Valeur' line is empty, take values and weights from the next two
    lines, but only if value / weight matches the unit value printed on the line after them (1%)."""
    out = []
    tables = pdf.pages[page_no - 1].extract_tables(TS)
    for t in tables:
        cols, ytd = header_columns(t, bulletin_ym)
        labels = [norm(clean_cell(r[0] if r else "")) for r in t]
        if any(l.startswith("VALEUR FAB") for l in labels):
            flow, tkey, valuation = "export", "T1", "FOB"
        elif any(l.startswith("VALEUR CAF") for l in labels):
            flow, tkey, valuation = "import", "T2", "CIF"
        else:
            continue
        idx = {}
        for i, l in enumerate(labels):
            for k in ("VALEUR", "POIDS NET", "VU", "VARIATION"):
                if l.startswith(k) and k not in idx:
                    idx[k] = i
        month_js = [j for j, *_ in cols]

        def nums(i):
            if i is None:
                return []
            r = t[i]
            return [parse_num(r[j] if j < len(r) else "")[0] for j in month_js]

        val_cells = nums(idx.get("VALEUR"))
        shifted = (sum(v is not None for v in val_cells) == 0
                   and sum(v is not None for v in nums(idx.get("POIDS NET"))) >= 4)
        if shifted:
            v_row, w_row, u_row = idx.get("POIDS NET"), idx.get("VU"), idx.get("VARIATION")
            ok = True
            for v, w, u in zip(nums(v_row), nums(w_row), nums(u_row)):
                if v is None or w in (None, 0) or u in (None, 0) or abs(v / w - u) / u > 0.01:
                    ok = False
            log.append("   %s: numbers printed one line below labels, correction %s" % (
                TABLE_NAME[tkey], "applied (unit values match)" if ok else "NOT applied (check failed)"))
            if not ok:
                continue
            pick = [(v_row, "value", "FCFA", t[idx["VALEUR"]][0]), (w_row, "net_weight", "kg",
                                                                    t[v_row][0])]
        else:
            pick = []
            for i, l in enumerate(labels):
                if l.startswith("VALEUR FAB") or l.startswith("VALEUR CAF"):
                    pick.append((i, "value", "FCFA", t[i][0]))
                elif l.startswith("POIDS NET"):
                    pick.append((i, "net_weight", "kg", t[i][0]))
        for i, measure, unit, true_label in pick:
            row = t[i]
            base = dict(ctx, flow=flow, measure=measure, unit=unit,
                        valuation=valuation if measure == "value" else "",
                        table=TABLE_NAME[tkey], pdf_page=page_no,
                        row_label_fr=clean_cell(true_label),
                        stem="total", series_name_en="Total %ss of goods" % flow)
            for k, (j, ym, hdr, chk) in enumerate(cols):
                v, flag = parse_num(row[j] if j < len(row) else "")
                out.append(dict(base, period="%04d-%02d" % ym, period_type="month",
                                column_role=ROLE[k], header_fr=hdr, header_check=chk,
                                value_raw=clean_cell(row[j] if j < len(row) else ""),
                                value=v, flag=(SHIFT_FLAG + ("; " + flag if flag else ""))
                                if shifted else flag))
            for j, yr in ytd.items():
                v, flag = parse_num(row[j] if j < len(row) else "")
                role = "ytd_current_year" if yr == bulletin_ym[0] else "ytd_previous_year"
                out.append(dict(base, period="%04d-%02d" % (yr, bulletin_ym[1]),
                                period_type="ytd_%02d_months" % bulletin_ym[1],
                                column_role=role, header_fr=str(yr), header_check="",
                                value_raw=clean_cell(row[j] if j < len(row) else ""),
                                value=v, flag=(SHIFT_FLAG + ("; " + flag if flag else ""))
                                if shifted else flag))
    return out


def parse_bulletin(args):
    path, meta = args
    name = os.path.basename(path)
    y, m = int(name[6:10]), int(name[11:13])
    ctx = dict(bulletin="BMSCE %04d-%02d" % (y, m), bulletin_period="%04d-%02d" % (y, m),
               bulletin_file="data/raw/ansd/" + name, source_url=meta.get("url", ""),
               retrieved=meta.get("retrieved", ""))
    rows, log = [], []
    with pdfplumber.open(path) as pdf:
        cache = {}
        pages = {}
        for key, (rx, exp, *_rest) in TABLES.items():
            pages[key] = find_page(pdf, rx, exp, cache)
        log.append("%s pages=%s" % (name, pages))
        if pages["T1"]:
            rows += totals_rows(pdf, pages["T1"], (y, m), ctx, log)
        for key in ("T11", "T12", "T15", "T16"):
            if not pages[key]:
                continue
            _, _, flow, measure, unit, valuation = TABLES[key]
            c = dict(ctx, flow=flow, measure=measure, unit=unit, valuation=valuation)
            got = extract_rows(pdf, pages[key], PRODUCT_ROWS, key, (y, m), c, cache,
                               {"total_check"})
            # which hydrocarbon lines this table prints: tells what "other petroleum products" covers
            printed = sorted({r["stem"] for r in got if r["stem"] in ("crude_oil", "lng")})
            for r in got:
                r["table_prints_separately"] = "+".join(printed) if printed else "none"
            rows += got
        for key in ("T19", "T20"):
            if not pages[key]:
                continue
            _, _, flow, measure, unit, valuation = TABLES[key]
            c = dict(ctx, flow=flow, measure=measure, unit=unit, valuation=valuation)
            rows += extract_rows(pdf, pages[key], CHAPTER_ROWS, key, (y, m), c, cache,
                                 {"hs27_mineral_fuels"})
    stems = sorted({(r["table"], r["stem"]) for r in rows})
    log.append("   found: %s" % stems)
    bad = sorted({r["header_check"] for r in rows if r["header_check"] not in ("", "ok")})
    if bad:
        log.append("   header notes: %s" % bad)
    return rows, log


def series_id(r):
    if r["stem"] == "total":
        return "%ss_total" % r["flow"]
    return "%ss_%s" % (r["flow"], r["stem"])


def std_value(v, unit):
    if v is None:
        return None, ""
    return {"FCFA": (v / 1e9, "billion FCFA"), "million FCFA": (v / 1e3, "billion FCFA"),
            "kg": (v / 1e3, "tonnes"), "thousand kg": (v, "tonnes")}[unit]


def main(raw_dir, log_csv, out_dir, workers=3, only=""):
    meta = {}
    with open(log_csv, newline="") as f:
        for r in csv.DictReader(f):
            meta[os.path.basename(r["file"])] = r
    pdfs = sorted(p for p in os.listdir(raw_dir) if re.fullmatch(r"bmsce_\d{4}_\d{2}\.pdf", p))
    if only:
        keep = set(only.split(","))
        pdfs = [p for p in pdfs if p[6:13] in keep]
    jobs = [(os.path.join(raw_dir, p), meta.get(p, {})) for p in pdfs]
    with Pool(workers) as pool:
        results = pool.map(parse_bulletin, jobs)
    rows = []
    for r, log in results:
        rows += r
        for line in log:
            print(line, flush=True)
    if out_dir == "-":
        # test mode: print the monthly-column rows, write nothing
        for r in rows:
            if r["period_type"] == "month" or r["stem"] == "total":
                print(r["bulletin_period"], r["table"], r["pdf_page"], r["flow"], r["stem"],
                      r["measure"], r["period_type"], r["period"], r["column_role"],
                      repr(r["value_raw"]), r["value"], r["flag"], r["header_fr"],
                      r["header_check"])
        return
    for r in rows:
        r["series"] = series_id(r)
        r["iso3"] = ISO3
        r["source"] = SOURCE
        r["value_std"], r["unit_std"] = std_value(r["value"], r["unit"])
        r["posted_month"] = posted_month(r["source_url"])

    rows.sort(key=lambda r: (r["series"], r["measure"], r["period_type"], r["period"],
                             r["bulletin_period"]))
    with open(os.path.join(out_dir, "ansd_bmsce_vintages.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=VINT_COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    n_main = build_main(rows, out_dir)
    print("vintage rows:", len(rows), "monthly rows:", n_main, flush=True)


VINT_COLS = ["iso3", "series", "series_name_en", "flow", "measure", "period", "period_type",
             "column_role", "value", "unit", "value_std", "unit_std", "valuation",
             "value_raw", "flag", "row_label_fr", "table_prints_separately", "header_fr",
             "header_check", "bulletin", "bulletin_period", "posted_month", "bulletin_file",
             "pdf_page", "table", "source", "source_url", "retrieved"]


def posted_month(url):
    """Month the file was posted on ansd.sn, from the Drupal upload folder in its URL."""
    m = re.search(r"/files/(\d{4}-\d{2})/", url or "")
    return m.group(1) if m else ""


def fmt(v):
    return "" if v is None else ("%.0f" % v if float(v).is_integer() else "%s" % v)


def build_main(rows, out_dir):
    """One row per month x series x measure.

    Latest = the most recently posted bulletin that prints the month (upload month in the URL),
    ties broken by the bulletin's reference month. ANSD re-posted the Jun-Oct 2024 bulletins in
    Jan 2025 and the Oct 2025-Jan 2026 bulletins in Jun 2026, after later bulletins had been
    posted, so posting order and reference-month order differ for a few months. When they
    disagree on the value, version_note says so. First = the earliest bulletin that prints the
    month (its own bulletin from Jan 2023 onward, as posted on 2026-11-09)."""
    groups, checks = {}, {}
    for r in rows:
        if r["period_type"] != "month" or r["value"] is None:
            continue
        if r["series"].endswith("_total_check"):
            checks.setdefault((r["flow"], r["measure"], r["period"]), []).append(r)
            continue
        groups.setdefault((r["series"], r["measure"], r["period"]), []).append(r)
    main_rows = []
    for (s, meas, per), lst in groups.items():
        first = min(lst, key=lambda r: r["bulletin_period"])
        last = max(lst, key=lambda r: (r["posted_month"], r["bulletin_period"]))
        by_ref = max(lst, key=lambda r: r["bulletin_period"])
        rev = ""
        if first["value"] not in (None, 0) and last["value"] is not None:
            rev = round(100.0 * (last["value"] - first["value"]) / first["value"], 3)
        note = ""
        f_def, l_def = first.get("table_prints_separately", ""), last.get("table_prints_separately", "")
        if s.endswith("other_petroleum_products") and f_def != l_def:
            note = ("definition changed between first and latest bulletin: first printed "
                    "separately [%s], latest [%s]" % (f_def, l_def))
        vnote = ""
        if by_ref is not last and abs(by_ref["value"] - last["value"]) > 1e-9 * max(1, abs(last["value"])):
            vnote = ("two posted versions: %s (posted %s) prints %s %s, %s (posted %s, the later "
                     "reference month) prints %s; main value = most recently posted" % (
                         last["bulletin"], last["posted_month"], fmt(last["value"]), last["unit"],
                         by_ref["bulletin"], by_ref["posted_month"], fmt(by_ref["value"])))
        if s in ("exports_total", "imports_total"):
            # the grouped-product tables (11/12, 15/16) end with a TOTAL row in million FCFA or
            # thousand kg; flag bulletins where that TOTAL disagrees with Tableau 1/2 of the SAME
            # bulletin for this month (an inconsistency inside one bulletin, not a revision)
            scale = 1e6 if meas == "value" else 1e3
            own = {x["bulletin_period"]: x["value"] / scale for x in lst}
            odd = sorted({(c["bulletin"], c["table"], c["value"], own[c["bulletin_period"]])
                          for c in checks.get((last["flow"], meas, per), [])
                          if c["bulletin_period"] in own
                          and abs(c["value"] - own[c["bulletin_period"]]) > 0.005 * own[c["bulletin_period"]]})
            if odd:
                u = "million FCFA" if meas == "value" else "thousand kg"
                vnote = (vnote + "; " if vnote else "") + "inside one bulletin the grouped-table " \
                    "TOTAL disagrees with Tableau 1/2: " + ", ".join(
                        "%s %s TOTAL %s vs Tableau 1/2 %s %s" % (b, t, fmt(v), fmt(round(o)), u)
                        for b, t, v, o in odd)
        main_rows.append(dict(
            last, year=int(per[:4]), month=int(per[5:7]), n_vintages=len(lst),
            first_bulletin=first["bulletin"], first_value=first["value"],
            first_is_month_own_bulletin=(first["bulletin_period"] == per),
            revision_pct_latest_vs_first=rev, revision_note=note, version_note=vnote,
            min_value_all_vintages=min(x["value"] for x in lst),
            max_value_all_vintages=max(x["value"] for x in lst)))
    main_cols = ["iso3", "period", "year", "month", "series", "series_name_en", "flow", "measure",
                 "value", "unit", "value_std", "unit_std", "valuation", "row_label_fr",
                 "table_prints_separately", "flag", "bulletin", "posted_month", "bulletin_file",
                 "pdf_page", "table", "column_role", "n_vintages", "first_bulletin", "first_value",
                 "first_is_month_own_bulletin", "revision_pct_latest_vs_first", "revision_note",
                 "version_note", "min_value_all_vintages", "max_value_all_vintages", "source",
                 "source_url", "retrieved"]
    main_rows.sort(key=lambda r: (r["series"], r["measure"], r["period"]))
    with open(os.path.join(out_dir, "ansd_bmsce_monthly.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=main_cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(main_rows)
    return len(main_rows)


def main_from_vintages(out_dir):
    """Rebuild ansd_bmsce_monthly.csv from ansd_bmsce_vintages.csv without re-reading the PDFs."""
    rows = []
    with open(os.path.join(out_dir, "ansd_bmsce_vintages.csv"), newline="") as f:
        for r in csv.DictReader(f):
            for k in ("value", "value_std"):
                r[k] = float(r[k]) if r[k] != "" else None
            r["pdf_page"] = int(r["pdf_page"])
            r["posted_month"] = r.get("posted_month") or posted_month(r["source_url"])
            rows.append(r)
    with open(os.path.join(out_dir, "ansd_bmsce_vintages.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=VINT_COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print("vintage rows:", len(rows), "monthly rows:", build_main(rows, out_dir), flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "--from-vintages":
        # .venv/bin/python -I scripts/D-ANSD/clean_bmsce.py --from-vintages data/clean
        main_from_vintages(sys.argv[2])
    else:
        main(sys.argv[1], sys.argv[2], sys.argv[3],
             int(sys.argv[4]) if len(sys.argv) > 4 else 3,
             sys.argv[5] if len(sys.argv) > 5 else "")
