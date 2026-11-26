#!/usr/bin/env python3
"""F-20261125-7: FDI by sector for Senegal (rubric 6.3, 6.5, 6.6).

One script, several subcommands. Run from the repo root with the project venv in isolated mode
(downloaded files are untrusted data, this script only reads them, it never runs anything from them):

  .venv/bin/python -I scripts/f20261125_7_fdi_sector.py clean data/raw data/clean
      Build data/clean/fdi_sector_flows.csv and data/clean/fdi_sector_stock.csv from the BCEAO PDFs and
      print every cross-check. Fails loudly if a raw file changed (SHA-256) or a check does not hold.

Exploration helpers used to find the data (kept so the search can be repeated):
  search <pdf> <regex> [<regex> ...]   pages (1-based) whose text matches, with a snippet
  page <pdf> <page> [<page> ...]       full pypdf text of pages
  words <pdf> <page>                   page text rebuilt line by line from pdfplumber words
  images <pdf>                         images and text characters per page (spots picture-only tables)
  render <pdf> <page> <out.png> [scale] [left top right bottom]   render a page (or a crop) to PNG
  oecd <csv>                           which OECD FDI economic activities carry values in a download
  distinct <csv> <col> [<col> ...]     distinct values of CSV columns
  info <file> [<file> ...]             bytes, SHA-256 and (for PDFs) page count

What the clean step writes (both files share the same columns):
  fdi_sector_flows.csv  Senegal. Inward FDI in the form of debt instruments (intercompany loans) by sector in 2024,
                        eight sectors plus the total, XOF billions (BCEAO Senegal 2024 report, text PDF p.44 and
                        chart 22 PDF p.45). Plus Senegal's share of WAEMU gross FDI inflows in 2021 and 2022
                        (BCEAO regional reports).
  fdi_sector_stock.csv  WAEMU as a whole (BCEAO publishes no Senegal split). Inward FDI stock by sector at end-2021,
                        end-2022, end-2023 and end-2024, percent of the WAEMU stock, plus the unnamed remainder
                        (computed) and the equity and debt split of the stock (BCEAO regional reports).
"""
import csv
import hashlib
import os
import re
import sys

import pdfplumber
from pypdf import PdfReader


def norm(s):
    return " ".join((s or "").split())


# ---------------------------------------------------------------- exploration helpers
def cmd_search(pdf, patterns):
    reader = PdfReader(pdf)
    regs = [re.compile(p, re.I) for p in patterns]
    for i, page in enumerate(reader.pages, start=1):
        text = norm(page.extract_text())
        for rg in regs:
            for m in rg.finditer(text):
                a, b = max(0, m.start() - 120), min(len(text), m.end() + 160)
                print(f"p.{i} [{rg.pattern}] ...{text[a:b]}...")


def cmd_page(pdf, pages):
    reader = PdfReader(pdf)
    for p in pages:
        print(f"===== PDF page {p} of {len(reader.pages)} =====")
        print(reader.pages[p - 1].extract_text())


def cmd_words(pdf, pno):
    with pdfplumber.open(pdf) as doc:
        page = doc.pages[pno - 1]
        words = page.extract_words(keep_blank_chars=False, use_text_flow=False)
        lines = {}
        for w in words:
            key = round(w["top"] / 3)
            lines.setdefault(key, []).append(w)
        for key in sorted(lines):
            ws = sorted(lines[key], key=lambda w: w["x0"])
            print(f"{ws[0]['top']:7.1f} | " + "  ".join(w["text"] for w in ws))


def cmd_images(pdf):
    with pdfplumber.open(pdf) as doc:
        print(f"{pdf}: {len(doc.pages)} pages")
        for i, page in enumerate(doc.pages, start=1):
            n_img = len(page.images)
            n_chr = len(page.chars)
            big = [im for im in page.images
                   if (im["x1"] - im["x0"]) * (im["bottom"] - im["top"]) > 0.15 * page.width * page.height]
            print(f"p.{i}: images={n_img} big_images={len(big)} chars={n_chr}")


def cmd_render(pdf, pno, out_png, scale=3.0, crop=None):
    """Render one PDF page (1-based) to a PNG for visual checking. crop = (left, top, right, bottom) as page fractions."""
    import pypdfium2 as pdfium
    doc = pdfium.PdfDocument(pdf)
    img = doc[pno - 1].render(scale=scale).to_pil()
    if crop:
        w, h = img.size
        img = img.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
    img.save(out_png)
    print(f"wrote {out_png} ({img.size[0]}x{img.size[1]}) from {pdf} page {pno}")


def cmd_oecd(path):
    """Summarise an OECD FDI csvfilewithlabels download: which economic activities carry values."""
    import pandas as pd
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    print(f"{path}: {len(df)} rows, {df.shape[1]} columns")
    for col in ["ACTIVITY", "MEASURE", "MEASURE_PRINCIPLE", "ACCOUNTING_ENTRY", "TYPE_ENTITY", "FDI_COMP",
                "SECTOR", "COUNTERPART_AREA", "LEVEL_COUNTERPART", "CONF_STATUS", "OBS_STATUS"]:
        if col in df.columns:
            print(f"--- {col}: " + ", ".join(f"{k}={v}" for k, v in df[col].value_counts().items()))
    has = df[df["OBS_VALUE"] != ""]
    print(f"rows with a value: {len(has)}")
    non_total = has[has["ACTIVITY"] != "_T"]
    print(f"rows with a value and ACTIVITY other than _T: {len(non_total)}")
    if len(non_total):
        g = non_total.groupby(["REF_AREA", "MEASURE", "MEASURE_PRINCIPLE", "ACTIVITY"])["TIME_PERIOD"]
        for key, years in g:
            print(key, sorted(years.unique()))
    conf = df[df["CONF_STATUS"] == "C"]
    if len(conf):
        print(f"confidential rows (CONF_STATUS=C): {len(conf)}, of which ACTIVITY other than _T: "
              f"{(conf['ACTIVITY'] != '_T').sum()}")
    if "TIME_PERIOD" in df.columns and len(has):
        print(f"years with a value: {has['TIME_PERIOD'].min()} to {has['TIME_PERIOD'].max()}")


def cmd_distinct(path, cols):
    """Print the distinct values (with counts) of the given columns of a CSV file."""
    import pandas as pd
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    print(f"{path}: {len(df)} rows. Columns: {', '.join(df.columns)}")
    for col in cols:
        vc = df[col].value_counts()
        print(f"--- {col} ({len(vc)} distinct): " + ", ".join(f"{k}={v}" for k, v in vc.items()))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def cmd_info(paths):
    for p in paths:
        extra = ""
        if p.lower().endswith(".pdf"):
            extra = f" pages={len(PdfReader(p).pages)}"
        print(f"{p}: bytes={os.path.getsize(p)} sha256={sha256(p)}{extra}")


# ---------------------------------------------------------------- clean step
N = r"(\d{1,3}(?:[.\s]\d{3})*,\d)"   # French number, e.g. 1.694,6
P = r"(\d{1,2},\d)"                   # French percent value, e.g. 52,6
TODAY_PULL = "2026-11-25"

SEN2024 = {
    "key": "sen2024",
    "rel": "bceao/bceao_bdp_peg_senegal_2024.pdf",
    "url": "https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf",
    "sha256": "ee8e7794d2ad85f337d6c1536edcda973f3f7f322cb3b131e332fdb38a133395",
    "retrieved": "2026-11-07",
    "source": "BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (posted Sept 2026)",
}
REGIONAL = {
    2021: {"rel": "bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2021.pdf",
           "url": "https://www.bceao.int/sites/default/files/2023-09/Rapport%20annuel%20de%20la%20balance%20des%20paiements%20et%20de%20la%20position%20ext%C3%A9rieure%20globale%20r%C3%A9gionales%20-%202021.pdf",
           "sha256": "ed39fcc972586059106c49010838a123eb1bdd2778620b1ba472414c27914b8b"},
    2022: {"rel": "bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2022.pdf",
           "url": "https://www.bceao.int/sites/default/files/2024-08/Rapport-sur-la-balance-des-paiements-regionale-2022.pdf",
           "sha256": "3ddc704a92ae22c24d1a54cafb7b4108869432a8f775799b6089e15c3697a95d"},
    2023: {"rel": "bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2023.pdf",
           "url": "https://cofeb.bceao.int/sites/default/files/2025-10/Rapport_sur_la_Balance_des_Paiements_Regionale_au_titre_de_l-annee_2023.pdf",
           "sha256": "ebce3b876484c4d0c90dca65e8ab5cb8172ab079aab152528804cf66361f93db"},
    2024: {"rel": "bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_2024.pdf",
           "url": "https://www.bceao.int/sites/default/files/inline-files/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%20R%C3%A9gionales%20-%202024_1.pdf",
           "sha256": "51ef11d3299a05dfce4f7da588ac942bdc0abd1ec67e771706ff424749aab426"},
}
for _y, _d in REGIONAL.items():
    _d["retrieved"] = TODAY_PULL
    _d["source"] = f"BCEAO, Balance des paiements et position exterieure globale regionales de l'UEMOA {_y}"

# The six sectors BCEAO names in the 2024 text (PDF p.44). English names are the ones already used in
# data/clean/fdi_by_sector.csv and in the approved FDI motive grouping (DECISIONS.md D8), so that grouping still maps.
TEXT_SECTORS = [
    ("Hydrocarbons", r"des hydrocarbures \(" + N + r" milliards\)", "hydrocarbures"),
    ("Telecommunications services", r"des services de t.l.communications \(" + N + r" milliards\)",
     "services de télécommunications"),
    ("Mining", r"des mines \(" + N + r" milliards\)", "mines"),
    ("Industry", r"de l.industrie \(" + N + r" milliards\)", "industrie"),
    ("Construction", r"de la construction \(" + N + r" milliards\)", "construction"),
    ("Energy", r"de l..nergie \(" + N + r" milliards\)", "énergie"),
]
# Chart 22 of the same report (PDF p.45, printed p.28), "Structure des instruments de dette (IDE) mobilise par le
# secteur prive (en milliards)", is a picture with no text layer. Its eight labels and values were read by eye from
# a render of the page (pypdfium2, scale 6) on 2026-11-25. The checks below hold them to the text: the six sectors
# that also appear in the text must match it exactly, and the eight must add up to the debt-instrument total that
# the text states ("pour s'etablir a 1.694,6 milliards en 2024").
CHART22 = [
    ("Telecommunications services", "Télécommunications", 354.8),
    ("Services", "Services", 33.7),
    ("Hydrocarbons", "Pétrole", 406.3),
    ("Fishing", "Pêche", 94.4),
    ("Mining", "Mines", 298.1),
    ("Industry", "Industrie et Autres", 222.1),
    ("Energy", "Energie", 125.7),
    ("Construction", "Construction", 159.5),
]

WAEMU_SECTOR_EN = [
    ("extractive", "Extractive industries"),
    ("interm", "Financial intermediation, insurance and pensions"),
    ("manufactur", "Manufacturing"),
    ("commerce", "Trade (commerce)"),
    ("transport", "Transport"),
    ("communication", "Communication"),
    ("construction", "Construction"),
]

COLUMNS = ["iso3", "area", "area_name", "year", "time_basis", "measure", "direction", "indicator", "instrument",
           "sector_en", "sector_fr", "sector_fr_other", "value", "unit", "currency", "source", "source_file",
           "source_url", "retrieved", "pdf_page", "printed_page", "table_or_chart", "extraction", "flag", "note"]

CHECKS = []


def check(cond, msg):
    CHECKS.append(("PASS" if cond else "FAIL") + ": " + msg)
    if not cond:
        raise AssertionError(msg)


def num_fr(s):
    return float(s.replace(".", "").replace(" ", "").replace(" ", "").replace(",", "."))


_PDF_CACHE = {}


def load_pdf(raw_dir, spec):
    path = os.path.join(raw_dir, spec["rel"])
    if path not in _PDF_CACHE:
        digest = sha256(path)
        check(digest == spec["sha256"], f"{spec['rel']} SHA-256 matches the manifest ({digest[:16]})")
        reader = PdfReader(path)
        raw = [p.extract_text() or "" for p in reader.pages]
        _PDF_CACHE[path] = (path, raw, [norm(t) for t in raw])
    return _PDF_CACHE[path]


def printed_page(raw_text):
    """The page number printed on the page: a line holding only a number, first looked for at the top or bottom
    of the text, else accepted anywhere if it is the only such line (pypdf can place it mid-text)."""
    lines = [ln.strip() for ln in raw_text.splitlines() if ln.strip()]
    for ln in lines[:3] + lines[-3:]:
        if ln.isdigit() and int(ln) < 400:
            return int(ln)
    labels = {"Tableau", "Graphique", "Encadré", "Annexe"}   # "Tableau 17" puts 17 on its own line
    alone = [int(ln) for k, ln in enumerate(lines)
             if ln.isdigit() and int(ln) < 400 and (k == 0 or lines[k - 1] not in labels)]
    return alone[0] if len(alone) == 1 else ""


def find_page(texts, pattern, label):
    hits = [i for i, t in enumerate(texts) if re.search(pattern, t, re.S)]
    check(len(hits) == 1, f"{label}: exactly one page matches ({[h + 1 for h in hits]})")
    return hits[0]


def base_row(**kw):
    row = {c: "" for c in COLUMNS}
    row.update(kw)
    return row


def build_flows(raw_dir):
    path, raw, texts = load_pdf(raw_dir, SEN2024)
    src_file = os.path.join("data", "raw", SEN2024["rel"])
    common = dict(source=SEN2024["source"], source_file=src_file, source_url=SEN2024["url"],
                  retrieved=SEN2024["retrieved"])
    i_txt = find_page(texts, r"flux nets d.IDE concentr", "2024 text with the sector list")
    i_chart = find_page(texts, r"Graphique 22\s*:\s*Structure des instruments de dette", "2024 chart 22")
    check(i_chart == i_txt + 1, f"chart 22 sits on the page after the sector text (PDF p.{i_txt + 1} and p.{i_chart + 1})")
    t = texts[i_txt]
    pp_txt, pp_chart = printed_page(raw[i_txt]), printed_page(raw[i_chart])
    check(pp_txt != "" and pp_chart == pp_txt + 1,
          f"printed page numbers found and consecutive (text p.{pp_txt}, chart p.{pp_chart})")

    m = re.findall(r"pour s..tablir . " + N + r" milliards en 2024", t)
    check(len(m) == 1, "2024 debt-instrument total found once in the text")
    debt_total = num_fr(m[0])

    text_vals = {}
    for en, pat, fr in TEXT_SECTORS:
        m = re.findall(pat, t)
        check(len(m) == 1, f"text value for {en} found once")
        text_vals[en] = num_fr(m[0])

    chart = {en: (lab, v) for en, lab, v in CHART22}
    for en, v in text_vals.items():
        check(abs(chart[en][1] - v) < 1e-9, f"chart 22 value for {en} ({chart[en][1]}) equals the text value ({v})")
    s8 = round(sum(v for _, _, v in CHART22), 1)
    check(abs(s8 - debt_total) < 0.05,
          f"the eight chart 22 values sum to {s8}, the debt-instrument total in the text is {debt_total}")
    # chart 22 has no text layer: its numbers must not be findable as text on that page
    check("94,4" not in texts[i_chart] and "33,7" not in texts[i_chart],
          "chart 22 values are not in the page's text layer (picture only), so they were read by eye")
    m = re.findall(r"IDE,\s*" + N + r" milliards contre " + N + r" milliards\)", t)
    check(len(m) == 1, "2024 net FDI total ('IDE, ... milliards contre ...') found once in the text")
    net_fdi_2024 = num_fr(m[0][0]) if m else None
    check(net_fdi_2024 is not None and net_fdi_2024 > debt_total,
          f"net FDI total in the same text ({net_fdi_2024}) is larger than the debt total, so it is not the denominator")

    note_sector = ("Net inflows of FDI in the form of debt instruments (intercompany loans) to enterprises in Senegal in "
                   "2024, by sector. The text on PDF p.44 calls the six largest 'flux nets d'IDE concentres vers les "
                   f"secteurs strategiques' but chart 22 on PDF p.45 gives all eight sectors and they add up to the "
                   f"{debt_total:,.1f} billion debt total, not the {net_fdi_2024:,.1f} billion net FDI total. Shares "
                   "should use the debt total. Equity flows are not split by sector.")
    rows = []
    for en, lab, v in sorted(CHART22, key=lambda r: -r[2]):
        in_text = en in text_vals
        fr_text = next((fr for e, _, fr in TEXT_SECTORS if e == en), "")
        if in_text:
            extraction = (f"text layer PDF p.{i_txt + 1}, same value in chart 22 (picture, PDF p.{i_chart + 1})")
            flag = ""
            page, ppage, where = i_txt + 1, pp_txt, "Text, section III Compte financier, Investissements Directs Etrangers"
        else:
            extraction = (f"picture: chart 22 label read by eye from a page render, checked by the sum of the eight "
                          f"values against the text total of {debt_total:,.1f}")
            flag = "read_from_picture"
            page, ppage, where = i_chart + 1, pp_chart, "Graphique 22 (picture)"
        note = note_sector
        if en == "Industry":
            note += " Chart 22 labels this sector 'Industrie et Autres' (industry and others), the text says 'l'industrie'."
        if en in ("Fishing", "Services"):
            note += " Not in the text and not in DECISIONS.md D8's motive grouping (new sector name)."
        rows.append(base_row(
            iso3="SEN", area="SEN", area_name="Senegal", year=2024, time_basis="flow during the year",
            measure="flow", direction="inward", indicator="fdi_inflow_debt_instruments_by_sector",
            instrument="debt instruments", sector_en=en,
            sector_fr=fr_text if in_text else lab, sector_fr_other=lab if in_text else "",
            value=text_vals[en] if in_text else v, unit="XOF billions", currency="XOF",
            pdf_page=page, printed_page=ppage, table_or_chart=where, extraction=extraction, flag=flag,
            note=note, **common))
    rows.append(base_row(
        iso3="SEN", area="SEN", area_name="Senegal", year=2024, time_basis="flow during the year", measure="flow",
        direction="inward", indicator="fdi_inflow_debt_instruments_total", instrument="debt instruments",
        sector_en="All sectors", sector_fr="IDE entrants sous forme d'instruments de dette", value=debt_total,
        unit="XOF billions", currency="XOF", pdf_page=i_txt + 1, printed_page=pp_txt,
        table_or_chart="Text, section III Compte financier, Investissements Directs Etrangers",
        extraction=f"text layer PDF p.{i_txt + 1}",
        note=(f"Total of the eight sectors in chart 22 (PDF p.{i_chart + 1}). Down 867.5 billion from the 2023 peak "
              "according to the same sentence."), **common))

    # Senegal's share of WAEMU gross FDI inflows (regional reports 2021 and 2022 only)
    for year in (2021, 2022):
        spec = REGIONAL[year]
        rpath, rraw, rtexts = load_pdf(raw_dir, spec)
        pat = r"Le\s*S.n.gal\s*\(" + P + r"%\).{0,160}?ont\s*capt.\s*plus\s*de\s*80\s*%\s*des\s*flux\s*bruts\s*d.IDE"
        i = find_page(rtexts, pat, f"regional {year}: Senegal share of gross FDI inflows")
        m = re.findall(pat, rtexts[i], re.S)
        check(len(m) == 1, f"regional {year}: Senegal share found once")
        rows.append(base_row(
            iso3="SEN", area="SEN", area_name="Senegal", year=year, time_basis="flow during the year",
            measure="flow", direction="inward", indicator="share_of_waemu_gross_fdi_inflows",
            instrument="all instruments", sector_en="All sectors", sector_fr="flux bruts d'IDE reçus par l'Union",
            value=num_fr(m[0]), unit="percent of WAEMU gross FDI inflows", currency="",
            source=spec["source"], source_file=os.path.join("data", "raw", spec["rel"]), source_url=spec["url"],
            retrieved=spec["retrieved"], pdf_page=i + 1, printed_page=printed_page(rraw[i]),
            table_or_chart="Text, section 2.3.1 Investissements directs", extraction=f"text layer PDF p.{i + 1}",
            note=("Senegal's share of the gross FDI inflows received by the eight WAEMU members that year. Context for "
                  "reading the WAEMU stock by sector in fdi_sector_stock.csv. The 2023 and 2024 editions do not "
                  "give this share."), ))
    return rows, debt_total


def clean_label(lbl):
    s = lbl.strip(" ,;")
    s = re.sub(r"^(suivie?\s+de\s+celui\s+de\s+|et\s+de\s+|et\s+)", "", s)
    s = re.sub(r"^(des|du|de\s+la|de\s+l['’]|la|le|l['’])\s*", "", s)
    # text-layer artifact seen in the 2023 regional edition: "manuf acturieres" (a stray space inside the word)
    s = re.sub(r"manuf\s+acturi", "manufacturi", s)
    return s.strip()


def sector_en(fr):
    low = fr.lower()
    hits = [en for key, en in WAEMU_SECTOR_EN if key in low]
    if len(hits) != 1:
        raise AssertionError(f"FAIL: sector name '{fr}' does not map to exactly one English name ({hits})")
    return hits[0]


def parse_regional_stock(raw_dir, year):
    spec = REGIONAL[year]
    path, raw, texts = load_pdf(raw_dir, spec)
    pat_inst = (r"encours\s+des\s+(?:d.)?IDE\s+re.us?\s+dans\s+l.Union\s+.\s*fin\s+(\d{4})\s+est\s+constitu.\s+de\s+"
                + P + r"%\s+de\s+titres\s+de\s+participation\s+et\s+de\s+" + P + r"%\s+d.instruments\s+de\s+dettes?")
    i = find_page(texts, pat_inst, f"regional {year}: stock composition sentence")
    t = texts[i]
    m = re.findall(pat_inst, t)
    check(len(m) == 1 and int(m[0][0]) == year, f"regional {year}: the stock sentence is for end-{year}")
    equity, debt = num_fr(m[0][1]), num_fr(m[0][2])
    check(abs(equity + debt - 100) < 0.05, f"regional {year}: equity {equity} + debt {debt} = 100")
    seg = re.findall(r"stock de capitaux est destin.e au secteur (.*?\(\d{1,2},\d%\))\s*\.", t)
    check(len(seg) == 1, f"regional {year}: sector sentence found once")
    pairs = re.findall(r"([^()]+?)\s*\((\d{1,2},\d)%\)", seg[0])
    sectors = [(clean_label(lbl), num_fr(v)) for lbl, v in pairs]
    named = round(sum(v for _, v in sectors), 1)
    check(5 <= len(sectors) <= 8 and named <= 100, f"regional {year}: {len(sectors)} sectors named, {named}% of the stock")
    para = re.findall(r"(L.encours\s+des.*?Turquie\s*\(\d{1,2},\d%\)\.)", t, re.S)
    return {"spec": spec, "page": i + 1, "printed": printed_page(raw[i]), "equity": equity, "debt": debt,
            "sectors": sectors, "named": named, "paragraph": para[0] if para else ""}


def build_stock(raw_dir):
    parsed = {y: parse_regional_stock(raw_dir, y) for y in sorted(REGIONAL)}
    # carry-over test: is a year's paragraph identical to the year before (all numbers, word for word)?
    carry, carry_all = {}, {}
    for y in sorted(parsed):
        prev = parsed.get(y - 1)
        same = bool(prev) and [(sector_en(fr), v) for fr, v in prev["sectors"]] == \
            [(sector_en(fr), v) for fr, v in parsed[y]["sectors"]] and \
            (prev["equity"], prev["debt"]) == (parsed[y]["equity"], parsed[y]["debt"])
        # every percentage in the paragraph, in order (instrument split, sectors and the ten source-country shares)
        nums_prev = re.findall(r"\d{1,2},\d(?=\s*%)", prev["paragraph"]) if prev else []
        nums_this = re.findall(r"\d{1,2},\d(?=\s*%)", parsed[y]["paragraph"])
        same_all = bool(nums_prev) and nums_prev == nums_this
        carry[y], carry_all[y] = same, same_all
        CHECKS.append(f"INFO: end-{y} sector and instrument shares identical to end-{y - 1}: {same}. All "
                      f"{len(nums_this)} percentages of the paragraph (incl. the source-country shares) identical: "
                      f"{same_all}")
    rows = []
    for y, d in parsed.items():
        spec = d["spec"]
        common = dict(area="WAEMU", area_name="WAEMU (8 member states, BCEAO regional total)", year=y,
                      time_basis="position at end of year", measure="stock", direction="inward",
                      source=spec["source"], source_file=os.path.join("data", "raw", spec["rel"]),
                      source_url=spec["url"], retrieved=spec["retrieved"], pdf_page=d["page"],
                      printed_page=d["printed"], table_or_chart="Text, section 2.3.1 Investissements directs")
        flag = "carry_over_suspected" if carry[y] else ""
        also = " and every other percentage in the paragraph, including the ten source-country shares," \
            if carry_all[y] else ""
        note_carry = (f" The end-{y} shares (all sectors and the equity and debt split){also} are identical to the "
                      f"end-{y - 1} figures in the {y - 1} edition, so they were probably carried over, not updated. "
                      f"Treat end-{y - 1} as the latest reliable year.") if carry[y] else ""
        n_named = len(d["sectors"])
        for fr, v in d["sectors"]:
            rows.append(base_row(indicator="fdi_inward_stock_share_by_sector", instrument="all instruments",
                                 sector_en=sector_en(fr), sector_fr=fr, value=v,
                                 unit="percent of WAEMU inward FDI stock", currency="",
                                 extraction=f"text layer PDF p.{d['page']}", flag=flag,
                                 note=("Share of the inward FDI stock of WAEMU as a whole. BCEAO does not publish "
                                       "this split for Senegal or any single member." + note_carry), **common))
        other = round(100 - d["named"], 1)
        rows.append(base_row(indicator="fdi_inward_stock_share_by_sector", instrument="all instruments",
                             sector_en="Other sectors (not named by BCEAO)", sector_fr="", value=other,
                             unit="percent of WAEMU inward FDI stock", currency="",
                             extraction=f"computed: 100 minus the {len(d['sectors'])} named shares",
                             flag=("computed" + (" carry_over_suspected" if carry[y] else "")),
                             note=(f"Remainder after the {n_named} sectors BCEAO names for end-{y} (the rows above "
                                   "for the same year). The named list changes between editions (transport and "
                                   "construction are named from the 2023 edition on), so this remainder is not the "
                                   "same group every year." + note_carry), **common))
        for inst, v, fr in (("equity", d["equity"], "titres de participation"),
                            ("debt instruments", d["debt"], "instruments de dettes")):
            rows.append(base_row(indicator="fdi_inward_stock_share_by_instrument", instrument=inst,
                                 sector_en="All sectors", sector_fr=fr, value=v,
                                 unit="percent of WAEMU inward FDI stock", currency="",
                                 extraction=f"text layer PDF p.{d['page']}", flag=flag,
                                 note=("Equity and debt split of the WAEMU inward FDI stock, same sentence as the "
                                       "sector shares." + note_carry), **common))
    return rows, parsed


def write_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        for r in rows:
            w.writerow(r)


def cmd_clean(raw_dir, clean_dir):
    flows, debt_total = build_flows(raw_dir)
    stock, parsed = build_stock(raw_dir)
    p_flows = os.path.join(clean_dir, "fdi_sector_flows.csv")
    p_stock = os.path.join(clean_dir, "fdi_sector_stock.csv")
    write_csv(p_flows, flows)
    write_csv(p_stock, stock)
    for c in CHECKS:
        print(c)
    print(f"wrote {p_flows}: {len(flows)} rows")
    print(f"wrote {p_stock}: {len(stock)} rows")
    for y, d in parsed.items():
        print(f"end-{y} (PDF p.{d['page']}, printed p.{d['printed']}): equity {d['equity']} debt {d['debt']} | "
              + ", ".join(f"{fr} {v}" for fr, v in d["sectors"]) + f" | named {d['named']}")


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 1
    cmd = argv[1]
    if cmd == "clean":
        cmd_clean(argv[2], argv[3])
    elif cmd == "search":
        cmd_search(argv[2], argv[3:])
    elif cmd == "page":
        cmd_page(argv[2], [int(x) for x in argv[3:]])
    elif cmd == "words":
        cmd_words(argv[2], int(argv[3]))
    elif cmd == "images":
        cmd_images(argv[2])
    elif cmd == "render":
        scale = float(argv[5]) if len(argv) > 5 else 3.0
        crop = tuple(float(x) for x in argv[6:10]) if len(argv) >= 10 else None
        cmd_render(argv[2], int(argv[3]), argv[4], scale, crop)
    elif cmd == "oecd":
        cmd_oecd(argv[2])
    elif cmd == "distinct":
        cmd_distinct(argv[2], argv[3:])
    elif cmd == "info":
        cmd_info(argv[2:])
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
