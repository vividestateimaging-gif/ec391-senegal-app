"""Build data/clean/s9_case_timeline.csv: dated facts for the case study, each backed by a quote that this script
checks against the saved raw file (IMF country reports and press releases, BCEAO reports, World Bank MPO).

The pattern follows T1.6's timeline events: a fact is written only if its quote is found in the raw file, so no
date or number reaches the site unverified. Raw files are listed in data/MANIFEST.csv. The script also keeps one
manifest row for the clean file current (appended if absent, its row count and notes updated in place, CRLF kept) and
appends the same row to data/manifest/T2.9.csv if absent. For the owner and partner rows, every number and firm name in
the event text must also be in the quote.
Run: .venv/bin/python -I analysis/s9/timeline_facts.py
"""
from __future__ import annotations

import csv
import pathlib
import re
import sys

from pypdf import PdfReader

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common as c  # noqa: E402

OUT = c.CLEAN / "s9_case_timeline.csv"
RETRIEVED = "2026-11-09"   # fixed, so a re-run writes the same manifest row

# (event_id, date, event, value, unit, source_file, pdf_page or "", quote, source_name)
# source_file paths are relative to the project root. pdf_page is the PDF page index (1-based), not the printed page.
FACTS = [
    ("disc_2014", "2014", "Oil found in the SNE field off Dakar, the field now called Sangomar", "", "",
     "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", 5,
     "In 2014, substantial oil discoveries off the coast of Senegal south of Dakar were reported in the SNE field",
     "IMF Country Report 19/28, Selected Issues (Jan 2019)"),
    # The page 5 summary ("gas discoveries in 2016 and 2017 in the waters near the Senegal-Mauritania border") does not
    # name the field. Paragraph 8 on page 8 does, so the event quotes that (T2.10 merge).
    ("disc_2016", "2016", "Gas found in the Grand Tortue Ahmeyim (GTA) field, an area shared with Mauritania", "", "",
     "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", 8,
     "large gas reserves were found in the Greater Tortue deposit, notably in the Grand Tortue/Ahmeyim (GTA) and Terranga "
     "fields in 2016. The GTA area is shared between Senegal and Mauritania",
     "IMF Country Report 19/28, Selected Issues (Jan 2019)"),
    ("disc_size", "2014-2017", "Discoveries of about 1 billion barrels of oil and 40 Tcf of gas, most of the gas shared with Mauritania", "", "",
     "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", 5,
     "about 1 billion barrels of oil and 40 Trillion cubic feet (Tcf) of gas (most of it shared with Mauritania) were discovered",
     "IMF Country Report 19/28, Selected Issues (Jan 2019)"),
    # Owners and partners (F-20261118-4). Table 1 on PDF page 8 lists each block's operator and partners with their shares
    # in January 2019 (source: Senegalese authorities). The quotes are the table rows as pypdf reads them, bullets kept.
    # No approved file gives the shares at first oil, so the page dates these to 2019.
    ("owners_2019_sangomar", "2019-01", "IMF lists Cairn Energy as Sangomar's operator with 40%, next to Woodside (35%), FAR (15%) and Petrosen (10%)", "", "",
     "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", 8,
     "Sangomar Block Cairn Energy PLC (40%) ● Woodside (35%)● FAR (15%)● Petrosen (10%)",
     "IMF Country Report 19/28, Selected Issues (Jan 2019), Table 1"),
    ("owners_2019_gta", "2019-01", "IMF lists Kosmos as operator of the block that holds GTA with 30%, next to BP (60%) and Petrosen (10%)", "", "",
     "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", 8,
     "Saint Louis off-shore profond Block (Greater Tortue deposit) Kosmos (30%) ● BP (60%)● Petrosen (10%)",
     "IMF Country Report 19/28, Selected Issues (Jan 2019), Table 1"),
    # BCEAO calls all three firms "partenaires" (partners) in Box 3. It names no GTA partner on that page.
    ("partners_2024_sangomar", "2024", "BCEAO names Woodside, MODEC and Subsea7 as the partners at Sangomar, with more than 775 billion FCFA of local spending", "775", "billion FCFA",
     "data/raw/bceao/t18_BCEAO_BdP_PEG_Senegal_2024.pdf", 25,
     "A Sangomar, les partenaires Woodside, MODEC et Subsea7 totalisent plus de 775 milliards de francs CFA",
     "BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, Box 3 (printed p.8)"),
    ("imf_2019_start_2022", "2019-01", "IMF expected production to start in 2022", "", "",
     "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", 5,
     "production is expected to start in 2022",
     "IMF Country Report 19/28, Selected Issues (Jan 2019)"),
    # The IMF's 2019 revenue plan (fix round 1, claims-report failed claim 3). Table 3 on PDF page 12 (printed p.11) has
    # the columns "2019 2020 2021 2022 2023 2024-40 (avg)", so its hydrocarbon row reads 0.5% for 2022 and 0.9% for 2023
    # (the first production years the IMF then expected) and 1.6% as the 2024-2040 average, not three production years.
    # Paragraph 35 on PDF page 22 (printed p.21) gives the 25-year average and the 2030 peak. external_fiscal.py parses
    # every figure and year from these quotes, so no revenue figure is typed in any script.
    ("imf_2019_revenue_projection", "2019-01", "IMF Table 3 projected hydrocarbon revenue of 0.5% of GDP in 2022, 0.9% in 2023 and 1.6% a year on average over 2024-2040", "0.5 to 1.6", "percent of GDP",
     "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", 12,
     "of which hydrocarbon - - - 0.5% 0.9% 1.6%",
     "IMF Country Report 19/28, Selected Issues (Jan 2019), Table 3"),
    ("imf_2019_revenue_table_years", "2019-01", "Column years of IMF Table 3 (the fiscal projection): 2019 to 2023 and a 2024-40 average", "", "",
     "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", 12,
     "2019 2020 2021 2022 2023 2024-40 (avg)",
     "IMF Country Report 19/28, Selected Issues (Jan 2019), Table 3"),
    ("imf_2019_revenue_peak_2030", "2019-01", "IMF expected oil and gas revenue of around 3% of GDP at peak production in 2030", "3", "percent of GDP",
     "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", 22,
     "Oil and gas-related revenues will reach around 3 percent of GDP at peak production in 2030 and would average about 1.5 percent of GDP per year over a 25-year period",
     "IMF Country Report 19/28, Selected Issues (Jan 2019), paragraph 35 (printed p.21)"),
    ("imf_2019_revenue_25yr_avg", "2019-01", "IMF expected oil and gas revenue to average about 1.5% of GDP a year over a 25-year period", "1.5", "percent of GDP",
     "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", 22,
     "Oil and gas-related revenues will reach around 3 percent of GDP at peak production in 2030 and would average about 1.5 percent of GDP per year over a 25-year period",
     "IMF Country Report 19/28, Selected Issues (Jan 2019), paragraph 35 (printed p.21)"),
    ("law_2019_local_content", "2019", "Local content law for the hydrocarbon sector (Loi n°2019-04)", "", "",
     "data/raw/bceao/t18_BCEAO_BdP_PEG_Senegal_2024.pdf", 25,
     "Depuis l'adoption de la Loi n°2019-04 sur le contenu local dans le secteur des hydrocarbures",
     "BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, Box 3 (printed p.8)"),
    ("local_spending_864", "2024", "Sangomar and GTA generated about 864 billion FCFA of local spending (BCEAO Box 3)", "864", "billion FCFA",
     "data/raw/bceao/t18_BCEAO_BdP_PEG_Senegal_2024.pdf", 25,
     "les projets Sangomar et GTA ont généré près de 864 milliards de francs CFA",
     "BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, Box 3 (printed p.8)"),
    # Crude destinations by volume (fix round 2, claims-report caveat 5: the page mixed BACI shares by value with BCEAO's
    # China share by volume, and BCEAO's own order puts Italy second). Printed p.13 (PDF page 30), the sentence between
    # Graphique 13 and Graphique 14. The event text names no figure: oil_arrival.py parses the four shares from this quote
    # and checks China's against T1.5's row crude_exports_2024_china_share, so no share is typed anywhere.
    ("crude_2024_volume_shares", "2024", "BCEAO gives the destinations of 2024 crude exports by volume: China first, then Italy, Netherlands and Spain", "", "",
     "data/raw/bceao/t18_BCEAO_BdP_PEG_Senegal_2024.pdf", 30,
     "les exportations de pétrole brut sont majoritairement destinées à la Chine, qui absorbe 65,0% du volume exporté, "
     "suivie de l'Italie (16,2%), des Pays-Bas (9,0%) et de l'Espagne (8,3%)",
     "BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (printed p.13, the text above Graphique 14)"),
    # The 2022 law and its 10% rule (fix round 3, claims-report caveat 3). Both quotes sit in Annex IV, paragraph 1, on PDF
    # page 54 of Country Report 23/250, whose printed page number is 50 (checked again with pypdf and pdfplumber). The
    # BCEAO 2024 report does not mention the funds, so the page credits the 2022 law to the IMF report only.
    ("law_2022_revenue", "2022", "Hydrocarbon revenue law: a fiscal rule excluding resource revenue, a stabilization fund and an intergenerational fund", "", "",
     "data/raw/imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf", 54,
     "In 2022, the law on the management of hydrocarbons created a new fiscal framework",
     "IMF Country Report 23/250 (July 2023), Annex IV (printed p.50)"),
    ("law_2022_ten_percent", "2022", "At least 10% of oil and gas revenue goes to the intergenerational fund each year", "10", "percent of oil and gas revenue",
     "data/raw/imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf", 54,
     "at least 10 percent of oil and gas revenues allocated to the intergenerational fund each year",
     "IMF Country Report 23/250 (July 2023), Annex IV (printed p.50)"),
    ("imf_program_2023", "2023-06-26", "IMF Executive Board approves the EFF/ECF and RSF arrangements", "", "",
     "data/raw/imf/press/pr24226_2024-06-18_2nd-reviews-mission-senegal.html", "",
     "The EFF/ECF and RSF arrangements were approved by the IMF Executive Board on June 26, 2023",
     "IMF Press Release 24/226 (June 2024)"),
    ("audit_2025", "2025-02-12", "Court of Auditors report on 2019-2023 public finances published", "", "",
     "data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html", "",
     "Court of Auditors' report published on February 12, 2025",
     "IMF Press Release 25/282 (Aug 2025)"),
    ("debt_revision_2023", "2025-08", "Central government debt revised from 74.4% to 111.0% of GDP at end-2023", "111.0", "percent of GDP",
     "data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html", "",
     "revise the stock of central government debt from 74.4 percent to 111.0 percent of GDP at end-2023",
     "IMF Press Release 25/282 (Aug 2025)"),
    ("debt_revision_2024", "2025-08", "Revised central government debt reached 118.8% of GDP at end-2024", "118.8", "percent of GDP",
     "data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html", "",
     "At end-2024, the revised debt statistics show central government debt reached 118.8 percent of GDP",
     "IMF Press Release 25/282 (Aug 2025)"),
    ("growth_q1_2025", "2025-Q1", "Growth of 12.1% year on year in Q1 2025 after the start of production at Sangomar and GTA", "12.1", "percent",
     "data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html", "",
     "Overall growth accelerated to 12.1 percent year-on-year in the first quarter of 2025, driven by strong hydrocarbon sector expansion",
     "IMF Press Release 25/282 (Aug 2025)"),
    ("growth_2025_first_full_year", "2025", "The economy grew 6.7% in 2025 as oil production entered its first full year", "6.7", "percent",
     "data/raw/imf/press/pr26282_2026-09-01_sla-ecf-senegal.html", "",
     "grew by 6.7 percent in 2025 as oil production entered its first full year",
     "IMF Press Release 26/282 (Sep 2026)"),
    ("nonoil_q1_2026", "2026-Q1", "Non-hydrocarbon growth rebounded to 4.7% year on year in Q1 2026", "4.7", "percent",
     "data/raw/imf/press/pr26282_2026-09-01_sla-ecf-senegal.html", "",
     "In the first quarter of 2026, non-hydrocarbon GDP growth rebounded to 4.7 percent year-on-year",
     "IMF Press Release 26/282 (Sep 2026)"),
    ("inflation_2025_target", "2025", "Inflation stayed within the target range at 1.4% in 2025", "1.4", "percent",
     "data/raw/imf/press/pr26282_2026-09-01_sla-ecf-senegal.html", "",
     "Inflation remained within the target range at 1.4 percent (2025)",
     "IMF Press Release 26/282 (Sep 2026)"),
    ("peg_1999", "1999-01-01", "CFA franc pegged to the euro at 655.957 FCFA per euro", "655.957", "FCFA per euro",
     "data/raw/bceao/t18_bceao_histoire-du-franc-cfa.html", "",
     "Arrimage du FCFA à l'euro 1er janvier 1999 655,957 FCFA = 1 euro",
     "BCEAO, Histoire du franc CFA (web page)"),
    ("wb_capacity_2026", "2026-04", "World Bank: hydrocarbon production is already at capacity and eases from its 2025 peak", "", "",
     "data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf", 2,
     "as hydrocarbon production, already at capacity, eases from its 2025 peak",
     "World Bank Macro Poverty Outlook, Senegal, April 2026"),
    ("wb_growth_2026", "2026-04", "World Bank forecasts growth of 2.2% in 2026", "2.2", "percent",
     "data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf", 2,
     "Real GDP growth is forecasted to slow to 2.2 percent in 2026",
     "World Bank Macro Poverty Outlook, Senegal, April 2026"),
    # BCEAO's March 2026 monetary policy report on 2025 (Cayden's decision 3, which reverses the Gate 3 deletion): paragraph
    # 112 on PDF page 44 lists the start of LNG shipments from Senegal among the reasons the WAEMU current account improved
    # in 2025. A checker had said the report held no such statement. It does, and this row checks it on every run.
    ("lng_shipments_2025_bceao", "2025", "BCEAO's March 2026 monetary policy report records the start of LNG shipments from Senegal in 2025", "", "",
     "data/raw/bceao/T1.6/bceao_rpm_2026_03.pdf", 44,
     "le démarrage des expéditions de gaz naturel liquéfié au Sénégal",
     "BCEAO, Rapport sur la politique monetaire dans l'UMOA, March 2026, paragraph 112 (PDF page 44)"),
    # Ghana as the Dutch disease comparison (Cayden's decision 6). Ghana's oil start comes from saved World Bank files, never
    # from memory: a project document written in November 2010 expected first oil in late 2010, and the February 2018 Ghana
    # Economic Update calls 2011 the year Ghana started oil production in commercial quantities. ghana.py checks that year
    # against the data (World Bank WDI oil rents and BACI fuel exports both jump in 2011) before using it.
    ("ghana_first_oil_plan_2010", "2010-11", "World Bank project document expected Ghana's Jubilee field to start producing in late 2010", "", "",
     "data/raw/worldbank/docs/WB_PID_Ghana_Gas_Oil_Capacity.pdf", 2,
     "The first phase of development will produce 120,000 barrels per day of oil, starting in late 2010",
     "World Bank, Project Information Document 58200, Ghana Gas and Oil Capacity Building Project (Nov 2010), PDF page 2"),
    ("ghana_oil_start_2011", "2011", "Ghana started oil production in commercial quantities, its first full year of oil (World Bank)", "", "",
     "data/raw/worldbank/docs/WB_Ghana_Economic_Update_3_2018.pdf", 13,
     "in 2011, the same year in which Ghana started oil production in commercial quantities",
     "World Bank, 3rd Ghana Economic Update (Feb 2018), PDF page 13"),
    ("ghana_dutch_disease_wb_2018", "2018-02", "World Bank saw an early sign of Dutch disease in Ghana after 2011, which it could not separate from the fall in public spending on agriculture", "", "",
     "data/raw/worldbank/docs/WB_Ghana_Economic_Update_3_2018.pdf", 18,
     "This could be an early sign of Dutch Disease in the economy. However, this could have also been exacerbated by the sharp decline in public spending on the agriculture sector since 2011",
     "World Bank, 3rd Ghana Economic Update (Feb 2018), PDF page 18"),
    ("ghana_flexible_rate_wb_2018", "2018-02", "World Bank: Ghana has a flexible exchange rate regime, and the cedi fell against the US dollar by 34% in 2014 and 16% in 2015", "", "",
     "data/raw/worldbank/docs/WB_Ghana_Economic_Update_3_2018.pdf", 26,
     "two large depreciations against the U.S. dollar (34 percent in 2014 and 16 percent in 2015). Pressure on Ghana's flexible exchange rate regime has persisted over the years",
     "World Bank, 3rd Ghana Economic Update (Feb 2018), PDF page 26"),
    ("ghana_resource_curse_wb_2024", "2024-06", "World Bank, writing on Senegal days before first oil, cites Ghana's fiscal challenges from premature spending and borrowing based on expected oil revenues", "", "",
     "data/raw/worldbank/T1.6/wb_seu_2024_06.pdf", 21,
     "countries like Ghana have experienced fiscal challenges, including budget mismanagement and increased debt due to premature spending and borrowing based on expected oil revenues",
     "World Bank, Senegal Economic Update (June 2024), PDF page 21"),
    ("cedi_2024_bceao", "2024", "BCEAO: the CFA franc rose 27.9% against the Ghanaian cedi over 2024", "27.9", "percent",
     "data/raw/bceao/t18_BCEAO_BdP_PEG_Senegal_2024.pdf", 20,
     "le FCFA s'est apprécié face au naira nigérian (+140,7 %), au cedi ghanéen (+27,9 %)",
     "BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (PDF page 20)"),
]


# Rows whose event text restates firm names and shares (F-20261118-4). For these, every number and every listed name in
# the event text must also appear in the checked quote, so the text in the table cannot drift from the source.
EVENT_NAMES = {
    "owners_2019_sangomar": ["Cairn Energy", "Woodside", "FAR", "Petrosen"],
    "owners_2019_gta": ["Kosmos", "BP", "Petrosen"],
    "partners_2024_sangomar": ["Woodside", "MODEC", "Subsea7"],
}
EVENT_NUMBER = re.compile(r"(?<![\w.])\d+(?:\.\d+)?")


def check_event_against_quote(eid: str, event: str, quote: str) -> None:
    """For the EVENT_NAMES rows: each number and each listed name in the event text is also in the quote."""
    if eid not in EVENT_NAMES:
        return
    for num in EVENT_NUMBER.findall(event):
        if not re.search(r"(?<![\d.,])" + re.escape(num) + r"(?![\d]|[.,]\d)", quote):
            raise ValueError(f"event {eid!r}: number {num} is not in its quote {quote!r}")
    for name in EVENT_NAMES[eid]:
        if name not in event or name not in quote:
            raise ValueError(f"event {eid!r}: name {name!r} missing from the event text or the quote")


def norm(s: str) -> str:
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace(" ", " ")
    return re.sub(r"\s+", " ", s).strip()


def text_of(path: pathlib.Path, page) -> str:
    if path.suffix.lower() == ".pdf":
        r = PdfReader(str(path))
        if page:
            return r.pages[int(page) - 1].extract_text() or ""
        return "\n".join((p.extract_text() or "") for p in r.pages)
    raw = path.read_text(encoding="utf-8", errors="replace")
    raw = re.sub(r"<script.*?</script>", " ", raw, flags=re.S)
    raw = re.sub(r"<style.*?</style>", " ", raw, flags=re.S)
    return re.sub(r"<[^>]+>", " ", raw)


def manifest_row(path_rel: str) -> dict:
    m = c.manifest()
    hit = m[m["file"] == path_rel]
    if hit.empty:
        raise KeyError(f"{path_rel} is not in data/MANIFEST.csv")
    return hit.iloc[0].to_dict()


def build() -> list[dict]:
    rows = []
    for (eid, date, event, value, unit, src_file, page, quote, src_name) in FACTS:
        path = c.ROOT / src_file
        if not path.exists():
            raise FileNotFoundError(src_file)
        txt = norm(text_of(path, page))
        if norm(quote) not in txt:
            raise ValueError(f"quote for {eid} not found in {src_file} (page {page}): {quote!r}")
        check_event_against_quote(eid, event, quote)
        mrow = manifest_row(src_file)
        rows.append({"event_id": eid, "date": date, "event": event, "value": value, "unit": unit,
                     "source_name": src_name, "source_file": src_file, "pdf_page": page, "quote": quote,
                     "check": "quote present in raw file", "source_url": mrow["url"], "retrieved": mrow["retrieved"]})
    rows.sort(key=lambda r: (r["date"], r["event_id"]))
    return rows


def write_clean(rows: list[dict]) -> None:
    cols = ["event_id", "date", "event", "value", "unit", "source_name", "source_file", "pdf_page", "quote", "check",
            "source_url", "retrieved"]
    with open(OUT, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow(r)


def append_manifest(n_rows: int) -> None:
    """Keep one row for the clean file in data/MANIFEST.csv: append it if absent, or rewrite that one line in place if
    its row count or notes changed (CRLF kept, every other line byte-identical). Append to data/manifest/T2.9.csv only
    if absent (that file is T2.9's own record and is not rewritten here)."""
    rel = "data/clean/s9_case_timeline.csv"
    fields = [rel,
              "derived by analysis/s9/timeline_facts.py from IMF, BCEAO and World Bank raw files already listed in this manifest",
              "(local)", RETRIEVED, str(n_rows),
              "T2.9. Dated facts for the case study timeline (discoveries, owners and partners, laws, IMF program, first oil, audit, "
              "debt revision, crude export destinations by volume, World Bank outlook), each with a quote that the script checks "
              "against the saved raw file before writing. F-20261207-1 added BCEAO's March 2026 statement on the first LNG shipments "
              "(para. 112, PDF p.44) and the Ghana comparison rows (World Bank 2010 project document, 2018 Ghana Economic Update, "
              "June 2024 Senegal update, BCEAO 2024 on the cedi).",
              "T2.9;F-20261207-1"]
    line = ",".join('"' + f.replace('"', '""') + '"' if ("," in f or '"' in f) else f for f in fields)
    mpath = c.ROOT / "data" / "MANIFEST.csv"
    raw = mpath.read_bytes()
    eol = b"\r\n" if b"\r\n" in raw else b"\n"
    text = raw.decode("utf-8")
    lines = text.split(eol.decode("ascii"))
    hits = [i for i, l in enumerate(lines) if l.startswith(rel + ",")]
    if len(hits) > 1:
        raise ValueError(f"data/MANIFEST.csv has {len(hits)} rows for {rel}, expected one")
    if not hits:
        if not raw.endswith(eol):
            raw += eol
        raw += line.encode("utf-8") + eol
        mpath.write_bytes(raw)
    elif lines[hits[0]] != line:
        lines[hits[0]] = line
        mpath.write_bytes(eol.decode("ascii").join(lines).encode("utf-8"))
    tpath = c.ROOT / "data" / "manifest" / "T2.9.csv"
    header = "file,source,url,retrieved,rows,notes,task"
    existing = tpath.read_text(encoding="utf-8") if tpath.exists() else ""
    if not existing.startswith(header):
        existing = header + "\n"
    if not any(l.startswith(rel + ",") for l in existing.splitlines()):
        existing = existing.rstrip("\n") + "\n" + line + "\n"
        tpath.write_text(existing, encoding="utf-8")


if __name__ == "__main__":
    rows = build()
    write_clean(rows)
    append_manifest(len(rows))
    print(f"wrote {OUT.relative_to(c.ROOT)} with {len(rows)} verified facts")
