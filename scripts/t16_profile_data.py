#!/usr/bin/env python3
"""T1.6 country profile data builder (research brief support).

Builds the clean files behind research/profile-brief.md from the raw files in
data/raw/*/T1.6/. Nothing here is typed in by hand except the timeline event
wording, the evidence quotes and the page and paragraph pinpoints (PINPOINTS),
and every evidence quote and pinpoint is checked against its raw file when the
script runs. If a quote or pinpoint is not found, the script stops.

Run from the repo root:
    python3 scripts/t16_profile_data.py

Needs: pandas, openpyxl, pypdf  (pip install pandas openpyxl pypdf)

Outputs in data/clean/:
    t16_sen_longrun_wdi.csv    Senegal 1960 to 2025, selected WDI series, one row per year
    t16_sen_income_class.csv   World Bank income group by fiscal year (OGHIST file)
    t16_sen_mpo_vintages.csv   Growth, fiscal balance, current account and debt as printed
                               in each World Bank Macro Poverty Outlook edition
    t16_timeline_events.csv    Annotated timeline events, each checked against its raw file
    t16_brief_evidence.csv     The quote behind every cited claim in the brief (claim ids C01 to C72)
    t16_profile_stats.csv      Every data-based number quoted in the brief
"""

import html
import json
import re
import statistics
import sys
import unicodedata
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
CLEAN = ROOT / "data" / "clean"
RETRIEVED = "2026-11-07"
# Sources downloaded after the T1.6 pull, with their own date (also in data/MANIFEST.csv). A timeline event that
# uses one carries the latest download date among its sources in its `retrieved` column. E04 (IMF press release)
# and E12 (ANSD bulletin) do.
SOURCE_RETRIEVED = {"IMF-PR0478": "2026-11-25", "ANSD-BMSCE2605": "2026-11-09"}

WB = RAW / "worldbank" / "T1.6"
WDI = RAW / "wdi" / "T1.6"
WTO = RAW / "wto" / "T1.6"
BCEAO = RAW / "bceao" / "T1.6"
UNCTAD = RAW / "unctad" / "T1.6"
ANSD = RAW / "ansd"

WDI_SERIES = {
    "SP.POP.TOTL": "population",
    "SP.URB.TOTL.IN.ZS": "urban_pop_pct",
    "AG.SRF.TOTL.K2": "surface_area_km2",
    "AG.LND.TOTL.K2": "land_area_km2",
    "NY.GDP.MKTP.KD.ZG": "gdp_real_growth_pct",
    "NY.GDP.PCAP.KD": "gdp_pc_const2015_usd",
    "NY.GNP.PCAP.CD": "gni_pc_atlas_usd",
    "PA.NUS.FCRF": "xof_per_usd_official_avg",
    "DT.DOD.DECT.GN.ZS": "external_debt_stocks_pct_gni",
    "NV.AGR.TOTL.ZS": "agriculture_va_pct_gdp",
    "GC.DOD.TOTL.GD.ZS": "central_gov_debt_pct_gdp",
}

MPO_EDITIONS = [
    ("2024-04", "World Bank Macro Poverty Outlook, April 2024 (Spring Meetings)", "wb_mpo_ssa_2024_04.pdf"),
    ("2024-10", "World Bank Macro Poverty Outlook, October 2024 (Annual Meetings)", "wb_mpo_ssa_2024_10.pdf"),
    ("2025-04", "World Bank Macro Poverty Outlook, April 2025 (Spring Meetings)", "wb_mpo_ssa_2025_04.pdf"),
    ("2025-10", "World Bank Macro Poverty Outlook, October 2025 (Annual Meetings)", "wb_mpo_ssa_2025_10.pdf"),
    ("2026-04", "World Bank Macro Poverty Outlook, April 2026 (Spring Meetings)", "wb_mpo_ssa_2026_04.pdf"),
]
MPO_ROWS = {
    "Real GDP growth, at constant market prices": "real_gdp_growth_pct",
    "Current account balance (% of GDP)": "current_account_pct_gdp",
    "Fiscal balance (% of GDP)": "fiscal_balance_pct_gdp",
    "Debt (% of GDP)": "debt_pct_gdp",
}


# ----------------------------------------------------------------------------
# Text helpers
# ----------------------------------------------------------------------------
_text_cache = {}


def norm(s: str) -> str:
    """Normalize text for robust quote matching across PDF and HTML extraction."""
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("’", "'").replace("‘", "'").replace(" ", " ")
    s = re.sub(r"[‐‑‒–—―­-]", "", s)
    s = re.sub(r"\s+", "", s)
    return s.lower()


def raw_text(path: Path) -> str:
    if path in _text_cache:
        return _text_cache[path]
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        from pypdf import PdfReader

        reader = PdfReader(str(path))
        txt = "\n".join((p.extract_text() or "") for p in reader.pages)
    elif suffix in (".html", ".htm"):
        s = path.read_text(encoding="utf-8", errors="replace")
        s = re.sub(r"(?is)<script.*?</script>|<style.*?</style>", " ", s)
        s = re.sub(r"(?s)<[^>]+>", " ", s)
        txt = html.unescape(s)
    elif suffix == ".doc":
        # Word 97 file: the body text is stored as cp1252 bytes, so a plain decode is enough for matching.
        txt = path.read_bytes().decode("cp1252", errors="replace")
    else:
        txt = path.read_text(encoding="utf-8", errors="replace")
    _text_cache[path] = txt
    return txt


def check_quote(path: Path, quote: str, mode: str = "present") -> None:
    if mode == "proj":
        # quote format: PROJECT_ID|YYYY-MM-DD|name fragment  (World Bank Projects API file)
        pid, date, name = quote.split("|")
        pr = json.loads(path.read_text())["projects"].get(pid)
        if not pr or not str(pr.get("boardapprovaldate", "")).startswith(date) or name.lower() not in str(pr.get("project_name", "")).lower():
            sys.exit(f"PROJECT CHECK FAILED {quote}: {pr and (pr.get('boardapprovaldate'), pr.get('project_name'))}")
        return
    if mode == "json":
        # quote format for IMF DataMapper files: CODE|ISO3|YEAR|VALUE  (path is the datamapper folder)
        code, iso, year, val = quote.split("|")
        d = json.loads((path / f"imf_datamapper_{code}.json").read_text())
        got = d["values"][code].get(iso, {}).get(year)
        if val == "missing":
            if got is not None:
                sys.exit(f"JSON VALUE EXPECTED MISSING {code} {iso} {year}: {got}")
        elif val == "present":
            if got is None:
                sys.exit(f"JSON VALUE EXPECTED PRESENT {code} {iso} {year}")
        elif got is None or abs(float(got) - float(val)) > 1e-9:
            sys.exit(f"JSON CHECK FAILED {code} {iso} {year}: {got} != {val}")
        return
    if mode == "raw":
        # search the unprocessed file, e.g. for a link target inside an HTML attribute
        if quote not in path.read_text(encoding="utf-8", errors="replace"):
            sys.exit(f"RAW TEXT NOT FOUND in {path.relative_to(ROOT)}: {quote!r}")
        return
    found = norm(quote) in norm(raw_text(path))
    if mode == "present" and not found:
        sys.exit(f"EVIDENCE NOT FOUND in {path.relative_to(ROOT)}: {quote!r}")
    if mode == "absent" and found:
        sys.exit(f"TEXT EXPECTED TO BE ABSENT BUT FOUND in {path.relative_to(ROOT)}: {quote!r}")


# ----------------------------------------------------------------------------
# 1. WDI long-run series
# ----------------------------------------------------------------------------
def load_wdi():
    frames = []
    meta = {}
    for code, col in WDI_SERIES.items():
        f = WDI / f"SEN_{code}.json"
        d = json.loads(f.read_text())
        meta[code] = {"lastupdated": d[0].get("lastupdated"), "file": f}
        rows = d[1] or []
        s = pd.Series(
            {int(r["date"]): r["value"] for r in rows if r["value"] is not None},
            name=col,
            dtype="float64",
        )
        frames.append(s)
    df = pd.concat(frames, axis=1).sort_index()
    df = df.reindex(range(1960, max(df.index) + 1))
    df.index.name = "year"
    df.insert(0, "iso3", "SEN")
    return df, meta


# ----------------------------------------------------------------------------
# 2. Income classification history (OGHIST)
# ----------------------------------------------------------------------------
def load_oghist():
    import openpyxl

    wb = openpyxl.load_workbook(WB / "wb_oghist_income_class.xlsx", read_only=True, data_only=True)
    ws = wb["Country Analytical History"]
    rows = list(ws.iter_rows(values_only=True))
    fy_row = next(r for r in rows if r and r[1] == "Bank's fiscal year:")
    cy_row = next(r for r in rows if r and isinstance(r[1], str) and r[1].startswith("Data for calendar year"))
    sen = next(r for r in rows if r and r[0] == "SEN")
    labels = {"L": "Low income", "LM": "Lower middle income", "UM": "Upper middle income", "H": "High income"}
    out = []
    for j in range(2, len(fy_row)):
        fy = fy_row[j]
        if not fy:
            continue
        code = sen[j]
        out.append(
            {
                "iso3": "SEN",
                "wb_fiscal_year": fy,
                "fiscal_year_start": int("19" + fy[2:]) if int(fy[2:]) > 50 else int("20" + fy[2:]),
                "gni_data_year": cy_row[j],
                "income_group_code": code,
                "income_group": labels.get(code, code),
            }
        )
    return pd.DataFrame(out)


# ----------------------------------------------------------------------------
# 3. Macro Poverty Outlook tables, one row per edition x year x variable
# ----------------------------------------------------------------------------
def parse_mpo():
    from pypdf import PdfReader

    records = []
    coverage = []
    for edition, label, fname in MPO_EDITIONS:
        path = WB / fname
        reader = PdfReader(str(path))
        texts = [(p.extract_text() or "") for p in reader.pages]
        start = None
        for i, t in enumerate(texts):
            head = norm(t[:400])
            if head.startswith("senegal") or "senegal" in head[:40] or re.match(r"^\s*SENEGAL\b", t):
                start = i
                break
        if start is None:
            coverage.append((edition, label, fname, "no Senegal page in this edition"))
            continue
        found = False
        for i in (start, start + 1):
            lines = texts[i].split("\n")
            years = None
            for line in lines:
                toks = line.replace("Recent history and projections", "").split()
                if len(toks) == 6 and all(re.fullmatch(r"20\d\d[ef]?", t) for t in toks):
                    years = toks
                    break
            if not years:
                continue
            for line in lines:
                for lab, var in MPO_ROWS.items():
                    if line.strip().startswith(lab):
                        vals = line.strip()[len(lab):].split()
                        if len(vals) != 6:
                            sys.exit(f"MPO parse error {fname} p{i+1}: {line!r}")
                        for y, v in zip(years, vals):
                            records.append(
                                {
                                    "iso3": "SEN",
                                    "mpo_edition": edition,
                                    "mpo_edition_label": label,
                                    "year": int(y[:4]),
                                    "year_flag": {"e": "estimate", "f": "forecast"}.get(y[4:], "actual"),
                                    "variable": var,
                                    "value": float(v),
                                    "raw_file": str(path.relative_to(ROOT)),
                                    "pdf_page": i + 1,
                                }
                            )
                        found = True
            if found:
                coverage.append((edition, label, fname, f"Senegal table on PDF page {i+1}"))
                break
        if not found:
            sys.exit(f"MPO table not found for {fname}")
    df = pd.DataFrame(records)
    # Spot checks against the printed tables (read by eye from the PDFs on 2026-11-07).
    def val(ed, yr, var):
        s = df[(df.mpo_edition == ed) & (df.year == yr) & (df.variable == var)].value
        return float(s.iloc[0])

    assert val("2024-04", 2023, "debt_pct_gdp") == 79.5
    assert val("2025-04", 2023, "debt_pct_gdp") == 99.7
    assert val("2025-10", 2023, "debt_pct_gdp") == 111.0
    assert val("2026-04", 2025, "debt_pct_gdp") == 118.9
    assert val("2026-04", 2024, "fiscal_balance_pct_gdp") == -13.4
    return df, coverage


# ----------------------------------------------------------------------------
# 4. Timeline events (wording by T1.6, evidence checked against raw files)
# ----------------------------------------------------------------------------
SRC = {
    "BCEAO-CHRONO": ("BCEAO, Chronologie des evenements marquants de l'histoire de la BCEAO et de l'UMOA (Oct 2025 ed.)",
                     "https://cofeb.bceao.int/sites/default/files/2025-11/Chronologie_des_%C3%A9v%C3%A8nements_marquants_de_l%27histoire_de_la_BCEAO_et_de_l-UMOA_%C3%A9d._oct_2025.pdf",
                     BCEAO / "bceao_chronologie_bceao_umoa_oct2025.pdf"),
    "BCEAO-CFA": ("BCEAO, Histoire du franc CFA (web page)",
                  "https://www.bceao.int/fr/content/histoire-du-franc-cfa",
                  BCEAO / "bceao_histoire_du_franc_cfa.html"),
    "BCEAO-RPM2409": ("BCEAO, Rapport sur la politique monetaire dans l'UMOA, Septembre 2024",
                      "https://www.bceao.int/sites/default/files/2024-09/RAPPORT-SUR-LA-POLITIQUE-MONETAIRE-DANS-L-UMOA-SEPTEMBRE-2024.pdf",
                      BCEAO / "bceao_rpm_2024_09.pdf"),
    "BCEAO-RPM2603": ("BCEAO, Rapport sur la politique monetaire dans l'UMOA, Mars 2026",
                      "https://www.bceao.int/sites/default/files/2026-03/RAPPORT-SUR-LA-POLITIQUE-MONETAIRE-DANS-L-UMOA-DE-MARS-2026.pdf",
                      BCEAO / "bceao_rpm_2026_03.pdf"),
    "WB-CPF20": ("World Bank, Senegal Country Partnership Framework FY20-FY24 (Feb 2020)",
                 "https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf",
                 WB / "wb_cpf_fy20_24.pdf"),
    "WB-SAL80": ("World Bank News Release No. 81/39, 22 Dec 1980",
                 "https://documents.worldbank.org/curated/en/882201603900528809/pdf/Announcement-of-Senegal-to-Receive-Thirty-Million-US-Dollars-Loan-from-the-World-Bank-and-Thirty-Million-US-Dollars-from-IDA-for-Structural-Adjustment-on-December-22-1980.pdf",
                 WB / "wb_sal1_news_release_1980.pdf"),
    "WB-IEG89": ("World Bank OED, The World Bank and Senegal, 1960-87 (1989)",
                 "https://documents.worldbank.org/curated/en/922521533559327885/pdf/The-World-Bank-and-Senegal-1960-87.pdf",
                 WB / "wb_ieg_senegal_1960_87.pdf"),
    "WB-PROJ": ("World Bank Projects API, Senegal projects",
                "https://search.worldbank.org/api/v2/projects?format=json&countrycode_exact=SN&rows=500&fl=id,project_name,boardapprovaldate,closingdate,lendinginstr,totalamt,status,url&os=0",
                WB / "wb_projects_api_SN.json"),
    "WB-CAE06": ("World Bank IEG, Senegal Country Assistance Evaluation (2006)",
                 "https://documents.worldbank.org/curated/en/254461468166495238/pdf/36286.pdf",
                 WB / "wb_ieg_cae_2006.pdf"),
    "WB-HIPC04": ("IMF and IDA, Senegal Enhanced HIPC Initiative Completion Point Document (26 Mar 2004)",
                  "https://documents.worldbank.org/curated/en/689861583773296443/pdf/Senegal-Enhanced-Heavily-Indebted-Poor-Countries-HIPC-Debt-Initiative.pdf",
                  WB / "wb_hipc_completion_point_2004.pdf"),
    # Added 2026-11-25 (fix F-20261125-4): the 26 Mar 2004 staff document above only recommends the completion
    # point. The IMF announced that Senegal had reached it in this release of 19 Apr 2004, which dates event E04.
    "IMF-PR0478": ("IMF Press Release No. 04/78, 19 Apr 2004",
                   "https://www.imf.org/en/news/articles/2015/09/14/01/49/pr0478",
                   RAW / "imf" / "press-releases" / "pr0478_2004-04-19_senegal-hipc-completion-point.html"),
    "WB-PER12": ("World Bank, Senegal Public Expenditure Review (June 2012, French)",
                 "https://documents.worldbank.org/curated/en/258991468113966189/pdf/AAA820P107289000nal000Juin020120pdf.pdf",
                 WB / "wb_per_2012_fr.pdf"),
    "WTO-TPR17": ("WTO Trade Policy Review WT/TPR/S/362, Annex 7 Senegal (14 Sep 2017)",
                  "https://www.wto.org/english/tratop_e/tpr_e/s362-07_e.pdf",
                  WTO / "wto_tpr_s362_annex7_senegal_2017.pdf"),
    "WTO-MEM": ("WTO, Senegal member information page",
                "https://www.wto.org/english/thewto_e/countries_e/senegal_e.htm",
                WTO / "wto_senegal_member_page.htm"),
    "WB-OV": ("World Bank, Senegal country overview page (undated)",
              "https://www.worldbank.org/en/country/senegal/overview",
              WB / "wb_senegal_country_overview.html"),
    "WB-PID25": ("World Bank, Program Information Document P510613 (23 Apr 2025)",
                 "https://documents1.worldbank.org/curated/en/099042325235030909/pdf/P510613-fcae79c4-b620-4afd-9748-dd77bfd9581b.pdf",
                 WB / "wb_pid_p510613_2025_04.pdf"),
    "WB-SEU24": ("World Bank, Senegal Economic Update, June 2024",
                 "https://documents.worldbank.org/curated/en/099061024131035071/pdf/P500482184b7e40001a04f1cd9ea436625f.pdf",
                 WB / "wb_seu_2024_06.pdf"),
    "WB-MPO2404": ("World Bank Macro Poverty Outlook, April 2024",
                   "https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm24-ssa.pdf",
                   WB / "wb_mpo_ssa_2024_04.pdf"),
    "WB-MPO2410": ("World Bank Macro Poverty Outlook, October 2024",
                   "https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-am24-ssa.pdf",
                   WB / "wb_mpo_ssa_2024_10.pdf"),
    "WB-MPO2510": ("World Bank Macro Poverty Outlook, October 2025",
                   "https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-am25-ssa.pdf",
                   WB / "wb_mpo_ssa_2025_10.pdf"),
    "WB-MPOSSA": ("World Bank Macro Poverty Outlook, Sub-Saharan Africa page (current edition)",
                  "https://www.worldbank.org/en/publication/macro-poverty-outlook/mpo_ssa",
                  WB / "wb_mpo_ssa_landing_page.html"),
    "WTO-TPR03": ("WTO Trade Policy Review WT/TPR/S/119, Senegal, Chapter I (2003)",
                  "https://www.wto.org/english/tratop_e/tpr_e/s119-1_e.doc",
                  WTO / "wto_tpr_s119_ch1_senegal_2003.doc"),
    "UNCTAD-LDC": ("UNCTAD, UN list of Least Developed Countries (web page)",
                   "https://unctad.org/topic/least-developed-countries/list",
                   UNCTAD / "unctad_ldc_list.html"),
    "WDI-META": ("World Bank WDI API, country metadata for SEN",
                 "https://api.worldbank.org/v2/country/SEN?format=json",
                 WDI / "country_SEN.json"),
    "WDI-DEF": ("World Bank WDI API, indicator definition DT.DOD.DECT.GN.ZS",
                "https://api.worldbank.org/v2/indicator/DT.DOD.DECT.GN.ZS?format=json",
                WDI / "indicator_meta_DT.DOD.DECT.GN.ZS.json"),
    "WB-OGHIST": ("World Bank, historical income classifications (OGHIST.xlsx)",
                  "https://datacatalogfiles.worldbank.org/ddh-published/0037712/DR0090754/OGHIST.xlsx",
                  WB / "wb_oghist_income_class.xlsx"),
    "BCEAO-BDP24": ("BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (posted Sep 2026)",
                    "https://www.bceao.int/sites/default/files/2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf",
                    BCEAO / "bceao_bdp_peg_senegal_2024.pdf"),
    # Added 2026-11-30 (fix F-20261129-5, decisions G3.1 and G3.2). ANSD's May 2026 bulletin prints May 2025 as the
    # comparison month of Tableau 11 (exports by grouped product, million FCFA, PDF page 13), where the LNG line
    # "GAZ NATUREL LIQUEFIE" reads 9 004. That is the first month with a positive LNG value in any bulletin
    # (data/clean/ansd_bmsce_monthly.csv, series exports_lng), and it is E12's evidence for the first LNG exports in
    # 2025. From 2026-11-30 to 2026-12-08 it replaced the BCEAO March 2026 monetary policy report in E12. Since fix
    # F-20261207-5 (Cayden's decision 3 of Dec 1, DF3) the two sit side by side (see E12 and PINPOINTS below).
    "ANSD-BMSCE2605": ("ANSD, Bulletin mensuel des statistiques du commerce exterieur (BMSCE), May 2026 (Tableau 11, PDF page 13: LNG exports of May 2025)",
                       "https://www.ansd.sn/sites/default/files/2026-07/BMSCE_MAI_2026.pdf",
                       ANSD / "bmsce_2026_05.pdf"),
    "IMF-PR25282": ("IMF Press Release No. 25/282, 26 Aug 2025 (raw file downloaded by T1.8)",
                    "https://www.imf.org/en/news/articles/2025/08/26/pr25282-senegal-imf-staff-concludes-visit",
                    RAW / "imf" / "press" / "pr25282_2025-08-26_staff-visit-senegal.html"),
    "IMF-PR26282": ("IMF Press Release No. 26/282, 1 Sep 2026 (raw file downloaded by T1.8)",
                    "https://www.imf.org/en/news/articles/2026/09/01/pr26282-senegal-imf-reaches-sla-ecf-arrangement",
                    RAW / "imf" / "press" / "pr26282_2026-09-01_sla-ecf-senegal.html"),
    "IMF-WEO": ("IMF DataMapper API, World Economic Outlook October 2026 (raw files downloaded by T1.8)",
                "https://www.imf.org/external/datamapper/api/v1/{code}/SEN/CIV/GHA/MLI/MRT/NGA",
                RAW / "imf" / "datamapper"),
    "WB-MPO2504": ("World Bank Macro Poverty Outlook, April 2025",
                   "https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm25-ssa.pdf",
                   WB / "wb_mpo_ssa_2025_04.pdf"),
    "WB-MPO2604": ("World Bank Macro Poverty Outlook, April 2026",
                   "https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm26-ssa.pdf",
                   WB / "wb_mpo_ssa_2026_04.pdf"),
    "WDI": ("World Bank WDI API (country SEN)",
            "https://api.worldbank.org/v2/country/SEN/indicator/{code}?format=json&per_page=200&date=1960:2026",
            WDI),
}

# Each event: (id, priority, date, precision, year, label, description, [(src, quote), ...], [(wdi_code, year, rounded value), ...], [(project_id, approval date)])
EVENTS = [
    ("E01", "core", "1960", "year", 1960, "Independence (1960)",
     "Senegal becomes independent from France in 1960, first inside the Mali Federation (20 June) and on its own after the federation breaks up (20 August). It keeps 4 April as its independence day.",
     [("BCEAO-CHRONO", "Indépendance de la Fédération du Mali"),
      ("BCEAO-CHRONO", "Eclatement de la Fédération du Mali"),
      ("BCEAO-CHRONO", "le Sénégal choisira le 4 avril comme date d'indépendance"),
      ("WB-CPF20", "since gaining its independence from France in 1960")], [], []),
    ("E02", "core", "1980-12-18", "day", 1980, "First structural adjustment loan (1980)",
     "After bad harvests and the 1979 oil price rise, the World Bank approves Senegal's first structural adjustment loan and credit. It is the first support of this kind for a West African country.",
     [("WB-SAL80", "first time that the World Bank has provided this type of assistance to a West African nation"),
      ("WB-SAL80", "bad crop years"),
      ("WB-SAL80", "the oil price increases in 1979"),
      ("WB-IEG89", "introduction of structural adjustment lending in 1980")], [], [("P002311", "1980-12-18")]),
    ("E03", "core", "1994-01-12", "day", 1994, "CFA franc devalued 50% and WAEMU treaty signed (Jan 1994)",
     "On 12 January 1994 the CFA franc is devalued from 50 to 100 per French franc. Two days earlier the WAEMU treaty is signed in Dakar. Reforms to support private business follow.",
     [("BCEAO-CFA", "12 janvier 1994"),
      ("BCEAO-CFA", "1 FCFA = 0,01 FF"),
      ("BCEAO-CHRONO", "dévalué de 50%"),
      ("BCEAO-CHRONO", "Signature à Dakar du Traité"),
      ("WB-CAE06", "change the parity of the CFAF from 1FF = 50CFAF"),
      ("WB-CAE06", "The devaluation was followed by a range of measures")],
     [("PA.NUS.FCRF", 1993, 283.2), ("PA.NUS.FCRF", 1994, 555.2)], []),
    # E04 dated from the IMF's announcement (Press Release 04/78, 19 Apr 2004), not from the staff document of
    # 26 Mar 2004 that asked the Boards to decide (fix F-20261125-4).
    ("E04", "core", "2004-04", "month", 2004, "HIPC debt relief completed (2004)",
     "Senegal reaches the completion point of the enhanced HIPC debt relief initiative in 2004, after qualifying in June 2000. Multilateral debt relief (MDRI) follows in 2005. External debt falls from 35% of GNI in 2005 to 17% in 2006.",
     [("IMF-PR0478", "Senegal has reached its completion point under the enhanced Heavily Indebted Poor Countries (HIPC) Initiative"),
      ("IMF-PR0478", "Press Release No. 04/78"),
      ("IMF-PR0478", "April 19, 2004"),
      ("WB-CAE06", "2004, reached its completion point"),
      ("WB-HIPC04", "In June 2000, the Executive Boards of the IDA and the IMF agreed that Senegal had met the conditions for a decision point"),
      ("WB-HIPC04", "Completion Point Document"),
      ("WB-PER12", "PPTE (2004) et IADM (2005)")],
     [("DT.DOD.DECT.GN.ZS", 2005, 35.4), ("DT.DOD.DECT.GN.ZS", 2006, 16.6)], []),
    ("E05", "core", "2014", "year", 2014, "Plan Senegal Emergent and big oil find (2014)",
     "The government adopts the Plan Senegal Emergent (PSE), a development plan aiming at upper-middle-income status by 2035. The same year, exploration finds large oil deposits offshore (about 473 million barrels).",
     [("WTO-TPR17", "In 2014, the authorities adopted the Emerging Senegal Plan (PSE) for the period 2014-2023"),
      ("WTO-TPR17", "to enable the country to attain upper middle-income status by 2035"),
      ("WTO-TPR17", "In 2014, prospecting work revealed exploitable deposits with reserves estimated at 473 million barrels"),
      ("WB-CPF20", "The PSE, adopted in 2014"),
      ("WB-CPF20", "off-shore oil and gas discoveries")], [], []),
    ("E06", "core", "2024-03-24", "day", 2024, "Political transition (March 2024)",
     "Bassirou Diomaye Faye wins the presidential election on 24 March 2024 and becomes Senegal's fifth president. Ousmane Sonko becomes Prime Minister. The new government wins a parliamentary majority in the November 2024 legislative elections.",
     [("WB-OV", "President Bassirou Diomaye Diakhar Faye was elected on March 24, 2024, becoming Senegal's fifth president"),
      ("WB-PID25", "Ousmane Sonko (party head) became Prime Minister"),
      ("WB-PID25", "parliamentary majority in the November 2024 legislative elections")], [], []),
    ("E07", "core", "2024-06-11", "day", 2024, "First oil from Sangomar (June 2024)",
     "Oil production starts on 11 June 2024 at the offshore Sangomar field. Senegal had produced no oil before this.",
     [("BCEAO-BDP24", "marquée par le First Oil de Sangomar (11 juin)"),
      ("BCEAO-RPM2409", "la production de pétrole a démarré en juin 2024"),
      ("BCEAO-RPM2409", "Sangomar"),
      ("WTO-TPR17", "Senegal is not yet a producer of petroleum products"),
      ("WB-MPO2604", "start of hydrocarbon production in 2024")], [], []),
    ("E08", "core", "2025-02-12", "day", 2025, "Audit reveals hidden debt (Feb 2025)",
     "The Court of Auditors publishes its audit of 2019 to 2023 public finances. It puts end-2023 debt at 99.7% of GDP and the 2023 deficit at 12.3% of GDP, far above what had been reported.",
     [("WB-PID25", "made public on February"),
      ("WB-PID25", "The audit report assessed the end-2023 fiscal deficit at 12.3 percent and debt to GDP at 99.7 percent"),
      ("WB-MPO2504", "On 12th February, a Court of Auditors"),
      ("WB-MPO2504", "Central Government debt at 99.7 percent of GDP at end-2023")], [], []),
    ("E09", "optional", "1995-01-01", "day", 1995, "Joins the WTO (1995)",
     "Senegal joins the WTO on 1 January 1995. It had been a GATT member since 1963.",
     [("WTO-MEM", "Senegal has been a WTO member since 1 January 1995 and a member of GATT since 27 September 1963")], [], []),
    ("E10", "optional", "1999-01-01", "day", 1999, "CFA franc pegged to the euro (1999)",
     "The CFA franc is tied to the euro at a fixed rate of 655.957 per euro.",
     [("BCEAO-CFA", "1er janvier 1999"),
      ("BCEAO-CFA", "655,957 FCFA = 1 euro")], [], []),
    ("E11", "optional", "2020", "year", 2020, "COVID-19 shock (2020)",
     "Real GDP growth falls to 1.3% in 2020 as the COVID-19 pandemic hits.",
     [("WB-MPO2404", "as seen during the COVID-19 pandemic")],
     [("NY.GDP.MKTP.KD.ZG", 2020, 1.3)], []),
    # E12's evidence for the 2025 LNG exports is ANSD's export line (fix F-20261129-5) and, again since fix
    # F-20261207-5, BCEAO's March 2026 monetary policy report. Decision G3.1 had dropped the report on a checker's
    # finding that it held no LNG-shipment statement. It does (paragraph 112, PDF page 44), so Cayden's decision 3 of
    # Dec 1 (DF3) puts it back, with its paragraph and page checked through PINPOINTS below. The World Bank's June
    # 2024 expectation ("poised to commence production in 2025") stays out (G3.2 allows citing it "if at all"). Both
    # quotes also stay in BRIEF_CLAIMS.
    ("E12", "optional", "2025", "year", 2025, "First LNG exports (2025)",
     "The first well of the offshore GTA gas field opens on 31 December 2024 and Senegal ships its first liquefied natural gas in 2025. GTA straddles the sea border with Mauritania.",
     [("BCEAO-BDP24", "l'ouverture du premier puits de Grand Tortue Ahmeyim (GTA, 31 décembre)"),
      ("ANSD-BMSCE2605", "GAZ NATUREL LIQUEFIE"),
      ("ANSD-BMSCE2605", "9 004"),
      ("BCEAO-RPM2603", "démarrage des expéditions de gaz naturel liquéfié au Sénégal"),
      ("WB-CPF20", "The Grand Tortue/Ahmeyim (GTA) gas field, straddling the maritime border between Mauritania and Senegal")], [], []),
]

# Pinpoints printed after a source's name in one event's row of t16_timeline_events.csv (source_names column), as
# "(paragraph N, PDF page M)". Each is checked on its PDF page when the script runs: the paragraph number followed by
# the paragraph's opening words, then the event's quote later on the same page. Every key must name an event quote.
# (event id, source code) -> (PDF page, 1-based; paragraph number; opening words of the paragraph; quote)
# Added 2026-12-08 (fix F-20261207-5, DF3): paragraph 112 of BCEAO's March 2026 report, on 2025, lists the start of
# LNG shipments from Senegal among the reasons the WAEMU current account deficit narrowed.
PINPOINTS = {
    ("E12", "BCEAO-RPM2603"): (44, "112", "Sur l'année 2025, le déficit du compte courant",
                               "démarrage des expéditions de gaz naturel liquéfié au Sénégal"),
}


def check_pinpoint(path: Path, page: int, para: str, opening: str, quote: str) -> None:
    """Paragraph number and opening words, then the quote, all on one PDF page (1-based), with norm() matching."""
    from pypdf import PdfReader

    txt = norm(PdfReader(str(path)).pages[page - 1].extract_text() or "")
    start = txt.find(norm(f"{para}. {opening}"))
    if start < 0 or txt.find(norm(quote), start) < 0:
        sys.exit(f"PINPOINT CHECK FAILED in {path.relative_to(ROOT)}, PDF page {page}: paragraph {para} "
                 f"({opening!r}) followed by {quote!r}")


def build_events(wdi_df):
    projects = json.loads((WB / "wb_projects_api_SN.json").read_text())["projects"]
    rows = []
    for (eid, prio, date, prec, year, label, desc, quotes, wdi_checks, proj_checks) in EVENTS:
        src_codes = []
        for code, quote in quotes:
            name, url, path = SRC[code]
            check_quote(path, quote)
            if code not in src_codes:
                src_codes.append(code)
        for wcode, wyear, wval in wdi_checks:
            col = WDI_SERIES[wcode]
            got = round(float(wdi_df.loc[wyear, col]), 1)
            if got != wval:
                sys.exit(f"WDI check failed {eid}: {wcode} {wyear} = {got}, expected {wval}")
            if "WDI" not in src_codes:
                src_codes.append("WDI")
        for pid, appr in proj_checks:
            p = projects[pid]
            if not str(p.get("boardapprovaldate", "")).startswith(appr):
                sys.exit(f"Project check failed {eid}: {pid} approval {p.get('boardapprovaldate')}")
            if "WB-PROJ" not in src_codes:
                src_codes.append("WB-PROJ")
        files = []
        for c in src_codes:
            if c == "WDI":
                files += [str((WDI / f"SEN_{w[0]}.json").relative_to(ROOT)) for w in wdi_checks]
            else:
                files.append(str(SRC[c][2].relative_to(ROOT)))
        names = []
        for c in src_codes:
            name = SRC[c][0]
            if (eid, c) in PINPOINTS:
                page, para, opening, quote = PINPOINTS[(eid, c)]
                if (c, quote) not in quotes:
                    sys.exit(f"PINPOINT {eid} {c}: {quote!r} is not one of the event's quotes")
                check_pinpoint(SRC[c][2], page, para, opening, quote)
                name = f"{name} (paragraph {para}, PDF page {page})"
            names.append(name)
        rows.append(
            {
                "event_id": eid,
                "priority": prio,
                "date": date,
                "date_precision": prec,
                "year": year,
                "label": label,
                "description": desc,
                "source_codes": " | ".join(src_codes),
                "source_names": " | ".join(names),
                "source_urls": " | ".join(
                    SRC[c][1].format(code=wdi_checks[0][0]) if c == "WDI" else SRC[c][1] for c in src_codes
                ),
                "raw_files": " | ".join(dict.fromkeys(files)),
                "evidence_quotes": " | ".join(q for _, q in quotes),
                "retrieved": max(SOURCE_RETRIEVED.get(c, RETRIEVED) for c in src_codes),
                "evidence_checked_by_script": True,
            }
        )
    used = {(r["event_id"], c) for r in rows for c in r["source_codes"].split(" | ")}
    unused = sorted(set(PINPOINTS) - used)
    if unused:
        sys.exit(f"PINPOINTS name sources that no event uses: {unused}")
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------
# 4b. Claims in research/profile-brief.md, each with the quote that backs it
#     mode "present": the quote must be in the raw file
#     mode "absent":  the text must NOT be in the raw file (used to show a gap)
# ----------------------------------------------------------------------------
P, A = "present", "absent"
BRIEF_CLAIMS = [
    # 2. Geography
    ("C01", "Geography", "Senegal is at the westernmost point of Africa, on the Atlantic, in the Sahel",
     [("WB-CPF20", "Located on the Atlantic Ocean at the westernmost point of Africa and the Sahel", P)]),
    ("C02", "Geography", "Land neighbours are Mauritania, Mali, Guinea, The Gambia and Guinea-Bissau. Climate is tropical and dry",
     [("WB-OV", "Senegal is bordered by Mauritania, Mali, Guinea, The Gambia, and Guinea-Bissau", P),
      ("WB-OV", "With a tropical and dry climate", P)]),
    ("C03", "Geography", "Mauritania is north, Mali east, Guinea and Guinea-Bissau south. The Gambia is an enclave along the Gambia River",
     [("WTO-TPR03", "It has borders with Mauritania to the north, Mali to the east, and Guinea and Guinea-Bissau to the south", P),
      ("WTO-TPR03", "Gambia forms an enclave 24 to 50 km wide, covering some 470 km on each side of the Gambia River up to its estuary", P)]),
    ("C04", "Geography", "Senegal shares a sea border with Cabo Verde",
     [("WB-CPF20", "Senegal also shares a maritime border with the island nation of Cabo Verde", P)]),
    ("C05", "Geography", "About 700 km of coastline, EEZ of 180,000 km2, three main rivers",
     [("WTO-TPR03", "Senegal has 700 kilometres of coastline and its exclusive economic zone (EEZ) covers 180,000 km2", P),
      ("WTO-TPR03", "the Senegal River (1,700 km), the Gambia River (750 km) and the Casamance (300 km)", P)]),
    ("C06", "Geography", "Other area figures: 196,712 km2 (WTO 2017), almost 197,000 km2 of land (World Bank 2020), 196,000 km2 (WTO 2003)",
     [("WTO-TPR17", "Senegal is a coastal country with an area of 196,712 km", P),
      ("WB-CPF20", "It covers a land area of almost 197,000 square kilometers", P),
      ("WTO-TPR03", "covers an area of 196,000 km2", P)]),
    ("C07", "Geography", "Port of Dakar is the second largest in the subregion after Abidjan. Secondary ports are Saint-Louis, Kaolack, Ziguinchor",
     [("WTO-TPR17", "The Autonomous Port of Dakar is the second largest in the subregion, after the port of Abidjan, in terms of capacity", P),
      ("WTO-TPR17", "Total traffic in 2015 amounted to 15.2 million tonnes compared with 8.7 million in 2009", P),
      ("WTO-TPR17", "The other (secondary) ports are located in the regions of Saint-Louis, Kaolack and Ziguinchor", P)]),
    ("C08", "Geography", "At independence Dakar was one of the best ports in western Africa",
     [("WB-CAE06", "Dakar was one of the best ports", P)]),
    ("C09", "Geography", "Senegal is close to European and North American markets and a gateway for landlocked West African countries",
     [("WB-CPF20", "places it close to European and North American markets and makes it a gateway for landlocked countries in West Africa", P)]),
    ("C10", "Geography", "Dakar-Bamako corridor costs and the 2018 railway closure",
     [("WB-CPF20", "The Dakar-Bamako road and rail corridor between Senegal and Mali provides an important gateway", P),
      ("WB-CPF20", "with costs representing about 30 percent of merchandise value and transport times of up to 24 days", P),
      ("WB-CPF20", "The Dakar-Bamako railway line ceased operations in 2018", P)]),
    # 3. People
    ("C11", "People", "World Bank page population figure and Dakar concentration",
     [("WB-OV", "the country has a population of 18,032,473 people, nearly a quarter of whom live in the Dakar region (which accounts for only 0.3% of the country's territory)", P)]),
    ("C12", "People", "More than 60 percent of Senegalese are under 25 (2020)",
     [("WB-CPF20", "more than 60 percent of Senegalese are under 25 years old", P)]),
    ("C13", "People", "Largest ethnic groups are Wolof 37%, Pular 26%, Serer 17%",
     [("WB-CPF20", "with the Wolof (37 percent), Pular (26", P),
      ("WB-CPF20", "and Serer (17 percent) representing the three largest groups", P)]),
    ("C14", "People", "Sufi Islam is practiced by more than 90 percent",
     [("WB-CPF20", "The traditional form of Sufi Islam, practiced by more than 90 percent of the population", P)]),
    ("C15", "People", "French is the official language of the state and schools. Wolof is the main spoken language",
     [("WB-CPF20", "The Wolof language remains the dominant form of verbal communication among the population", P),
      ("WB-CPF20", "the state bureaucracy and the education system use French as their official language", P)]),
    # 4. Political system
    ("C16", "Political system", "Constitution adopted January 2001, amended in 2009, 2012 and 2016",
     [("WTO-TPR17", "The Constitution of the Republic of Senegal was adopted in January 2001, and amended three times during the review period: in 2009, in 2012 and in 2016", P)]),
    ("C17", "Political system", "Executive is the President plus a government led by a Prime Minister. President elected directly by absolute majority, five-year term, two consecutive terms at most",
     [("WTO-TPR17", "Executive power is vested in the President of the Republic, and the Government, led by a Prime Minister", P),
      ("WTO-TPR17", "The President of the Republic is elected by direct universal suffrage and by an absolute majority of votes cast", P),
      ("WTO-TPR17", "the presidential term of office is now five years (as against seven years previously)", P),
      ("WTO-TPR17", "the President may not serve more than two consecutive terms", P)]),
    ("C18", "Political system", "The 2016 referendum cut the presidential term from seven to five years",
     [("WB-CPF20", "the 2016 constitutional referendum, which reduced presidential mandates from seven to five years", P)]),
    ("C19", "Political system", "National Assembly elected for five years (150 deputies in 2017). Senate abolished again in 2012",
     [("WTO-TPR17", "Legislative power is exercised by the National Assembly, which currently comprises 150 deputies elected by direct universal suffrage for a term of five years", P),
      ("WTO-TPR17", "the Senate was again abolished in 2012", P)]),
    ("C20", "Political system", "Constitutional Council has seven members since 2017. 14 regions and 45 departements",
     [("WTO-TPR17", "Since 2017, the Constitutional Council has comprised of seven members", P),
      ("WTO-TPR17", "Senegal is organized into 14 regions, subdivided into 45 départements", P)]),
    ("C21", "Political system", "Presidents since 1960, no military coup, multi-party democracy since 1976",
     [("WB-CPF20", "Leopold Sedar Senghor (1960–1980), Abdou Diouf (1981–2000), Abdoulaye Wade (2000–2012) and Macky Sall (2012-present)", P),
      ("WB-CPF20", "It never experienced a military coup and has enjoyed expanding democratic freedoms since the introduction of multi-party democracy in 1976", P)]),
    ("C22", "Political system", "World Bank calls Senegal one of the most stable countries in Africa, with three peaceful transitions",
     [("WB-OV", "Senegal remains one of the most stable countries in Africa", P),
      ("WB-OV", "The country has experienced three peaceful political transitions since gaining independence in 1960", P)]),
    ("C23", "Political system", "Senegal is in WAEMU and ECOWAS, so the BCEAO sets monetary and exchange rate policy. The BCEAO is based in Dakar",
     [("WTO-TPR17", "Senegal is a member of both the West African Economic and Monetary Union (WAEMU) and the Economic Community of West African States (ECOWAS), so its monetary and foreign exchange policies are set by the Central Bank of West African States (BCEAO)", P),
      ("BCEAO-CFA", "dont le siège est fixé à Dakar", P),
      ("BCEAO-CFA", "le Bénin, le Burkina, la Côte d'Ivoire, la Guinée-Bissau, le Mali, le Niger, le Sénégal et le Togo, qui constituent l'Union Economique et Monétaire Ouest Africaine (UEMOA)", P)]),
    ("C24", "Political system", "Capital city in WDI metadata is Dakar. Income group is lower middle income",
     [("WDI-META", "\"capitalCity\":\"Dakar\"", P),
      ("WDI-META", "Lower middle income", P)]),
    # 5. Recent political history
    ("C25", "Recent politics", "June 2023 unrest led to internet and TV restrictions. Election uncertainty hit activity in H2 2023 and Q1 2024",
     [("WB-SEU24", "social unrest in June 2023 that led to the suspension of access to mobile internet and restricted television signals", P),
      ("WB-SEU24", "Political uncertainties linked to the presidential election affected economic activity during the second half of 2023 and in 2024Q1", P)]),
    ("C26", "Recent politics", "Non-oil growth slowed to 3.5% in 2024, largely because of turmoil around the election",
     [("WB-MPO2504", "non-oil GDP growth slowed to 3.5 percent in 2024", P),
      ("WB-MPO2504", "largely due to political turmoil surrounding the 2024 presidential election", P)]),
    ("C27", "Recent politics", "Faye elected 24 March 2024, fifth president, one of Africa's youngest leaders. Sonko became Prime Minister",
     [("WB-OV", "President Bassirou Diomaye Diakhar Faye was elected on March 24, 2024, becoming Senegal's fifth president", P),
      ("WB-PID25", "In March 2024, Bassirou D. Faye was elected as the fifth president of Senegal, becoming one of Africa's youngest leaders", P),
      ("WB-PID25", "Ousmane Sonko (party head) became Prime Minister", P)]),
    ("C28", "Recent politics", "Platform of economic sovereignty, stewardship of public resources and good governance. Parliamentary majority in November 2024",
     [("WB-PID25", "emphasizing economic sovereignty, efficient stewardship of public resources, and good governance", P),
      ("WB-PID25", "This mandate was bolstered by a parliamentary majority in the November 2024 legislative elections", P)]),
    ("C29", "Recent politics", "Senegal 2050, a 25-year vision unveiled in October 2024, aims at upper-middle income by 2050",
     [("WB-PID25", "the 25-year development vision unveiled by the GoS in October 2024", P),
      ("WB-PID25", "aiming to transition to an upper-middle income country by 2050", P)]),
    # 6. Development phases
    ("C30", "Phase 1", "Independence in 1960 via the Mali Federation. 4 April kept as independence day",
     [("BCEAO-CHRONO", "Indépendance de la Fédération du Mali", P),
      ("BCEAO-CHRONO", "Eclatement de la Fédération du Mali", P),
      ("BCEAO-CHRONO", "le Sénégal choisira le 4 avril comme date d'indépendance", P)]),
    ("C31", "Phase 1", "Starting conditions looked favorable, with a stable currency convertible against the French franc",
     [("WB-CAE06", "conditions looked reasonably favorable for economic development", P),
      ("WB-CAE06", "and its currency, the CFA franc (CFAF), was stable and convertible against the French franc", P)]),
    ("C32", "Phase 1", "Economy of millet and groundnuts, cattle, fishing, phosphates and services. Groundnut the dominant crop",
     [("WB-CAE06", "The economy consists of traditional agricultural products (millet and groundnut cultivation, nomadic cattle raising), resource processing activities (fishing, phosphates-based chemicals), and a large services sector (trade, transport, and tourism)", P),
      ("WB-CAE06", "Groundnut remained the dominant agricultural crop", P)]),
    ("C33", "Phase 1", "About 70% of the labor force in agriculture. Weather drove swings in farm output and GDP",
     [("WB-IEG89", "an estimated 70% of the labor force continues to be principally employed in agriculture", P),
      ("WB-IEG89", "largely a result of the vagaries of the weather", P)]),
    ("C34", "Phase 1", "By 1987 real income per person was below its 1960 level",
     [("WB-IEG89", "real per capita income is now below the level reached in 1960", P)]),
    ("C35", "Phase 1", "Joined the World Bank on 31 August 1962. WAMU treaty signed 12 May 1962",
     [("WB-IEG89", "Senegal became a member of the Bank on August 31, 1962", P),
      ("BCEAO-CHRONO", "traité du 12 mai 1962 instituant l'Union Monétaire Ouest Africaine", P)]),
    ("C36", "Phase 2", "Bad harvests and the 1979 oil price rise. Recovery program launched December 1979",
     [("WB-SAL80", "bad crop years in 1977/78", P),
      ("WB-SAL80", "the oil price increases in 1979", P),
      ("WB-SAL80", "In December 1979, the government launched the Economic and Financial Recovery Program", P)]),
    ("C37", "Phase 2", "First structural adjustment loan and credit, the first for a West African nation",
     [("WB-SAL80", "a loan of $30 million and IDA a credit of SDR 22.9 million ($30 million)", P),
      ("WB-SAL80", "first time that the World Bank has provided this type of assistance to a West African nation", P)]),
    ("C38", "Phase 2", "Structural adjustment lending was one third of World Bank commitments up to 1987 and started in 1980",
     [("WB-IEG89", "Structural adjustment lending has accounted for one-third of the total volume of commitments", P),
      ("WB-IEG89", "introduction of structural adjustment lending in 1980", P)]),
    ("C39", "Phase 2", "Peg became overvalued in the mid-1980s. Senegal could not devalue alone, so adjustment fell on spending cuts",
     [("WB-CAE06", "the fixed parity with the French franc had become incompatible with the sustained deterioration of the CFA zone's terms of trade", P),
      ("WB-CAE06", "the sharp appreciation of the French franc against the", P),
      ("WB-CAE06", "As Senegal could not independently undertake a devaluation of the nominal exchange rate, the burden of adjustment fell heavily on expenditure reduction", P)]),
    ("C40", "Phase 2", "Growth 2.2% a year in 1985-93, below population growth. Per capita GDP fell 1.6% a year in 1990-93",
     [("WB-CAE06", "GDP growth averaged 2.2 percent a year, lower than the population growth rate", P),
      ("WB-CAE06", "per capita GDP declined by 1.6 percent a year", P)]),
    ("C41", "Phase 3", "Devaluation of 12 January 1994 from 50 to 100 CFA francs per French franc",
     [("BCEAO-CHRONO", "dévalué de 50%", P),
      ("BCEAO-CFA", "12 janvier 1994", P),
      ("BCEAO-CFA", "1 FCFA = 0,01 FF", P),
      ("WB-CAE06", "change the parity of the CFAF from 1FF = 50CFAF", P),
      ("WB-CAE06", "the prevailing rate since 1948", P)]),
    ("C42", "Phase 3", "WAEMU treaty signed in Dakar on 10 January 1994, in force 1 August 1994",
     [("BCEAO-CHRONO", "10 janvier", P),
      ("BCEAO-CHRONO", "Signature à Dakar du Traité", P),
      ("BCEAO-CHRONO", "Entrée en vigueur du Traité de", P)]),
    ("C43", "Phase 3", "A stabilization program and reforms started in 1994 with IMF and World Bank support",
     [("WTO-TPR03", "A macroeconomic stabilization programme and structural reforms were launched in 1994, with IMF and World Bank support", P),
      ("WTO-TPR03", "liberalization of prices", P),
      ("WTO-TPR03", "privatization of State enterprises", P)]),
    ("C44", "Phase 3", "External debt ratios worsened after the devaluation",
     [("WB-CAE06", "Senegal's external debt ratios worsened", P)]),
    ("C45", "Phase 4", "Growth averaged 4.4% a year in 1994-2004",
     [("WB-CAE06", "Between 1994 and 2004 Senegal grew at an average rate of 4.4 percent per year", P)]),
    ("C46", "Phase 4", "HIPC decision point June 2000, completion point 2004, MDRI 2005",
     [("WB-HIPC04", "In June 2000, the Executive Boards of the IDA and the IMF agreed that Senegal had met the conditions for a decision point", P),
      ("WB-HIPC04", "March 26, 2004", P),
      ("WB-CAE06", "2004, reached its completion point", P),
      ("WB-PER12", "PPTE (2004) et IADM (2005)", P)]),
    ("C47", "Phase 4", "Senegal became an LDC in April 2001 and is scheduled to graduate in 2029",
     [("WTO-TPR03", "In April 2001, Senegal became a", P),
      ("WTO-TPR03", "least developed country (LDC)", P),
      ("UNCTAD-LDC", "Cambodia and Senegal are scheduled for graduation in 2029", P)]),
    ("C48", "Phase 4", "WTO member since 1 January 1995, GATT since 27 September 1963",
     [("WTO-MEM", "Senegal has been a WTO member since 1 January 1995 and a member of GATT since 27 September 1963", P)]),
    ("C49", "Phase 4", "CFA franc fixed to the euro at 655.957 from 1 January 1999",
     [("BCEAO-CFA", "1er janvier 1999", P),
      ("BCEAO-CFA", "655,957 FCFA = 1 euro", P)]),
    ("C50", "Phase 5", "PSE adopted in 2014, aiming at upper middle-income status by 2035 (WTO) or middle-income status by 2035 (World Bank)",
     [("WTO-TPR17", "In 2014, the authorities adopted the Emerging Senegal Plan (PSE) for the period 2014-2023", P),
      ("WTO-TPR17", "to enable the country to attain upper middle-income status by 2035", P),
      ("WTO-TPR17", "Government of Senegal (2014), Emerging Senegal Plan, February", P),
      ("WB-CPF20", "It aims to achieve middle-income status for Senegal by 2035. The PSE, adopted in 2014, has three", P)]),
    ("C51", "Phase 5", "PSE axes and action plans PAP1 (2014-2018), PAP2 (2019-2023), PAP3",
     [("WB-CPF20", "(a) transforming the structure of the economy to support strong and sustainable growth", P),
      ("WB-CPF20", "PAP1, the action plan for the 2014-2018 phase of the PSE and began implementation of PAP2 for the PSE period 2019-2023", P),
      ("WB-MPO2404", "PAP3 of the government's Plan Senegal Emergent", P)]),
    ("C52", "Phase 5", "Growth averaged about 6% in 2014-19 and about 4% in 2020-23",
     [("WB-PID25", "economic growth averaged six percent over 2014-19 before declining to four percent over 2020-23 in a context of overlapping global shocks", P)]),
    ("C53", "Phase 5", "Oil and gas discoveries 2014 to 2017. Sangomar and GTA sizes",
     [("WB-SEU24", "Noteworthy oil and gas discoveries in Senegal, spanning from 2014 to 2017", P),
      ("WB-SEU24", "the Sangomar field, set to begin production in mid-2024, boasts recoverable oil reserves of 560 million barrels", P),
      ("WTO-TPR17", "In 2014, prospecting work revealed exploitable deposits with reserves estimated at 473 million barrels", P),
      ("WB-CPF20", "is estimated at about 15 trillion cubic feet of gas", P),
      ("WB-CPF20", "The Grand Tortue/Ahmeyim (GTA) gas field, straddling the maritime border between Mauritania and Senegal", P)]),
    ("C54", "Phase 5", "Start dates slipped: 2021 expected in 2017, gas 2022 and oil 2023 expected in 2020, GTA postponed several times",
     [("WTO-TPR17", "Production start-up is foreseen for 2021", P),
      ("WB-CPF20", "Hydrocarbons production (gas in 2022, oil in 2023)", P),
      ("WB-SEU24", "The project, initially set for a 2022 start, has faced successive postponements", P),
      ("WB-SEU24", "first to 2023, then to mid-2024, and now to the final quarter of 2024", P)]),
    ("C55", "Phase 5", "Before 2024 Senegal produced only small amounts of onshore gas for power, and no oil",
     [("WTO-TPR17", "Natural gas is exploited by Fortesa International Sénégal", P),
      ("WTO-TPR17", "Since 2015, gas production has been used entirely for the generation of electricity", P),
      ("WTO-TPR17", "Senegal is not yet a producer of petroleum products", P)]),
    ("C56", "Phase 5", "The 2020 World Bank strategy says Senegal recently became lower-middle income after decades as low income (contradicted by OGHIST)",
     [("WB-CPF20", "following the GDP rebasing, Senegal has recently joined the ranks of lower-middle income countries (LMIC) after several decades of being classified as a low-income country", P)]),
    ("C57", "Phase 6", "Oil started June 2024 at Sangomar. Gas expected 2025",
     [("BCEAO-RPM2409", "la production de pétrole a démarré en juin 2024", P),
      ("BCEAO-RPM2409", "La production du gaz devrait, pour sa part, démarrer en 2025", P),
      ("BCEAO-RPM2409", "Sangomar", P),
      ("WB-MPO2604", "start of hydrocarbon production in 2024", P)]),
    ("C58", "Phase 6", "LNG shipments from Senegal started in 2025",
     [("BCEAO-RPM2603", "démarrage des expéditions de gaz naturel liquéfié au Sénégal", P),
      ("BCEAO-RPM2603", "Sur l'année 2025, le déficit du compte courant", P)]),
    ("C59", "Phase 6", "Growth 6.1% in 2024 and 6.7% in 2025, driven by oil and gas. Forecast 2.2% in 2026",
     [("WB-MPO2604", "Real GDP growth is estimated at 6.7 percent in 2025", P),
      ("WB-MPO2604", "up from 6.1 percent in 2024", P),
      ("WB-MPO2604", "driven by a strong expansion in oil and gas production", P),
      ("WB-MPO2604", "Real GDP growth is forecasted to slow to 2.2 percent in 2026", P)]),
    ("C60", "Phase 6", "Current account deficit fell from 12.5% of GDP in 2024 to 5.5% in 2025 on hydrocarbon exports. Hydrocarbon FDI contracted",
     [("WB-MPO2604", "The current account deficit narrowed sharply from 12.5 percent of GDP in 2024 to 5.5 percent in 2025, driven by a surge in hydrocarbon exports", P),
      ("WB-MPO2604", "hydrocarbon-related foreign direct investment contracted", P)]),
    ("C61", "Phase 6", "Court of Auditors report of 12 February 2025, requested by the new government, found severe misreporting for 2019-2023",
     [("WB-PID25", "made public on February", P),
      ("WB-PID25", "The report, requested by the new Government, revealed severe fiscal misreporting during the period 2019", P),
      ("WB-MPO2504", "On 12th February, a Court of Auditors", P)]),
    ("C62", "Phase 6", "End-2023 deficit 12.3% and debt 99.7% of GDP, 7.4 and 20 points above official figures",
     [("WB-PID25", "The audit report assessed the end-2023 fiscal deficit at 12.3 percent and debt to GDP at 99.7 percent, 7.40 and 20 percentage points higher, respectively, than previously reported official figures", P),
      ("WB-MPO2504", "Central Government debt at 99.7 percent of GDP at end-2023", P)]),
    ("C63", "Phase 6", "Sources of the hidden debt and spending",
     [("WB-PID25", "undisclosed expenditures financed by project loans", P),
      ("WB-PID25", "extra-budgetary expenditure", P),
      ("WB-PID25", "not included as debt in the fiscal framework and non-regularized Treasury advances", P)]),
    ("C64", "Phase 6", "Investors and rating agencies reacted. Borrowing costs rose and ratings were cut",
     [("WB-PID25", "Ratings agencies and investors reacted negatively", P),
      ("WB-MPO2604", "raising borrowing costs, and triggering credit rating downgrades", P)]),
    ("C65", "Phase 6", "Debt 122.7% of GDP in 2024 and an estimated 118.9% in 2025. Deficit 8.1% in 2025. New baseline after the fiscal review",
     [("WB-MPO2604", "Central government debt is estimated to have declined to 118.9 percent of GDP in 2025, from 122.7 percent in 2024", P),
      ("WB-MPO2604", "The overall fiscal deficit narrowed to 8.1 percent of GDP in 2025", P),
      ("WB-MPO2510", "fiscal review efforts provided a new baseline", P)]),
    ("C66", "Phase 6", "World Bank page says the findings underscore the urgency of debt treatment. Its 2025 deficit and 2026 growth differ from the April 2026 MPO",
     [("WB-OV", "underscoring the urgency of debt treatment and stronger public financial management", P),
      ("WB-OV", "The fiscal deficit is estimated at 6.4% of GDP in 2025", P),
      ("WB-OV", "but is slowing to 2.7% in 2026", P)]),
    ("C67", "Phase 6", "No Senegal page in the October 2024 MPO, and Senegal is not listed on the current MPO Africa page",
     [("WB-MPO2410", "Senegal", A),
      ("WB-MPOSSA", "Senegal", A),
      ("WB-MPOSSA", "related/mpo-civ.pdf", "raw"),
      ("WB-MPOSSA", "related/mpo-sen.pdf", A)]),
    # 7. Structure and trade-relevant context
    ("C68", "Structure", "Services about 60% of GDP, agriculture about 15%, manufacturing about 13%. Remittances about 11% of GDP (2009-2016)",
     [("WTO-TPR17", "The Senegalese economy is largely built on services, which account for around 60% of GDP", P),
      ("WTO-TPR17", "varied around 15% of GDP, while the manufacturing share is about 13%", P),
      ("WTO-TPR17", "These transfers represent approximately 11% of GDP per year", P)]),
    ("C69", "Structure", "Main foreign exchange earners and France's share of new foreign investment (2020)",
     [("WB-CPF20", "the economy currently gains most of its foreign exchange from fisheries, phosphates, groundnuts, tourism and services", P),
      ("WB-CPF20", "While France still provides about a third of new foreign investments", P)]),
    ("C70", "Structure", "The CFA franc removes monetary policy control and favors imports, but has brought more fiscal and price stability",
     [("WB-CPF20", "depriving authorities of control over their monetary policy, favoring imports and tying Senegal to economies with a different profile", P),
      ("WB-CPF20", "has allowed a higher degree of fiscal and price stability compared to other countries in Sub-Saharan Africa", P)]),
    ("C71", "Structure", "December 2019 agreement to reform the CFA franc (rename to Eco, keep the euro peg, close the operations account)",
     [("BCEAO-CHRONO", "le changement de nom du franc CFA qui deviendra", P),
      ("BCEAO-CHRONO", "la parité fixe entre l'Eco et l'Euro, la suppression", P),
      ("BCEAO-CHRONO", "du compte d'opérations", P),
      ("BCEAO-CHRONO", "la fin de la participation des représentants de la France dans le Comité de Politique Monétaire", P)]),
    ("C72", "Cautions", "WDI external debt covers public, publicly guaranteed and private debt",
     [("WDI-DEF", "Total external debt is the sum of public, publicly guaranteed, and private nonguaranteed long-term debt", P)]),
    ("C78", "Phase 2", "Adjustment credits followed in 1986, 1987 and 1990, then sector adjustment credits in 1995 and a trade reform adjustment loan in 2000",
     [("WB-PROJ", "P002311|1980-12-18|Structural Adjustment Credit Project (01)", "proj"),
      ("WB-PROJ", "P002334|1986-02-04|Structural Adjustment Credit Project (02)", "proj"),
      ("WB-PROJ", "P002340|1987-05-21|Structural Adjustment Credit Project (03)", "proj"),
      ("WB-PROJ", "P002338|1990-02-08|Structural Adjustment Credit Project (04)", "proj"),
      ("WB-PROJ", "P002364|1995-02-16|Private Sector Adjustment and Competitiveness Credit", "proj"),
      ("WB-PROJ", "P002356|1995-06-06|Agricultural Sector Adjustment Project", "proj"),
      ("WB-PROJ", "P055471|2000-09-14|Trade Reform and Competitiveness Project", "proj")]),
    ("C79", "Cautions", "Reserve figures conflict: the June 2024 World Bank update gives GTA about 1 billion barrels of oil and 40 trillion cubic feet of gas, the 2020 World Bank strategy about 15 trillion cubic feet",
     [("WB-SEU24", "the GTA field, poised to commence production in 2025, unveils reserves of approximately 1 billion barrels of oil and 40 trillion cubic feet", P),
      ("WB-CPF20", "is estimated at about 15 trillion cubic feet of gas", P)]),
    ("C80", "Phase 6", "The World Bank expects growth to slow in 2026 as hydrocarbon output eases from its 2025 peak and fiscal consolidation weighs on activity",
     [("WB-MPO2604", "as hydrocarbon production, already at capacity, eases from its 2025 peak and fiscal consolidation weighs on domestic activity", P)]),
    ("C73", "Phase 6", "First oil at Sangomar on 11 June 2024 and first GTA gas well on 31 December 2024",
     [("BCEAO-BDP24", "marquée par le First Oil de Sangomar (11 juin)", P),
      ("BCEAO-BDP24", "l'ouverture du premier puits de Grand Tortue Ahmeyim (GTA, 31 décembre)", P)]),
    ("C74", "Phase 6", "A reconciliation by an audit firm raised end-2023 central government debt from 74.4% to 111.0% of GDP. End-2024 debt was 118.8%",
     [("IMF-PR25282", "revise the stock of central government debt from 74.4 percent to 111.0 percent of GDP at end-2023", P),
      ("IMF-PR25282", "At end-2024, the revised debt statistics show central government debt reached 118.8 percent of GDP", P),
      ("IMF-PR25282", "The Court of Auditors' report confirmed significant data misreporting for the 2019-2023 period", P),
      ("IMF-PR25282", "Forvis Mazars, an international audit firm, conducted a comprehensive reconciliation exercise", P)]),
    ("C75", "Phase 6", "IMF staff-level agreement of 1 Sep 2026 on a 36-month ECF of about US$2.2 billion for 2026 to 2029, subject to Board approval and to corrective actions on misreporting. Authorities intend to seek a debt treatment",
     [("IMF-PR26282", "IMF staff and the Senegalese authorities reached a staff-level agreement on key economic policies that could underpin a new Extended Credit Facility (ECF) arrangement", P),
      ("IMF-PR26282", "The agreement is subject to IMF Management and Executive Board approval", P),
      ("IMF-PR26282", "36-month arrangement under The Extended Credit Facility (ECF)", P),
      ("IMF-PR26282", "Financial envelope: about US$2.2 billion", P),
      ("IMF-PR26282", "Program period: 2026", P),
      ("IMF-PR26282", "request for a waiver in the misreporting case prior to Executive Board approval", P),
      ("IMF-PR26282", "Authorities have announced their intention to seek a debt treatment to restore debt sustainability", P)]),
    ("C76", "Phase 6", "2025 growth 6.7% as oil entered its first full year. Non-hydrocarbon growth eased to 2.2% in 2025",
     [("IMF-PR26282", "Senegal's overall economy grew by 6.7 percent in 2025 as oil production entered its first full year", P),
      ("IMF-PR26282", "Non-hydrocarbon GDP growth eased to 2.2 percent in 2025", P)]),
    ("C77", "Cautions", "IMF WEO general government gross debt 120.6% (2023), 136.1% (2024), 127.7% (2025). WEO October 2026 has no Senegal figures after 2025 while Cote d'Ivoire runs to 2031",
     [("IMF-WEO", "GGXWDG_NGDP|SEN|2023|120.6", "json"),
      ("IMF-WEO", "GGXWDG_NGDP|SEN|2024|136.1", "json"),
      ("IMF-WEO", "GGXWDG_NGDP|SEN|2025|127.7", "json"),
      ("IMF-WEO", "GGXWDG_NGDP|SEN|2026|missing", "json"),
      ("IMF-WEO", "GGXWDG_NGDP|CIV|2031|present", "json")]),
]


def build_brief_evidence():
    rows = []
    for cid, section, claim, quotes in BRIEF_CLAIMS:
        for code, quote, mode in quotes:
            name, url, path = SRC[code]
            check_quote(path, quote, mode)
            rows.append(
                {
                    "claim_id": cid,
                    "brief_section": section,
                    "claim": claim,
                    "source_code": code,
                    "source_name": name,
                    "source_url": url,
                    "raw_file": str((path / f"imf_datamapper_{quote.split('|')[0]}.json").relative_to(ROOT)) if mode == "json" else str(path.relative_to(ROOT)),
                    "check": {P: "quote present in raw file", A: "text absent from raw file",
                              "raw": "string present in unprocessed raw file",
                              "json": "value check CODE|ISO3|YEAR|VALUE in raw JSON",
                              "proj": "project check ID|approval date|name in raw JSON"}[mode],
                    "quote": quote,
                    "retrieved": RETRIEVED,
                }
            )
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------
# 5. Numbers quoted in the brief
# ----------------------------------------------------------------------------
def build_stats(wdi, meta, inc, mpo):
    stats = []

    def add(sid, value, unit, period, desc, series, raw):
        stats.append(
            {
                "stat_id": sid,
                "value": value,
                "unit": unit,
                "period": period,
                "description": desc,
                "source_series": series,
                "raw_file": raw,
            }
        )

    def wfile(code):
        return str((WDI / f"SEN_{code}.json").relative_to(ROOT))

    g = wdi["gdp_real_growth_pct"]
    pc = wdi["gdp_pc_const2015_usd"]
    for a, b in [(1961, 1979), (1980, 1993), (1995, 2013), (2014, 2019), (2021, 2023), (2024, 2025)]:
        v = round(statistics.mean(g.loc[a:b].dropna()), 1)
        add(f"growth_avg_{a}_{b}", v, "percent per year", f"{a}-{b}",
            f"Average real GDP growth, simple mean of annual rates {a} to {b}", "WDI NY.GDP.MKTP.KD.ZG", wfile("NY.GDP.MKTP.KD.ZG"))
    for y in (1993, 1994, 2011, 2020, 2024, 2025):
        add(f"growth_{y}", round(float(g.loc[y]), 2), "percent", str(y), f"Real GDP growth in {y}",
            "WDI NY.GDP.MKTP.KD.ZG", wfile("NY.GDP.MKTP.KD.ZG"))
    for y in (1960, 1979, 1980, 1993, 1994, 2010, 2013, 2019, 2023, 2025):
        add(f"gdp_pc_{y}", int(round(float(pc.loc[y]))), "constant 2015 US$", str(y), f"Real GDP per person in {y}",
            "WDI NY.GDP.PCAP.KD", wfile("NY.GDP.PCAP.KD"))
    low_year = int(pc.loc[1960:2025].idxmin())
    add("gdp_pc_low_year", low_year, "year", "1960-2025", "Year with the lowest real GDP per person", "WDI NY.GDP.PCAP.KD", wfile("NY.GDP.PCAP.KD"))
    first_back = next(y for y in range(1962, 2026) if pc.loc[y] > pc.loc[1960])
    add("gdp_pc_first_year_above_1960_after_1961", first_back, "year", "1962-2025",
        "First year after 1961 in which real GDP per person is above its 1960 level", "WDI NY.GDP.PCAP.KD", wfile("NY.GDP.PCAP.KD"))
    add("gdp_pc_change_1960_2025_pct", int(round((pc.loc[2025] / pc.loc[1960] - 1) * 100)), "percent", "1960-2025",
        "Change in real GDP per person from 1960 to 2025", "WDI NY.GDP.PCAP.KD", wfile("NY.GDP.PCAP.KD"))
    add("gdp_pc_change_1994_2025_pct", int(round((pc.loc[2025] / pc.loc[1994] - 1) * 100)), "percent", "1994-2025",
        "Change in real GDP per person from 1994 to 2025", "WDI NY.GDP.PCAP.KD", wfile("NY.GDP.PCAP.KD"))
    add("population_multiple_1960_2025", round(float(wdi.loc[2025, "population"] / wdi.loc[1960, "population"]), 1), "times", "1960-2025",
        "Population in 2025 divided by population in 1960", "WDI SP.POP.TOTL", wfile("SP.POP.TOTL"))
    add("fx_change_1993_1994_pct", int(round((wdi.loc[1994, "xof_per_usd_official_avg"] / wdi.loc[1993, "xof_per_usd_official_avg"] - 1) * 100)),
        "percent", "1993-1994", "Rise in CFA francs needed to buy one US dollar, 1993 to 1994 (annual averages)", "WDI PA.NUS.FCRF", wfile("PA.NUS.FCRF"))
    fx = wdi["xof_per_usd_official_avg"]
    for y in (1993, 1994):
        add(f"xof_per_usd_{y}", round(float(fx.loc[y]), 1), "CFA francs per US$ (annual average)", str(y),
            f"Official exchange rate in {y}", "WDI PA.NUS.FCRF", wfile("PA.NUS.FCRF"))
    gni = wdi["gni_pc_atlas_usd"]
    for y in (1993, 1994, 2000, 2025):
        add(f"gni_pc_atlas_{y}", int(gni.loc[y]), "current US$ (Atlas method)", str(y), f"GNI per person in {y}",
            "WDI NY.GNP.PCAP.CD", wfile("NY.GNP.PCAP.CD"))
    ed = wdi["external_debt_stocks_pct_gni"]
    for y in (1993, 1994, 2005, 2006, 2023, 2024):
        add(f"ext_debt_pct_gni_{y}", round(float(ed.loc[y]), 1), "percent of GNI", str(y),
            f"Total external debt stocks (public and private) in {y}", "WDI DT.DOD.DECT.GN.ZS", wfile("DT.DOD.DECT.GN.ZS"))
    pop = wdi["population"]
    for y in (1960, 2024, 2025):
        add(f"population_{y}", int(pop.loc[y]), "people", str(y), f"Population in {y}", "WDI SP.POP.TOTL", wfile("SP.POP.TOTL"))
    urb = wdi["urban_pop_pct"]
    for y in (1960, 2025):
        add(f"urban_pct_{y}", round(float(urb.loc[y]), 1), "percent of population", str(y), f"Urban share in {y}",
            "WDI SP.URB.TOTL.IN.ZS", wfile("SP.URB.TOTL.IN.ZS"))
    add("surface_area_km2_2024", int(wdi.loc[2024, "surface_area_km2"]), "km2", "2024", "Surface area", "WDI AG.SRF.TOTL.K2", wfile("AG.SRF.TOTL.K2"))
    add("land_area_km2_2024", int(wdi.loc[2024, "land_area_km2"]), "km2", "2024", "Land area", "WDI AG.LND.TOTL.K2", wfile("AG.LND.TOTL.K2"))
    ag = wdi["agriculture_va_pct_gdp"]
    for y in (1960, 2025):
        add(f"agri_va_pct_gdp_{y}", round(float(ag.loc[y]), 1), "percent of GDP", str(y),
            f"Agriculture, forestry and fishing value added in {y}", "WDI NV.AGR.TOTL.ZS", wfile("NV.AGR.TOTL.ZS"))
    n_cgd = int(wdi["central_gov_debt_pct_gdp"].notna().sum())
    add("wdi_central_gov_debt_obs", n_cgd, "observations", "1960-2025",
        "Number of WDI observations of central government debt for Senegal", "WDI GC.DOD.TOTL.GD.ZS", wfile("GC.DOD.TOTL.GD.ZS"))

    # Income classification changes
    prev = None
    for _, r in inc.iterrows():
        if r.income_group_code != prev:
            add(f"income_group_from_{r.wb_fiscal_year}", r.income_group, "World Bank income group", r.wb_fiscal_year,
                f"Income group from {r.wb_fiscal_year} (based on {r.gni_data_year} GNI)", "World Bank OGHIST",
                str((WB / "wb_oghist_income_class.xlsx").relative_to(ROOT)))
            prev = r.income_group_code
    cmeta = json.loads((WDI / "country_SEN.json").read_text())[1][0]
    add("income_group_current_api", cmeta["incomeLevel"]["value"], "World Bank income group", f"as retrieved {RETRIEVED}",
        "Income group in the WDI country metadata", "WDI country API", str((WDI / "country_SEN.json").relative_to(ROOT)))
    add("capital_city_api", cmeta["capitalCity"], "name", f"as retrieved {RETRIEVED}", "Capital city in the WDI country metadata",
        "WDI country API", str((WDI / "country_SEN.json").relative_to(ROOT)))

    # MPO vintages: the same year's debt and deficit as printed in each edition
    for var in ("debt_pct_gdp", "fiscal_balance_pct_gdp"):
        for yr in (2022, 2023, 2024, 2025):
            sub = mpo[(mpo.variable == var) & (mpo.year == yr)]
            for _, r in sub.iterrows():
                add(f"mpo_{r.mpo_edition}_{var}_{yr}", r.value, "percent of GDP", str(yr),
                    f"{var} for {yr} ({r.year_flag}) as printed in {r.mpo_edition_label}", "World Bank MPO table", r.raw_file)
    for yr in (2024, 2025):
        sub = mpo[(mpo.variable == "real_gdp_growth_pct") & (mpo.year == yr) & (mpo.mpo_edition == "2026-04")]
        for _, r in sub.iterrows():
            add(f"mpo_2026-04_growth_{yr}", r.value, "percent", str(yr), f"Real GDP growth {yr} ({r.year_flag}), MPO April 2026",
                "World Bank MPO table", r.raw_file)
    return pd.DataFrame(stats)


def main():
    CLEAN.mkdir(parents=True, exist_ok=True)
    wdi, meta = load_wdi()
    wdi.to_csv(CLEAN / "t16_sen_longrun_wdi.csv")
    inc = load_oghist()
    inc.to_csv(CLEAN / "t16_sen_income_class.csv", index=False)
    mpo, coverage = parse_mpo()
    mpo.to_csv(CLEAN / "t16_sen_mpo_vintages.csv", index=False)
    events = build_events(wdi)
    events.to_csv(CLEAN / "t16_timeline_events.csv", index=False)
    evidence = build_brief_evidence()
    evidence.to_csv(CLEAN / "t16_brief_evidence.csv", index=False)
    print("Brief claims checked:", evidence.claim_id.nunique(), "claims,", len(evidence), "quotes")
    stats = build_stats(wdi, meta, inc, mpo)
    stats.to_csv(CLEAN / "t16_profile_stats.csv", index=False)

    print("WDI last updated:", sorted({m["lastupdated"] for m in meta.values()}))
    print("WDI rows:", len(wdi), "years", wdi.index.min(), "to", wdi.index.max())
    print("Income class rows:", len(inc))
    print("MPO records:", len(mpo))
    for c in coverage:
        print("  MPO", c[0], ":", c[3])
    print("Timeline events checked:", len(events), "(core:", int((events.priority == "core").sum()), ")")
    print("Stats:", len(stats))
    for _, r in stats.iterrows():
        print(f"  {r.stat_id}: {r.value} {r.unit} ({r.period})")


if __name__ == "__main__":
    main()
