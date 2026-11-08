"""T1.5: BCEAO national data for the case study.

Inputs (data/raw/bceao/):
  BCEAO_BOP_PEG_2024_Senegal.pdf                       Balance des paiements et PEG du Senegal 2024 (BCEAO, Sep 2026)
  BCEAO_Bulletin_mensuel_statistiques_Septembre_2026.pdf
Outputs:
  data/raw/bceao/ocr_bop2024/page_NN.txt   OCR text of the table pages (audit trail; tables are images in the PDF)
  data/clean/policy_national_bceao.csv     long: table, item_fr, item_en, year, value, unit, flag, check

The BOP tables are images inside the PDF, so they are read with tesseract (fra). Known OCR slips are repaired by rule
(lost decimal comma, dot or comma thousands separators) and every table must pass its accounting identities
(components sum to totals) or the script stops. Repaired cells carry flag=ocr_repaired.
Requires: poppler-utils (pdftoppm, pdftotext) and tesseract with the fra language pack.
Usage: python3 -I scripts/t15_policy/clean_bceao.py <repo_root>
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import pandas as pd

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
RAW = ROOT / "data/raw/bceao"
BOP = RAW / "BCEAO_BOP_PEG_2024_Senegal.pdf"
BMS = RAW / "BCEAO_Bulletin_mensuel_statistiques_Septembre_2026.pdf"
OCR_DIR = RAW / "ocr_bop2024"
YEARS = [2019, 2020, 2021, 2022, 2023, 2024]
URL_BOP = ("https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure"
           "%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf")
URL_BMS = "https://www.bceao.int/sites/default/files/2026-11/Bulletin%20mensuel%20des%20statistiques%20-%20Septembre%202026.pdf"
RET = "2026-11-07"
TOL = 0.25


def ocr_page(p):
    OCR_DIR.mkdir(exist_ok=True)
    out = OCR_DIR / f"page_{p:02d}.txt"
    if not out.exists():
        with tempfile.TemporaryDirectory() as td:
            subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", "300", "-png", str(BOP), f"{td}/pg"], check=True)
            png = next(Path(td).glob("pg*.png"))
            subprocess.run(["tesseract", str(png), str(out.with_suffix("")), "-l", "fra", "--psm", "6"], check=True,
                           capture_output=True)
    return [l.strip() for l in out.read_text(encoding="utf-8").splitlines() if l.strip()]


def numbers(s, lead=3):
    """Return list of (value, repaired) from an OCR'd row segment.
    lead = max digits in the leading thousands group (1 for tables whose values stay below 10,000)."""
    s = s.replace("”", "").replace('"', "").replace("’", "").replace("−", "-")
    s = re.sub(r"(\d),\s(\d)(?!\d)", r"\1,\2", s)               # "690, 1" -> "690,1"
    s = re.sub(r"(\d)\.(\d{3},\d)", r"\1\2", s)                 # "-1.953,5" -> "-1953,5"
    s = re.sub(r"(\d),(\d{3}),(\d)", r"\1\2,\3", s)             # "-3,048,8" -> "-3048,8"
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"(?<![\d,])(-?\d{1,%d}) (\d{3},\d)" % lead, r"\1\2", s)   # "2 170,5" -> "2170,5"
    out = []
    for tok in re.findall(r"-?\d+(?:,\d+)?", s):
        if "," in tok:
            out.append((float(tok.replace(",", ".")), False))
        elif len(tok.lstrip("-")) >= 4:                           # lost decimal comma: "21846" -> 2184.6
            out.append((int(tok) / 10.0, True))
        else:
            out.append((float(tok), False))
    return out


def six(line, label_end):
    vals = numbers(line[label_end:])
    if len(vals) != 6:
        raise SystemExit(f"expected 6 numbers, got {len(vals)} in: {line}")
    return vals


def find(lines, pattern, start=0):
    for i, l in enumerate(lines[start:], start):
        m = re.search(pattern, l)
        if m:
            return i, m.end()
    raise SystemExit(f"row not found: {pattern}")


def rows_for(table, title, page, spec, lines, unit="billion FCFA"):
    out, data = [], {}
    for key, item_fr, pattern, u in spec:
        i, end = find(lines, pattern)
        vals = six(lines[i], end)
        data[key] = [v for v, _ in vals]
        for y, (v, rep) in zip(YEARS, vals):
            out.append({"table": table, "table_title": title, "page": page, "item": key, "item_fr": item_fr, "year": y,
                        "value": v, "unit": u or unit, "flag": "ocr_repaired" if rep else ""})
    return out, data


# Discrepancies that are in the published table itself (verified against the page image), not OCR errors
KNOWN = {("T1 current account", 2022): "published 2022 current account (-3457.1) is 0.3 below the sum of its "
         "components (-3456.8); page image shows the cells exactly as OCR read them (Excel error marker next to "
         "primary income 2022)"}
SOURCE_ISSUES = []
# Cells where OCR misread a digit; corrected value read from the page image (raw PDF page 27) on 2026-11-07
MANUAL = {("gambia", 2023): (112.8, "OCR read 172,8; page image reads 112,8; printed share 4,1% matches 112.8/2747.8")}
# Internal inconsistency in the published Tableau 3 (not an OCR issue): listed members exceed their subtotal
T3_SUBTOTAL_NOTE = ("source inconsistency: in 2023 and 2024 Nigeria + Gambia + Guinea exceed the published 'AUTRES Etats CEDEAO' "
                    "subtotal (2024: 231.1 vs 137.8), so the ECOWAS and other-ECOWAS subtotals or these rows are off; "
                    "cross-check with BACI or Comtrade before use")


def check(name, a, b):
    bad = [(y, x, z) for y, x, z in zip(YEARS, a, b) if abs(x - z) > TOL]
    unexplained = [t for t in bad if (name, t[0]) not in KNOWN]
    if unexplained:
        raise SystemExit(f"CHECK FAILED {name}: {unexplained}")
    for t in bad:
        SOURCE_ISSUES.append((name, t[0], KNOWN[(name, t[0])]))
    return f"{name}: ok" + (f" (documented source discrepancy in {[t[0] for t in bad]})" if bad else "")


def main():
    allrows, checks = [], []
    # ---- Tableau 1: current account (page 21)
    L = ocr_page(21)
    spec = [("goods_and_services", "Biens et Services", r"^Biens et Services", None),
            ("goods", "Biens", r"^Biens(?! et)", None),
            ("services", "Services", r"^Services", None),
            ("primary_income", "Revenu primaire", r"^Revenu primaire", None),
            ("secondary_income", "Revenu secondaire", r"^Revenu secondaire", None),
            ("current_account", "Solde du Compte courant", r"^Solde du Compte courant", None),
            ("nominal_gdp", "PIB nominal", r"^PIB nominal", None),
            ("current_account_pct_gdp", "Compte courant / PIB (%)", r"^Compte courant / PIB \(%\)", "percent of GDP")]
    r, d = rows_for("T1_current_account", "Tableau 1 : Evolution du compte des transactions courantes", 21, spec, L)
    allrows += r
    checks.append(check("T1 goods+services", d["goods_and_services"], [a + b for a, b in zip(d["goods"], d["services"])]))
    checks.append(check("T1 current account", d["current_account"],
                        [a + b + c for a, b, c in zip(d["goods_and_services"], d["primary_income"], d["secondary_income"])]))
    t1 = d
    # ---- Tableau 2: goods account (page 24); labels confirmed against the page image
    L = ocr_page(24)
    start, _ = find(L, r"Rubriques 2019")
    body = [l for l in L[start + 1:start + 14]]
    keys = [("general_merchandise_exports", "Marchandises generales: Exportations (X)", None),
            ("general_merchandise_imports", "Marchandises generales: Importations (M)", None),
            ("merchanting_net_exports", "X nettes et negoce international", None),
            ("nonmonetary_gold_exports", "Or non monetaire: Exportations", None),
            ("nonmonetary_gold_imports", "Or non monetaire: Importations", None),
            ("total_goods_exports", "Total X de biens", None), ("total_goods_imports", "Total M de biens", None),
            ("trade_balance", "Solde commercial", None), ("nominal_gdp", "PIB nominal", None),
            ("trade_balance_pct_gdp", "Solde commercial/PIB (%)", "percent of GDP"),
            ("exports_pct_gdp", "X/PIB (%)", "percent of GDP"), ("imports_pct_gdp", "M/PIB (%)", "percent of GDP"),
            ("export_import_coverage_pct", "X/M (%)", "percent")]
    d = {}
    for (key, fr, u), line in zip(keys, body):
        vals = numbers(line)[-6:]
        if len(vals) != 6:
            raise SystemExit(f"T2 row {key}: {line}")
        d[key] = [v for v, _ in vals]
        for y, (v, rep) in zip(YEARS, vals):
            allrows.append({"table": "T2_goods_account", "table_title": "Tableau 2 : Compte des biens", "page": 24,
                            "item": key, "item_fr": fr, "year": y, "value": v, "unit": u or "billion FCFA",
                            "flag": "ocr_repaired" if rep else ""})
    checks.append(check("T2 total X", d["total_goods_exports"], [a + b + c for a, b, c in zip(
        d["general_merchandise_exports"], d["merchanting_net_exports"], d["nonmonetary_gold_exports"])]))
    checks.append(check("T2 total M", d["total_goods_imports"], [a + b for a, b in zip(
        d["general_merchandise_imports"], d["nonmonetary_gold_imports"])]))
    checks.append(check("T2 balance", d["trade_balance"], [a - b for a, b in zip(d["total_goods_exports"], d["total_goods_imports"])]))
    checks.append(check("T2 balance = T1 goods", d["trade_balance"], t1["goods"]))
    t2 = d
    # ---- Tableau 4: exports by product (page 28)
    L = ocr_page(28)
    prods = [("sea_salt", "Sel marin", r"^Sel marin"), ("heavy_minerals", "Minerais lourds (zircon, titane)", r"^Minerais lours?"),
             ("petroleum_products", "Produits petroliers", r"^Produits p.troliers"),
             ("groundnut_products", "Produits arachidiers", r"^Produits arachidiers"), ("phosphates", "Phosphates", r"^Phosphates"),
             ("cotton", "Coton", r"^Coton"), ("horticultural_products", "Produits horticoles", r"^Produits horticoles"),
             ("fishery_products", "Produits de la peche (poissons, conserves)", r"^Produits de la p.che \(poissons, conserves\)"),
             ("cement", "Ciment", r"^Ciment"), ("phosphoric_acid", "Acide phosphorique", r"^Acide phosphorique"),
             ("fertilizer", "Engrais", r"^Engrais"), ("manufactured_articles", "Articles manufactures", r"^Articles manufactur"),
             ("other_exports", "Autres produits d'exportation", r"^Autres produits d.exportation")]
    spec = [(k, fr, p, None) for k, fr, p in prods] + [
        ("total_exports_fob_unadjusted", "TOTAL (Commerce General FOB non ajuste)", r"^TOTAL \(Commerce G.n.ral FOB non ajust.\)", None),
        ("adj_value", "Ajustements de valeur", r"^Ajustements de valeur", None),
        ("adj_timing", "Ajustements de chronologie", r"^Ajustements de chronologie", None),
        ("adj_coverage", "Ajustements de champ couvert", r"^Ajustements de champ couvert", None),
        ("exports_fob_adjusted", "EXPORTATIONS FOB AJUSTEES", r"^EXPORTATIONS FOB AJUSTEES", None)]
    r, d = rows_for("T4_exports_by_product", "Tableau 4 : Exportations de marchandises generales par principaux produits", 28, spec, L)
    allrows += r
    checks.append(check("T4 products sum", d["total_exports_fob_unadjusted"], [sum(d[k][i] for k, _, _ in prods) for i in range(6)]))
    checks.append(check("T4 adjusted", d["exports_fob_adjusted"], [d["total_exports_fob_unadjusted"][i] + d["adj_value"][i] +
                                                                    d["adj_timing"][i] + d["adj_coverage"][i] for i in range(6)]))
    checks.append(check("T4 adjusted = T2 X", d["exports_fob_adjusted"], t2["general_merchandise_exports"]))
    # ---- Tableau 7: imports CIF by product (page 34)
    L = ocr_page(34)
    prods7 = [("food_products", "Produits alimentaires", r"^Produits alimentaires"),
              ("other_consumer_goods", "Autres biens de consommation", r"^Autres biens de consommation"),
              ("petroleum_products", "Produits petroliers", r"^Produits p.troliers"),
              ("intermediate_goods", "Biens intermediaires", r"^Biens interm.diaires"),
              ("capital_goods", "Biens d'equipement", r"^Biens d.{1,3}quipement"),
              ("miscellaneous", "Produits divers", r"^Produits divers")]
    spec = [(k, fr, p, None) for k, fr, p in prods7] + [
        ("total_imports_cif_unadjusted", "Total (Commerce General CAF non ajuste)", r"^Total \(Commerce G.n.ral CAF non ajust.\)", None)]
    r, d = rows_for("T7_imports_by_product", "Tableau 7 : Evolution des importations (CAF) de marchandises generales", 34, spec, L)
    allrows += r
    checks.append(check("T7 products sum", d["total_imports_cif_unadjusted"], [sum(d[k][i] for k, _, _ in prods7) for i in range(6)]))
    # ---- Tableau 3: exports by destination (page 27), value/percent pairs
    L = ocr_page(27)
    dest = [("total", "Exportations", r"^Exportations"), ("eu", "Union Europeenne", r"^Union Europ.enne"),
            ("france", "dont France", r"^- dont France"), ("usa", "Etats-Unis", r"^Etats-Unis"), ("japan", "Japon", r"^Japon"),
            ("india", "Inde", r"^Inde"), ("china", "Chine", r"^Chine"), ("thailand", "Thailande", r"^Tha.lande"),
            ("ecowas", "CEDEAO", r"^CEDEAO"), ("waemu", "UEMOA", r"^UEMOA"), ("benin", "Benin", r"^B.nin"),
            ("burkina_faso", "Burkina faso", r"^Burkina faso"), ("cote_divoire", "Cote d'Ivoire", r"^C.te d.Ivoire"),
            ("guinea_bissau", "Guinee-Bissau", r"^Guin.e-Bissau"), ("mali", "Mali", r"^Mali"), ("niger", "Niger", r"^Niger"),
            ("togo", "Togo", r"^Togo"), ("other_ecowas", "AUTRES Etats CEDEAO", r"^AUTRES Etats CEDEAO"),
            ("nigeria", "Dont Nigeria", r"^Dont Nigeria"), ("gambia", "Gambie", r"^Gambie"), ("guinea", "R. Guinee", r"^R\. Guin.e"),
            ("mauritania", "Mauritanie", r"^Mauritanie"), ("other_clients", "Autres clients", r"^Autres clients"),
            ("americas", "Continent americain", r"^Continent am.ricain"), ("asia", "Continent asiatique", r"^Continent asiatique"),
            ("africa", "Continent africain", r"^Continent africain"), ("europe", "Continent europeen", r"^Continent europ.en"),
            ("other_regions", "Autres", r"^Autres(?! clients)")]
    hdr, _ = find(L, r"^Valeur %")
    d, flags = {}, {}
    totals = None
    for key, fr, pat in dest:
        i, end = find(L, pat, hdr)
        toks = [v for v, _ in numbers(L[i][end:], lead=1)]   # export values < 10,000 bn: one-digit thousands group

        def fits(v, pc, k):
            T = totals[k] if totals else v
            e = v / T * 100 if T else 0
            return pc is not None and (abs(pc - e) <= 0.25 or abs(pc / 10 - e) <= 0.25)

        def consistent(p, k):
            """How many of the remaining years pair up cleanly if the next value starts at token p."""
            n = 0
            while k < 6 and p + 1 < len(toks) and fits(toks[p], toks[p + 1], k):
                n, p, k = n + 1, p + 2, k + 1
            return n

        vals, fl, p = [], [], 0
        for k in range(6):
            v = toks[p]
            T = totals[k] if totals else v
            nxt = toks[p + 1] if p + 1 < len(toks) else None
            exp_pct = v / T * 100 if T else 0
            if nxt is not None and abs(nxt - exp_pct) <= 0.25:
                p += 2
                fl.append("")
            elif nxt is not None and abs(nxt / 10 - exp_pct) <= 0.25:
                p += 2
                fl.append("ocr_repaired_pct")
            elif nxt is not None and nxt < 100 and consistent(p + 2, k + 1) >= consistent(p + 1, k + 1):
                p += 2                      # value misread, percent readable: keep alignment, flag value
                fl.append("value_misread")
            else:
                p += 1                      # percent unreadable (e.g. 'LEA')
                fl.append("pct_unreadable")
            if (key, YEARS[k]) in MANUAL:
                v, note = MANUAL[(key, YEARS[k])]
                fl[-1] = "manual_correction: " + note
            vals.append(v)
        if key == "total":
            totals = vals
        d[key], flags[key] = vals, fl
        for y, v, f in zip(YEARS, vals, fl):
            allrows.append({"table": "T3_exports_by_destination", "table_title": "Tableau 3 : Orientation geographique des exportations",
                            "page": 27, "item": key, "item_fr": fr, "year": y, "value": v, "unit": "billion FCFA", "flag": f})
    waemu_parts = ["benin", "burkina_faso", "cote_divoire", "guinea_bissau", "mali", "niger", "togo"]
    checks.append(check("T3 WAEMU = sum of partners", d["waemu"], [sum(d[k][i] for k in waemu_parts) for i in range(6)]))
    checks.append(check("T3 ECOWAS = WAEMU + other ECOWAS", d["ecowas"], [d["waemu"][i] + d["other_ecowas"][i] for i in range(6)]))
    checks.append(check("T3 continents = total", d["total"], [sum(d[k][i] for k in ["americas", "asia", "africa", "europe", "other_regions"])
                                                              for i in range(6)]))
    checks.append(check("T3 total = T2 X", d["total"], t2["general_merchandise_exports"]))
    # ---- Bulletin: inflation by WAEMU country (text layer)
    txt = subprocess.run(["pdftotext", "-layout", str(BMS), "-"], capture_output=True, text=True, check=True).stdout
    seg = txt[txt.find("Tableau 2.3.2.1"):txt.find("Tableau 2.3.2.2")]
    periods = ["2023", "2024", "2025", "2025-09", "2026-06", "2026-07", "2026-08", "2026-09"]
    infl = 0
    for line in seg.splitlines():
        m = re.match(r"^\s*(B.nin|Burkina|C.te d'Ivoire|Guin.e-Bissau|Mali|Niger|S.n.gal|Togo|UEMOA)\s+(.*)$", line)
        if m:
            vals = [float(x.replace(",", ".")) for x in re.findall(r"-?\d+,\d", m.group(2))]
            if len(vals) != 8:
                raise SystemExit(f"inflation row: {line}")
            for per, v in zip(periods, vals):
                allrows.append({"table": "BMS_T2.3.2.1_inflation", "table_title": "Tableau 2.3.2.1 : Evolution de l'inflation "
                                "dans les pays membres de l'UEMOA (%)", "page": 58, "item": m.group(1), "item_fr": m.group(1),
                                "year": per, "value": v, "unit": "percent; annual average for 2023-2025, year on year for months",
                                "flag": ""})
                infl += 1
    if infl != 72:
        raise SystemExit(f"inflation table: {infl} cells, expected 72")
    out = pd.DataFrame(allrows)
    sel = (out.table == "T3_exports_by_destination") & (out.year.isin([2023, 2024])) & \
        (out.item.isin(["ecowas", "other_ecowas", "nigeria", "gambia", "guinea"]))
    out.loc[sel, "flag"] = out.loc[sel, "flag"].fillna("").map(lambda f: (f + "; " if f else "") + T3_SUBTOTAL_NOTE)
    for name, year, note in SOURCE_ISSUES:
        if name.startswith("T1"):
            sel = (out.table == "T1_current_account") & (out.year == year) & (out.item == "current_account")
            out.loc[sel, "flag"] = "source_sum_discrepancy: " + note
    out["source"] = out["table"].map(lambda t: "BCEAO, Bulletin mensuel des statistiques, Septembre 2026" if t.startswith("BMS")
                                     else "BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (Sources: BCEAO/ANSD)")
    out["source_url"] = out["table"].map(lambda t: URL_BMS if t.startswith("BMS") else URL_BOP)
    out["retrieved"] = RET
    out.to_csv(ROOT / "data/clean/policy_national_bceao.csv", index=False)
    print(len(out), "rows written")
    print("\n".join(checks))
    print("ocr-repaired cells:", int((out.flag == "ocr_repaired").sum()), "| pct flags:",
          out[out.flag.str.startswith("pct") | (out.flag == "ocr_repaired_pct")].groupby("flag").size().to_dict())


if __name__ == "__main__":
    main()
