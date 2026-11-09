"""D-ANSD checks on the cleaned BMSCE series.

Usage (from the project folder):
    .venv/bin/python -I scripts/D-ANSD/check_bmsce.py data/clean data/raw

Reads (never types) every comparator number from files:
  data/clean/ansd_bmsce_monthly.csv, data/clean/ansd_bmsce_vintages.csv      (this task)
  data/clean/policy_national_bceao.csv                                        (BCEAO BdP 2024, T1.5)
  data/raw/bceao/t18_BCEAO_Rapport_commerce_exterieur_UEMOA_2024.pdf          (BCEAO table A.43, T1.8)
  data/clean/trade_sen_comtrade_preview.csv                                    (Comtrade, Senegal reporter)
  data/clean/t18_case_study_quick_metrics.csv                                  (T1.8 shares)
  data/raw/wdi/T1.6/SEN_PA.NUS.FCRF.json                                       (WDI official rate, FCFA per USD)
  data/raw/ansd/ansd_partners_imports_exports_2010-01_2026-02.xlsx             (ANSD monthly totals)
  data/raw/ansd/ansd_exports_products_value_volume_2010-01_2024-02.xlsx        (ANSD exports by HS2)
Writes data/clean/ansd_bmsce_annual_crosscheck.csv and prints the report.
"""
import json
import os
import re
import sys

import openpyxl
import pandas as pd
import pdfplumber

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_rows", 400)

T0, T1 = "2023-01", "2026-09"


def months(a, b):
    out, (y, m) = [], (int(a[:4]), int(a[5:]))
    while "%04d-%02d" % (y, m) <= b:
        out.append("%04d-%02d" % (y, m))
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return out


def section(t):
    print("\n" + "=" * 100 + "\n" + t + "\n" + "=" * 100)


def main(clean, raw):
    mon = pd.read_csv(os.path.join(clean, "ansd_bmsce_monthly.csv"))
    vin = pd.read_csv(os.path.join(clean, "ansd_bmsce_vintages.csv"))
    vm = vin[vin.period_type == "month"].copy()

    # ------------------------------------------------------------------ coverage
    section("1. Coverage of the main monthly file, %s to %s" % (T0, T1))
    want = months(T0, T1)
    for (s, meas), g in mon.groupby(["series", "measure"]):
        have = set(g.period)
        miss = [p for p in want if p not in have]
        print("%-42s %-10s months %3d (all periods %s to %s)  missing in window: %s" % (
            s, meas, len([p for p in want if p in have]), g.period.min(), g.period.max(),
            ", ".join(miss) if miss else "none"))

    # ------------------------------------------------------------------ internal identities
    section("2. Internal identities inside each bulletin (all printed vintages)")
    key = ["bulletin_period", "period"]

    def piv(df, series, measure):
        d = df[(df.series == series) & (df.measure == measure)]
        return d.set_index(key)["value"]

    for flow, tot, chk in (("export", "exports_total", "exports_total_check"),
                           ("import", "imports_total", "imports_total_check")):
        for meas, scale in (("value", 1e6), ("net_weight", 1e3)):
            a = piv(vm, tot, meas) / scale
            b = piv(vm, chk, meas)
            j = pd.concat([a.rename("table1_2"), b.rename("grouped_total")], axis=1).dropna()
            d = (j.table1_2 - j.grouped_total).abs()
            print("%s %-10s Tableau 1/2 vs grouped-table TOTAL: %d pairs, max abs diff %.2f "
                  "(units of the grouped table), pairs > 1.5: %d" % (
                      flow, meas, len(j), d.max(), (d > 1.5).sum()))
            if (d > 1.5).any():
                print(j[d > 1.5].assign(diff=d[d > 1.5]).to_string())

    for meas in ("value", "net_weight"):
        hs = piv(vm, "exports_hs27_mineral_fuels", meas).rename("hs27")
        parts = {s: piv(vm, "exports_" + s, meas).rename(s)
                 for s in ("crude_oil", "other_petroleum_products", "lng")}
        j = pd.concat([hs] + list(parts.values()), axis=1)
        j = j[j.hs27.notna()]
        j["sum_lines"] = j[["crude_oil", "other_petroleum_products", "lng"]].sum(axis=1, min_count=1)
        j["gap"] = j.hs27 - j.sum_lines
        j["gap_pct_of_hs27"] = 100 * j.gap / j.hs27
        print("\nHS chapter 27 minus (crude + other petroleum products + LNG), %s, million FCFA "
              "or tonnes:" % meas)
        print("  pairs %d, |gap| <= 2: %d, gap > 2: %d, gap < -2: %d" % (
            len(j), (j.gap.abs() <= 2).sum(), (j.gap > 2).sum(), (j.gap < -2).sum()))
        big = j[j.gap.abs() > 2].reset_index()
        if len(big):
            big["gap_pct_of_hs27"] = big.gap_pct_of_hs27.round(2)
            print("  largest gaps by period (one row per period, latest bulletin):")
            last = big.sort_values("bulletin_period").groupby("period").tail(1)
            print(last.sort_values("period")[["period", "bulletin_period", "hs27", "crude_oil",
                                              "other_petroleum_products", "lng", "gap",
                                              "gap_pct_of_hs27"]].to_string(index=False))

    # ------------------------------------------------------------------ year to date
    section("3. Year-to-date columns printed by ANSD vs the sum of the main monthly values")
    ytd = vin[vin.period_type.str.startswith("ytd")].copy()
    ytd["n"] = ytd.period_type.str.extract(r"ytd_(\d\d)").astype(int)
    rows = []
    for _, r in ytd.iterrows():
        y = int(r.period[:4])
        per = ["%04d-%02d" % (y, k) for k in range(1, r.n + 1)]
        g = mon[(mon.series == r.series) & (mon.measure == r.measure) & (mon.period.isin(per))]
        if len(g) != r.n or r.series.endswith("total_check"):
            continue
        rows.append(dict(series=r.series, measure=r.measure, bulletin=r.bulletin_period,
                         role=r.column_role, ytd_end=r.period, printed=r.value,
                         sum_latest_monthly=g.value.sum()))
    yt = pd.DataFrame(rows)
    yt["diff_pct"] = 100 * (yt.sum_latest_monthly - yt.printed) / yt.printed
    print("pairs compared: %d, |diff| <= 0.1%%: %d, > 1%%: %d" % (
        len(yt), (yt.diff_pct.abs() <= 0.1).sum(), (yt.diff_pct.abs() > 1).sum()))
    print("\nPairs with |diff| > 1% (sum of main monthly values vs ANSD's printed year-to-date):")
    print(yt[yt.diff_pct.abs() > 1].sort_values(["series", "measure", "bulletin"]).round(2).to_string(
        index=False))
    dec = yt[(yt.ytd_end.str.endswith("-12")) | (yt.ytd_end == T1)]
    print("\nFull-year (and Jan-Sep 2026) totals, value series only:")
    print(dec[dec.measure == "value"].sort_values(["series", "ytd_end", "bulletin"]).to_string(
        index=False))

    # ------------------------------------------------------------------ revisions
    section("4. Revisions: latest printed value vs first release (months %s onward)" % T0)
    rv = mon[(mon.period >= T0) & (mon.first_is_month_own_bulletin) & (mon.n_vintages > 1)].copy()
    rv["abs_rev"] = rv.revision_pct_latest_vs_first.abs()
    defchg = rv[rv.revision_note.notna() & (rv.revision_note != "")]
    vers = mon[mon.version_note.notna() & (mon.version_note != "")]
    rv = rv[(rv.revision_note.isna() | (rv.revision_note == ""))
            & ~rv.version_note.fillna("").str.startswith("two posted versions")]
    print("rows with two posted versions or a within-bulletin inconsistency (see version_note):")
    print(vers[["series", "measure", "period", "value", "bulletin", "first_value",
                "min_value_all_vintages", "max_value_all_vintages"]].to_string(index=False))
    print()
    summ = rv.groupby(["series", "measure"]).agg(
        months=("period", "count"), revised_over_0_5pct=("abs_rev", lambda s: (s > 0.5).sum()),
        median_abs_rev_pct=("abs_rev", "median"), max_abs_rev_pct=("abs_rev", "max"))
    print(summ.round(2).to_string())
    print("\nLargest revisions (|rev| > 2%, value series):")
    big = rv[(rv.abs_rev > 2) & (rv.measure == "value")].sort_values("abs_rev", ascending=False)
    print(big[["series", "period", "first_bulletin", "first_value", "bulletin", "value",
               "revision_pct_latest_vs_first"]].head(25).to_string(index=False))
    print("\nRows where the definition changed between first and latest vintage (not revisions):")
    print(defchg[["series", "measure", "period", "first_bulletin", "first_value", "bulletin",
                  "value", "revision_note"]].to_string(index=False))

    # ------------------------------------------------------------------ annual sums
    section("5. Annual sums of the main monthly series")
    mon["year"] = mon.period.str[:4].astype(int)
    full = mon.groupby(["series", "measure", "year"]).agg(n=("period", "count"),
                                                          total=("value_std", "sum"))
    ann = full.reset_index()
    tab = ann[ann.year.between(2022, 2026)].pivot_table(
        index=["series", "measure"], columns="year", values="total")
    cnt = ann[ann.year.between(2022, 2026)].pivot_table(
        index=["series", "measure"], columns="year", values="n")
    print("billion FCFA (value) or tonnes (net_weight); month counts below")
    print(tab.round(1).to_string())
    print(cnt.to_string())

    def A(series, year, measure="value"):
        r = ann[(ann.series == series) & (ann.measure == measure) & (ann.year == year)]
        if not len(r):
            return None, 0
        return float(r.total.iloc[0]), int(r.n.iloc[0])

    print("\nShares of total exports (value):")
    for y in (2023, 2024, 2025, 2026):
        tot, n = A("exports_total", y)
        cr, _ = A("exports_crude_oil", y)
        lng, _ = A("exports_lng", y)
        hs, _ = A("exports_hs27_mineral_fuels", y)
        pp, _ = A("exports_other_petroleum_products", y)
        print("  %d (%d months): crude %.1f%%, LNG %s, crude+LNG %s, HS27 %.1f%%, other petroleum "
              "products %.1f%%" % (
                  y, n, 100 * (cr or 0) / tot,
                  "n/a" if lng is None else "%.1f%%" % (100 * lng / tot),
                  "%.1f%%" % (100 * ((cr or 0) + (lng or 0)) / tot),
                  100 * hs / tot, 100 * pp / tot))

    # ------------------------------------------------------------------ comparators
    section("6. Annual cross-checks against BCEAO, Comtrade and T1.8")
    out = []

    def add(year, item, ansd_bn, n, src, comp_item, comp_val, comp_unit, comp_bn, fx, f, note=""):
        gap = None if (ansd_bn is None or comp_bn in (None, 0)) else 100 * (ansd_bn - comp_bn) / comp_bn
        out.append(dict(year=year, ansd_item=item, ansd_months=n,
                        ansd_value_bn_fcfa=None if ansd_bn is None else round(ansd_bn, 3),
                        comparator_source=src, comparator_item=comp_item,
                        comparator_value=comp_val, comparator_unit=comp_unit,
                        comparator_bn_fcfa=None if comp_bn is None else round(comp_bn, 3),
                        fx_fcfa_per_usd=fx, gap_pct_ansd_vs_comparator=None if gap is None else round(gap, 2),
                        comparator_file=f, note=note))

    # BCEAO balance of payments report (T1.5 clean file)
    bc = pd.read_csv(os.path.join(clean, "policy_national_bceao.csv"))
    bfile = "data/clean/policy_national_bceao.csv"
    pairs = [("T4_exports_by_product", "total_exports_fob_unadjusted", "exports_total"),
             ("T4_exports_by_product", "petroleum_products", "exports_hs27_mineral_fuels"),
             ("T7_imports_by_product", "total_imports_cif_unadjusted", "imports_total"),
             ("T7_imports_by_product", "petroleum_products", "imports_crude_plus_other_pp")]
    print("BCEAO BdP file rows by table:", bc["table"].value_counts().to_dict())
    for y in (2023, 2024):
        for tbl, item, ser in pairs:
            # the year column mixes years and other period labels, so compare as text
            r = bc[(bc["table"] == tbl) & (bc["item"] == item) & (bc["year"].astype(str) == str(y))]
            if not len(r):
                print("  no BCEAO BdP row for", tbl, item, y)
                continue
            if ser == "imports_crude_plus_other_pp":
                a1, n = A("imports_crude_oil", y)
                a2, _ = A("imports_other_petroleum_products", y)
                av = (a1 or 0) + (a2 or 0)
            else:
                av, n = A(ser, y)
            add(y, ser, av, n, "BCEAO BdP 2024 report (%s)" % tbl, r.item_fr.iloc[0],
                float(r.value.iloc[0]), r.unit.iloc[0], float(r.value.iloc[0]), "", bfile,
                "BCEAO general trade, ANSD special trade")

    # BCEAO BdP 2024 report, text on printed p.13 (pdf p.30): Sangomar crude exports in 2024
    bdp_pdf = os.path.join(raw, "bceao", "t18_BCEAO_BdP_PEG_Senegal_2024.pdf")
    with pdfplumber.open(bdp_pdf) as pdf:
        txt = pdf.pages[29].extract_text() or ""
    mb = re.search(r"atteint\s+(\d+,\d)\s+millions\s+de", txt)
    mv = re.search(r"valeur\s+estim\S*\s+\S\s+(\d+,\d)", txt)
    if mb and mv:
        bbl, val = float(mb.group(1).replace(",", ".")), float(mv.group(1).replace(",", "."))
        av, n = A("exports_crude_oil", 2024)
        tn, _ = A("exports_crude_oil", 2024, "net_weight")
        print("BCEAO BdP text p.13 (pdf p.30): 2024 Sangomar crude exports %.1f million barrels, %.1f bn FCFA;"
              " ANSD %.1f bn FCFA and %.0f tonnes" % (bbl, val, av, tn))
        add(2024, "exports_crude_oil", av, n, "BCEAO BdP 2024 report, text printed p.13 (pdf p.30)",
            "exportations de petrole brut du champ de Sangomar", val, "billion FCFA", val, "",
            "data/raw/bceao/t18_BCEAO_BdP_PEG_Senegal_2024.pdf",
            "BCEAO also gives %.1f million barrels; ANSD gives %.0f tonnes; volumes not compared "
            "because no approved source in the project gives a barrels-per-tonne factor" % (bbl, tn))
    else:
        print("BCEAO BdP p.30 crude sentence not found")

    # BCEAO foreign trade report, table A.43 (parsed from the raw PDF)
    pdf_path = os.path.join(raw, "bceao", "t18_BCEAO_Rapport_commerce_exterieur_UEMOA_2024.pdf")
    a43 = {}
    with pdfplumber.open(pdf_path) as pdf:
        start = None
        for i in range(85, min(len(pdf.pages), 110)):
            t = pdf.pages[i].extract_text() or ""
            if start is None and "Tableau A.43" in t:
                start = i
            if start is not None and i <= start + 2:
                txt = t.split("Tableau A.43", 1)[1] if i == start else t
                for line in txt.splitlines():
                    lab = line.strip()
                    for want_lab in ("PRODUITS PETROLIERS", ".Pétrole brut", ".Gaz naturel",
                                     "TOTAL PROD EXPORTES", "TOTAL"):
                        if lab.startswith(want_lab) and want_lab not in a43:
                            nums = re.findall(r"-?\d{1,3}(?: \d{3})*,\d", lab[len(want_lab):])
                            if len(nums) == 6:
                                a43[want_lab] = (i + 1, [float(n.replace(" ", "").replace(",", "."))
                                                         for n in nums])
    print("BCEAO table A.43 rows parsed (pdf page, 2019-2024):", a43)
    afile = "data/raw/bceao/t18_BCEAO_Rapport_commerce_exterieur_UEMOA_2024.pdf"
    for y in (2023, 2024):
        k = y - 2019
        for lab, ser in (("PRODUITS PETROLIERS", "exports_hs27_mineral_fuels"),
                         (".Pétrole brut", "exports_crude_oil"),
                         (".Gaz naturel", "exports_lng"),
                         ("TOTAL PROD EXPORTES", "exports_total")):
            if lab in a43:
                pg, vals = a43[lab]
                av, n = A(ser, y)
                add(y, ser, av, n, "BCEAO Rapport commerce exterieur UEMOA 2024, table A.43 (pdf p.%d)"
                    % pg, lab, vals[k], "billion FCFA", vals[k], "", afile)

    # WDI official exchange rate
    with open(os.path.join(raw, "wdi", "T1.6", "SEN_PA.NUS.FCRF.json")) as f:
        js = json.load(f)
    fx = {int(r["date"]): r["value"] for r in js[1] if r.get("value") is not None}
    print("WDI PA.NUS.FCRF (FCFA per USD):", {y: round(fx[y], 3) for y in (2023, 2024, 2025) if y in fx})

    # Comtrade preview, Senegal as reporter, partner World
    ct = pd.read_csv(os.path.join(clean, "trade_sen_comtrade_preview.csv"), dtype={"cmd_code": str})
    ct = ct[(ct.reporter_iso3 == "SEN") & (ct.partner_iso3 == "W00")]
    cfile = "data/clean/trade_sen_comtrade_preview.csv"
    cmap = [("export", "TOTAL", "exports_total"), ("export", "27", "exports_hs27_mineral_fuels"),
            ("export", "2709", "exports_crude_oil"), ("export", "2710", "exports_other_petroleum_products"),
            ("export", "2711", "exports_lng"), ("import", "TOTAL", "imports_total")]
    for y in (2022, 2023, 2024, 2025):
        if y not in fx:
            continue
        for flow, code, ser in cmap:
            r = ct[(ct.year == y) & (ct.flow == flow) & (ct.cmd_code == code)]
            if not len(r):
                continue
            vals = sorted(set(round(v, 3) for v in r.value_usd))
            usd = vals[0]
            av, n = A(ser, y)
            note = "Comtrade value as reported by Senegal (USD), converted at the WDI annual rate"
            if len(vals) > 1:
                note += "; several distinct values in the file %s, first used" % vals
            if code == "2710":
                note += "; HS 2710 is not identical to ANSD 'other petroleum products'"
            if code == "2711":
                note += "; HS 2711 includes LPG and other gases, not only LNG"
            add(y, ser, av, n, "UN Comtrade (Senegal reporter, preview)", "HS " + code + " " + flow,
                usd, "USD", usd * fx[y] / 1e9, round(fx[y], 3), cfile, note)
            if code in ("2709", "2711"):
                kg = r.net_weight_kg.iloc[0]
                tn, _ = A(ser, y, "net_weight")
                if kg and tn:
                    print("  %d HS %s net weight: Comtrade %.0f t, ANSD %.0f t, gap %.1f%%" % (
                        y, code, kg / 1e3, tn, 100 * (tn - kg / 1e3) / (kg / 1e3)))

    # T1.8 quick metrics (shares computed from Comtrade)
    qm = pd.read_csv(os.path.join(clean, "t18_case_study_quick_metrics.csv"))
    print("\nT1.8 shares vs ANSD shares (percent of total exports):")
    for y in (2023, 2024, 2025):
        tot, _ = A("exports_total", y)
        cr, _ = A("exports_crude_oil", y)
        lng, _ = A("exports_lng", y)
        hs, _ = A("exports_hs27_mineral_fuels", y)
        for metric, ansd in (("crude_plus_gas_share_pct", 100 * ((cr or 0) + (lng or 0)) / tot),
                             ("fuel_share_pct", 100 * hs / tot)):
            r = qm[(qm.metric == metric) & (qm.year == y)]
            if len(r):
                print("  %d %-26s T1.8 (Comtrade) %.2f   ANSD %.2f" % (y, metric, r.value.iloc[0], ansd))
    r = qm[qm.metric == "crude_2709_tonnes"]
    print("\nT1.8 crude_2709_tonnes rows (unit as labelled):")
    print(r.to_string(index=False))

    cc = pd.DataFrame(out)
    cc.insert(0, "iso3", "SEN")
    cc.to_csv(os.path.join(clean, "ansd_bmsce_annual_crosscheck.csv"), index=False)
    print("\nannual cross-check rows written:", len(cc))
    print(cc[["year", "ansd_item", "ansd_months", "ansd_value_bn_fcfa", "comparator_source",
              "comparator_item", "comparator_bn_fcfa", "gap_pct_ansd_vs_comparator"]].to_string(index=False))

    # ------------------------------------------------------------------ ANSD xlsx files
    section("7. ANSD companion xlsx files vs the main monthly series")
    wb = openpyxl.load_workbook(os.path.join(raw, "ansd", "ansd_partners_imports_exports_2010-01_2026-02.xlsx"),
                                read_only=True, data_only=True)
    for sheet, ser in (("Export_Partenaire ", "exports_total"), ("Import_Partenaire ", "imports_total")):
        ws = wb[sheet]
        hdr, tot = None, None
        for row in ws.iter_rows(values_only=True):
            if row and row[0] == "PARTENAIRE":
                hdr = row
            if row and isinstance(row[0], str) and row[0].strip().lower() == "total":
                tot = row
        x = {}
        for h, v in zip(hdr[1:], tot[1:]):
            if hasattr(h, "year") and v is not None:
                x["%04d-%02d" % (h.year, h.month)] = float(v)
        g = mon[(mon.series == ser) & (mon.measure == "value")].set_index("period").value
        j = pd.DataFrame({"xlsx": pd.Series(x), "bmsce_latest": g}).dropna()
        j = j[j.index >= "2022-01"]
        j["diff_pct"] = 100 * (j.bmsce_latest - j.xlsx) / j.xlsx
        print("%s: months compared %d (%s to %s), |diff| <= 0.1%%: %d, max |diff| %.2f%%" % (
            ser, len(j), j.index.min(), j.index.max(), (j.diff_pct.abs() <= 0.1).sum(),
            j.diff_pct.abs().max()))
        print(j[j.diff_pct.abs() > 0.1].round(2).to_string())

    wb = openpyxl.load_workbook(os.path.join(raw, "ansd", "ansd_exports_products_value_volume_2010-01_2024-02.xlsx"),
                                read_only=True, data_only=True)
    for sheet, meas, scale in (("Export_Produits SH2_Valeur", "value", 1e6),
                               ("Export_Produits SH2_Poids", "net_weight", 1e3)):
        ws = wb[sheet]
        hdr, r27 = None, None
        for row in ws.iter_rows(values_only=True):
            if row and row[0] == "Code SH2":
                hdr = row
            if row and str(row[0]).strip() == "27":
                r27 = row
        x = {}
        for h, v in zip(hdr[2:], r27[2:]):
            if hasattr(h, "year") and v is not None:
                x["%04d-%02d" % (h.year, h.month)] = float(v) / scale
        g = mon[(mon.series == "exports_hs27_mineral_fuels") & (mon.measure == meas)].set_index("period").value
        j = pd.DataFrame({"xlsx": pd.Series(x), "bmsce_latest": g}).dropna()
        j["diff_pct"] = 100 * (j.bmsce_latest - j.xlsx) / j.xlsx
        print("HS27 %s: months compared %d (%s to %s), |diff| <= 0.5%%: %d, max |diff| %.2f%%" % (
            meas, len(j), j.index.min(), j.index.max(), (j.diff_pct.abs() <= 0.5).sum(),
            j.diff_pct.abs().max()))
        print(j[j.diff_pct.abs() > 0.5].round(2).to_string())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
