"""r5_cc_sources.py (T6.3-T5.2 claim checker, run 2): open every cited saved source
and print the exact words around each claim to verify. Read-only on data/.
Run from the repo root: .venv/bin/python reviews/wave6/scratch/r5_cc_sources.py
Output: reviews/wave6/scratch/r5_cc_sources.txt
"""
import glob
import hashlib
import html
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
RAW = os.path.join(ROOT, "data", "raw")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "r5_cc_sources.txt")
out_lines = []


def say(s=""):
    out_lines.append(s)


_pdf_cache = {}


def pdf_pages(path):
    """Return list of page texts. Tries pypdf, PyPDF2, pdfminer, fitz."""
    if path in _pdf_cache:
        return _pdf_cache[path]
    pages = None
    errs = []
    try:
        import pypdf  # type: ignore
        r = pypdf.PdfReader(path)
        pages = [(p.extract_text() or "") for p in r.pages]
    except Exception as e:  # noqa: BLE001
        errs.append(f"pypdf: {e!r}")
    if pages is None:
        try:
            import PyPDF2  # type: ignore
            r = PyPDF2.PdfReader(path)
            pages = [(p.extract_text() or "") for p in r.pages]
        except Exception as e:  # noqa: BLE001
            errs.append(f"PyPDF2: {e!r}")
    if pages is None:
        try:
            from pdfminer.high_level import extract_pages  # type: ignore
            from pdfminer.layout import LTTextContainer  # type: ignore
            pages = []
            for layout in extract_pages(path):
                pages.append("".join(el.get_text() for el in layout if isinstance(el, LTTextContainer)))
        except Exception as e:  # noqa: BLE001
            errs.append(f"pdfminer: {e!r}")
    if pages is None:
        try:
            import fitz  # type: ignore
            doc = fitz.open(path)
            pages = [pg.get_text() for pg in doc]
        except Exception as e:  # noqa: BLE001
            errs.append(f"fitz: {e!r}")
    if pages is None:
        say(f"  !! no PDF library could read {os.path.relpath(path, ROOT)}: {errs}")
        pages = []
    _pdf_cache[path] = pages
    return pages


def read_text(path):
    if path.lower().endswith(".pdf"):
        return pdf_pages(path)
    with open(path, "rb") as fh:
        raw = fh.read()
    try:
        txt = raw.decode("utf-8")
    except UnicodeDecodeError:
        txt = raw.decode("latin-1", errors="replace")
    if path.lower().endswith((".html", ".htm")):
        txt = re.sub(r"<script.*?</script>", " ", txt, flags=re.S | re.I)
        txt = re.sub(r"<style.*?</style>", " ", txt, flags=re.S | re.I)
        txt = re.sub(r"<[^>]+>", " ", txt)
        txt = html.unescape(txt)
    txt = re.sub(r"[ \t\r\f\v]+", " ", txt)
    return [txt]


def norm(s):
    return re.sub(r"\s+", " ", s)


def check(label, relpath, terms, width=160, max_hits=2):
    path = os.path.join(ROOT, relpath)
    say("=" * 100)
    say(f"SOURCE: {label}")
    say(f"FILE: {relpath}")
    if not os.path.exists(path):
        say("  !! FILE MISSING")
        return
    pages = read_text(path)
    joined_pages = [norm(p) for p in pages]
    for term in terms:
        pat = re.compile(re.escape(term), re.I) if not isinstance(term, tuple) else re.compile(term[1], re.I)
        tlabel = term if not isinstance(term, tuple) else term[0]
        hits = 0
        for i, p in enumerate(joined_pages):
            for m in pat.finditer(p):
                a = max(0, m.start() - width)
                b = min(len(p), m.end() + width)
                pg = f"p{i+1}" if len(joined_pages) > 1 else ""
                say(f"  [{tlabel}] {pg}: ...{p[a:b]}...")
                hits += 1
                if hits >= max_hits:
                    break
            if hits >= max_hits:
                break
        if hits == 0:
            say(f"  [{tlabel}] NOT FOUND")


def main():
    # ---------------- BCEAO ----------------
    check("BCEAO BoP 2024 Senegal (first oil, GTA, Box 3, crude destinations, cedi, sectors)",
          "data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf",
          ["First Oil", "31 décembre", "Grand Tortue", "Woodside", "775 milliards", "864", "65,0%", "Italie (16,2",
           "27,9%", "Loi n°2019-04", "cedi", "1 694,6", "24,0%", "20,9%", "Hydrocarbures", "graine", "huile brute",
           "Boto", "stratégie numérique", "remboursement", "11 juin"])
    check("BCEAO chronology (exits, customs union, treaty, devaluation, independence)",
          "data/raw/bceao/bceao_chronologie_umoa.txt",
          ["29 janvier 2025", "1er janvier 2000", "10 janvier 1994", "12 janvier 1994", "Fédération du Mali",
           "20 août 1960", "4 avril", "Alliance des Etats du Sahel", "AES", "union douanière", "Mauritanie"])
    check("BCEAO Histoire du franc CFA (euro peg, devaluation)",
          "data/raw/bceao/t18_bceao_histoire-du-franc-cfa.html",
          ["655,957", "1er janvier 1999", "dévalu", "50%", "100 FCFA"])
    check("BCEAO monetary policy report March 2026 (LNG shipments para 112)",
          "data/raw/bceao/T1.6/bceao_rpm_2026_03.pdf",
          ["gaz naturel liquéfié", "démarrage des expéditions", "112."])
    check("BCEAO presentation UMOA (member list)",
          "data/raw/bceao/bceao_presentation_umoa.txt",
          ["huit", "8 ", "Bénin", "Guinée-Bissau", "Togo"])
    check("BCEAO monthly bulletin Sept 2026 (WAEMU inflation table)",
          "data/raw/bceao/BCEAO_Bulletin_mensuel_statistiques_Septembre_2026.pdf",
          ["2.3.2.1", "Sénégal", "UEMOA"], max_hits=1)
    # ---------------- ANSD ----------------
    check("ANSD BMSCE May 2025 (first LNG line)", "data/raw/ansd/bmsce_2025_05.pdf",
          ["GNL", "gaz naturel", "liqu"], max_hits=2)
    check("ANSD BMSCE April 2025 (LNG line before May)", "data/raw/ansd/bmsce_2025_04.pdf",
          ["GNL", "gaz naturel"], max_hits=2)
    # ---------------- IMF ----------------
    check("IMF CR 19/28 Selected Issues (discoveries, 2022 start, owners, revenue plan)",
          "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf",
          ["In 2014, substantial oil discoveries", "Greater Tortue", "shared between Senegal and Mauritania",
           "production is expected to start in 2022", "Cairn Energy", "Kosmos", "3 percent of GDP at peak",
           "1.5 percent of GDP per year", "0.5", "0.9"], max_hits=1)
    check("IMF CR 23/250 Annex IV (2022 hydrocarbon revenue law)",
          "data/raw/imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf",
          ["at least 10 percent of oil and gas revenues", "intergenerational fund", "stabilization fund",
           "In 2022, the law on the management of hydrocarbons"], max_hits=1)
    check("IMF CR 23/435 (production delay)",
          "data/raw/imf/country-reports/CR23-435_2023-12_senegal_first-reviews.pdf",
          ["Oil production is expected to be delayed", "second half of 2024"], max_hits=1)
    check("IMF PR 25/282 (debt revision, Court of Auditors date)",
          "data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html",
          ["74.4", "111.0", "118.8", "February 12, 2025", "audit firm", "Court of Auditors"])
    check("IMF PR 24/226 (Board approval date)", "data/raw/imf/press/pr24226_2024-06-18_2nd-reviews-mission-senegal.html",
          ["June 26, 2023"])
    check("IMF PR 26/282 (SLA, Q1 2026 non-hydrocarbon growth, envelope)",
          "data/raw/imf_country_reports/imf_pr26282_senegal_sla_ecf_2026-09-01.txt",
          ["4.7 percent", "2.2 billion", "36-month", "6.7 percent", "staff-level agreement"])
    check("IMF PR 26/216 (deficit 2024 to 2025)",
          "data/raw/imf_country_reports/imf_pr26216_senegal_staff_visit_2026-06-22.txt",
          ["13.4 percent", "6.4 percent"])
    check("IMF SIP 2025/071 (AfCFTA work in progress, para 15)",
          "data/raw/imf_waemu_afcfta/imf_sip_2025_071_elibrary_fulltext.html",
          ["work in progress", "AfCFTA", "Senegal"], max_hits=2)
    check("IMF PR 04/78 (HIPC completion point)",
          "data/raw/imf/press-releases/pr0478_2004-04-19_senegal-hipc-completion-point.html",
          ["completion point", "June 2000", "decision point"], max_hits=1)
    # ---------------- WTO ----------------
    check("WTO TPR 2017 WAEMU common report (s362-00)",
          "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf",
          ["11 January 1994", "1 January 2015", "ex-factory", "considerably limit", "AGOA", "international peak",
           "1 January 2000", "single currency", "2020", "roadblocks", "checkpoints", "Everything but Arms",
           "31 December 2007", "Mauritania", "30%", "fourth"], max_hits=1)
    check("WTO TPR 2017 Senegal annex (s362-07)",
          "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf",
          ["January 2001", "Prime Minister", "115 tariff lines", "348", "1,478", "import licensing", "onion",
           "potato", "poultry", "scrap", "May 2013", "CFAF 15", "CFAF 40", "free 10%", "monofilament", "observer",
           "APIX", "main tools for promoting exports", "2017-06", "2017-07", "Diass", "100 million", "150 direct",
           "60%", "80%", "December 2016", "122.1", "64.0", "4.8%", "41.0", "bilateral investment", "16 ",
           "473 million", "2035", "196,712", "renegotiat", "milk", "safeguard", "notified", "Mining Code"],
          max_hits=1)
    check("WTO factual presentation WAEMU (older 40% rule)",
          "data/raw/wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf",
          ["40%", "Council of Ministers", "1 January 2000", "ex-factory"], max_hits=1)
    check("WTO member page Senegal", "data/raw/wto_docs/wto_member_information_senegal.html",
          ["1 January 1995", "27 September 1963"])
    check("WTO PTA database, Senegal as beneficiary",
          "data/raw/wto/t17_wto_ptadb_senegal_beneficiary_page_2026-11-07.html",
          ["AGOA", "African Growth", "18", "Everything", "EBA", "2000"], max_hits=2)
    check("WTO LDC page", "data/raw/wto/t17_wto_ldc_members_page_2026-11-07.html", ["Senegal"], max_hits=1)
    # ---------------- exception texts ----------------
    check("AU AfCFTA status list (Senegal ratification)",
          "data/raw/african_union/36437-sl-AGREEMENT_ESTABLISHING_THE_AFRICAN_CONTINENTAL_FREE_TRADE_AREA_1.pdf",
          ["Senegal", "Ghana", "Nigeria"], width=120, max_hits=1)
    check("AfCFTA Secretariat tariff-offer tracker Sept 2026",
          "data/raw/afcfta_secretariat/etat_des_lieux_offres_tarifaires_septembre_2026.txt",
          ["Sénégal", "Senegal", "Ghana", "Nigeria", "commerc", "législation", "droit national"], width=200, max_hits=2)
    check("Public Law 119-103 (AGOA extension)",
          "data/raw/us_public_law_119_103/PLAW-119publ103.pdf",
          ["December 31, 2028", "2028", "September 2, 2026", "Approved", "African Growth and Opportunity"], max_hits=1)
    check("FAOLEX Law 2017-07 (zone tax and approval withdrawal)",
          "data/raw/sez_official/faolex_sen165641.pdf",
          ["3%", "chiffre d'affaires", "retrait", "agrément", "2017-07", "exportation"], max_hits=2)
    # ---------------- DESTA ----------------
    check("DESTA list of treaties (Mauritania withdrawal 367_1)",
          "data/raw/desta/desta_list_of_treaties_02_03.csv",
          ["367_1", "withdrawal Mauritania", "African Continental Free Trade"], width=120, max_hits=2)
    # ---------------- UNCTAD WIR ----------------
    check("UNCTAD WIR 2026 (Senegal mentions, royalties, ISDS, investment protocol, investment code, UK hub)",
          "data/raw/unctad_wir/t17_unctad_wir2026_en.pdf",
          ["Senegal", "phosph", "Strategic Investment", "Socially Responsible", "within five years", "five years of",
           "large market", "investment hub"], max_hits=6)
    check("UNCTAD WIR 2019 (petroleum code, early zones)",
          "data/raw/unctad_wir/t17_unctad_wir2019_en.pdf",
          ["Senegal"], max_hits=8)
    # ---------------- World Bank ----------------
    check("WB CPF FY20-24 (coup, 1976, Wolof, Bamako, France, landlocked, 473 million)",
          "data/raw/worldbank/T1.6/wb_cpf_fy20_24.pdf",
          ["military coup", "1976", "Wolof", "Bamako", "independence from France", "landlocked", "473 million",
           "2035", "Mauritania"], max_hits=1)
    check("WB IEG CAE 2006 (devaluation reasons, independence)",
          "data/raw/worldbank/T1.6/wb_ieg_cae_2006.pdf",
          ["terms of trade", "French franc", "independence from France", "devalu"], max_hits=1)
    check("WB news release 1980 (first SAL)", "data/raw/worldbank/T1.6/wb_sal1_news_release_1980.pdf",
          ["December 18", "first", "West Africa", "structural adjustment"], max_hits=1)
    check("WB OED Senegal 1960-87", "data/raw/worldbank/T1.6/wb_ieg_senegal_1960_87.pdf",
          ["first structural adjustment", "West Africa", "1979", "harvest"], max_hits=1)
    check("WB PID P510613 (Court of Auditors 99.7 and 12.3)", "data/raw/worldbank/T1.6/wb_pid_p510613_2025_04.pdf",
          ["99.7", "12.3", "February 12", "Court of Auditors", "Cour des comptes"], max_hits=1)
    check("WB MPO Senegal April 2026 (at capacity, 2026 growth, CA 2026)",
          "data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf",
          ["already at capacity", "2.2 percent", "6.2", "118.9", "5.5"], max_hits=1)
    check("WB Ghana Economic Update 2018", "data/raw/worldbank/docs/WB_Ghana_Economic_Update_3_2018.pdf",
          ["commercial quantities", "early sign of Dutch", "34 percent in 2014", "flexible exchange rate"], max_hits=1)
    check("WB PID Ghana 2010", "data/raw/worldbank/docs/WB_PID_Ghana_Gas_Oil_Capacity.pdf",
          ["late 2010", "Jubilee"], max_hits=1)
    check("WB Senegal Economic Update June 2024", "data/raw/worldbank/T1.6/wb_seu_2024_06.pdf",
          ["premature spending", "countries like Ghana"], max_hits=1)
    check("WB Senegal country overview (president, population, Dakar region)",
          "data/raw/worldbank/T1.6/wb_senegal_country_overview.html",
          ["Bassirou Diomaye Faye", "18,032,473", "quarter", "0.3", "landlocked", "gateway", "Mauritania"], max_hits=1)
    check("WB Doing Business statement 2021", "data/raw/doing_business/wb_statement_2021-09-16/world-bank-group-to-discontinue-doing-business-report.html",
          ["data irregularities", "June 2020", "September 16, 2021"], max_hits=1)
    check("WB HIPC completion point 2004", "data/raw/worldbank/T1.6/wb_hipc_completion_point_2004.pdf",
          ["June 2000", "completion point", "March 26, 2004"], max_hits=1)
    check("WB MPO April 2024 (COVID growth 1.3)", "data/raw/worldbank/docs/WB_MPO_Senegal_April2024.pdf",
          ["1.3 percent", "2020"], max_hits=1)
    # WTO TPR 2003 chapter I (.doc binary: crude ascii scan)
    p = os.path.join(ROOT, "data/raw/wto/T1.6/wto_tpr_s119_ch1_senegal_2003.doc")
    say("=" * 100)
    say("SOURCE: WTO TPR 2003 chapter I (.doc, crude byte scan)")
    if os.path.exists(p):
        with open(p, "rb") as fh:
            b = fh.read()
        txt = b.decode("latin-1", errors="replace")
        txt16 = b.decode("utf-16-le", errors="replace")
        for t in ["700 km", "180,000", "180 000", "Cape Verde", "Cabo Verde", "enclave", "Gambia"]:
            found = False
            for src in (txt, txt16):
                i = src.find(t)
                if i >= 0:
                    seg = re.sub(r"[^\x20-\x7e\xa0-\xff]", "", src[max(0, i - 120): i + 120])
                    say(f"  [{t}]: ...{seg}...")
                    found = True
                    break
            if not found:
                say(f"  [{t}] NOT FOUND")
    else:
        say("  !! FILE MISSING")

    # ---------------- WTO RTA export (xlsx) ----------------
    say("=" * 100)
    say("SOURCE: WTO RTA export xlsx, rows for AfCFTA, WAEMU, ECOWAS, EPA West Africa")
    try:
        import pandas as pd
        xl = os.path.join(ROOT, "data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx")
        df = pd.read_excel(xl)
        say(f"  columns: {list(df.columns)}")
        name_col = [c for c in df.columns if "name" in str(c).lower()]
        col = name_col[0] if name_col else df.columns[0]
        mask = df[col].astype(str).str.contains("African Continental|WAEMU|West African Economic|ECOWAS|West Africa", case=False, regex=True)
        for _, row in df[mask].iterrows():
            say("  ROW: " + " | ".join(f"{c}={row[c]}" for c in df.columns if str(row[c]) not in ("nan", "NaT")))
    except Exception as e:  # noqa: BLE001
        say(f"  !! could not read xlsx: {e!r}")

    # ---------------- UNCTAD IIA Navigator CSV (counts) ----------------
    say("=" * 100)
    say("SOURCE: UNCTAD IIA Navigator saved tables (BIT counts)")
    try:
        import pandas as pd
        bits = pd.read_csv(os.path.join(ROOT, "data/raw/unctad_iia/senegal_iia_navigator_bits.csv"))
        say(f"  BIT rows: {len(bits)}, columns: {list(bits.columns)}")
        for c in bits.columns:
            if "status" in c.lower():
                say(f"  status counts: {bits[c].value_counts().to_dict()}")
        tips_files = glob.glob(os.path.join(ROOT, "data/raw/unctad_iia/tips/*.csv"))
        for tf in tips_files:
            tips = pd.read_csv(tf)
            say(f"  TIP rows: {len(tips)} in {os.path.basename(tf)}, columns: {list(tips.columns)}")
            for c in tips.columns:
                if "status" in c.lower():
                    say(f"  status counts: {tips[c].value_counts().to_dict()}")
    except Exception as e:  # noqa: BLE001
        say(f"  !! could not read IIA csv: {e!r}")

    # ---------------- site text scans ----------------
    say("=" * 100)
    say("SITE TEXT SCAN: pending wording, em/en dashes, semicolons in content and takeaways")
    files = sorted(glob.glob(os.path.join(ROOT, "content", "*.md"))) + sorted(glob.glob(os.path.join(ROOT, "analysis", "*", "takeaways.md")))
    for f in files:
        with open(f, encoding="utf-8") as fh:
            txt = fh.read()
        rel = os.path.relpath(f, ROOT)
        for pat, lab in [("pending clearance", "PENDING"), ("pending_clearance", "PENDING_FIELD"),
                         ("waiting for the professor", "WAITING"), ("—", "EM DASH"), ("–", "EN DASH")]:
            n = txt.count(pat)
            if n:
                say(f"  {rel}: {lab} x{n}")
        semis = [ln for ln in txt.splitlines() if ";" in ln]
        if semis and rel.startswith("content"):
            say(f"  {rel}: SEMICOLON lines x{len(semis)}: " + " || ".join(s[:100] for s in semis[:3]))
    say("APP SRC SCAN: pending wording and em dashes in app/src text")
    for f in glob.glob(os.path.join(ROOT, "app", "src", "**", "*.ts*"), recursive=True):
        with open(f, encoding="utf-8") as fh:
            txt = fh.read()
        rel = os.path.relpath(f, ROOT)
        for pat, lab in [("pending clearance", "PENDING"), ("waiting for the professor", "WAITING"),
                         ("Pending", "Pending-cap"), ("—", "EM DASH"), ("–", "EN DASH")]:
            n = txt.count(pat)
            if n:
                say(f"  {rel}: {lab} x{n}")
    # dist parity
    say("DIST PARITY: app/dist/data/content and app/dist/data/charts vs content/ and charts/")

    def h(pth):
        with open(pth, "rb") as fh:
            return hashlib.sha1(fh.read()).hexdigest()
    for sub, src in (("content", "content"), ("charts", "charts")):
        dist_dir = os.path.join(ROOT, "app", "dist", "data", sub)
        src_dir = os.path.join(ROOT, src)
        if not os.path.isdir(dist_dir):
            say(f"  !! {dist_dir} missing")
            continue
        diffs = []
        missing = []
        for f in sorted(os.listdir(src_dir)):
            if not f.endswith((".md", ".json")):
                continue
            d = os.path.join(dist_dir, f)
            if not os.path.exists(d):
                missing.append(f)
            elif h(d) != h(os.path.join(src_dir, f)):
                diffs.append(f)
        say(f"  {sub}: {len(diffs)} differ {diffs[:10]}, {len(missing)} missing from dist {missing[:10]}")
    # dist pending wording
    say("DIST SCAN: pending wording in app/dist (html, js, data)")
    for f in glob.glob(os.path.join(ROOT, "app", "dist", "**", "*"), recursive=True):
        if not os.path.isfile(f) or not f.endswith((".html", ".js", ".json", ".md")):
            continue
        with open(f, "rb") as fh:
            raw = fh.read().decode("utf-8", errors="replace")
        for pat in ("pending clearance", "waiting for the professor", "pending_clearance", "Pending clearance"):
            n = raw.count(pat)
            if n:
                say(f"  {os.path.relpath(f, ROOT)}: '{pat}' x{n}")

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out_lines) + "\n")
    print(f"wrote {OUT} ({len(out_lines)} lines)")


if __name__ == "__main__":
    main()
