"""s9-timeline: the dated events of the case study as a table, from data/clean/s9_case_timeline.csv (quotes verified by
timeline_facts.py), data/clean/policy_case_facts.csv (T1.5, quotes verified) and the ANSD first-LNG month (monthly.py).
Run: .venv/bin/python analysis/s9/timeline.py
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as c  # noqa: E402

SCRIPT = "analysis/s9/timeline.py"

# rows taken from the two clean files: (file, id, label override or None)
# The owner and partner rows (F-20261118-4) replace the old claim that no approved source names the firms: IMF Country
# Report 19/28, Table 1 gives the operators, partners and shares in January 2019, and BCEAO's 2024 Box 3 names the
# Sangomar partners.
S9_ROWS = ["peg_1999", "disc_2014", "disc_2016", "imf_2019_start_2022", "owners_2019_sangomar", "owners_2019_gta",
           "law_2019_local_content", "law_2022_revenue", "imf_program_2023", "partners_2024_sangomar", "audit_2025",
           "debt_revision_2023", "wb_capacity_2026"]
T15_ROWS = ["cfa_devaluation_1994", "imf_2023_hydrocarbon_delay", "oil_first_oil_sangomar", "gas_gta_first_well", "imf_ecf_sla"]


def when(date: str) -> str:
    if len(date) == 10:
        return c.date_label(date)
    if len(date) == 7 and date[4] == "-" and date[5:].isdigit():
        return c.month_label(date)
    return date


def main() -> None:
    tl = c.load("s9_case_timeline.csv").set_index("event_id")
    cf = c.case_facts().set_index("fact_id")
    mo = c.read_facts("monthly")
    rows = []
    for eid in S9_ROWS:
        r = tl.loc[eid]
        rows.append((str(r["date"]), when(str(r["date"])), str(r["event"]), str(r["source_name"]), str(r["quote"])))
    for fid in T15_ROWS:
        r = cf.loc[fid]
        src = {"cfa_devaluation_1994": "BCEAO chronology of the BCEAO and WAEMU (Oct 2025 edition)",
               "imf_2023_hydrocarbon_delay": "IMF Country Report 23/435 (Dec 2023)",
               "oil_first_oil_sangomar": "BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (printed p.6 and Box 3)",
               "gas_gta_first_well": "BCEAO, Balance des paiements et position exterieure globale du Senegal 2024 (Box 3)",
               "imf_ecf_sla": "IMF Press Release 26/282 (1 Sep 2026)"}[fid]
        label = {"cfa_devaluation_1994": "CFA franc devalued by 50% against the French franc",
                 "imf_2023_hydrocarbon_delay": "IMF expects oil production to be delayed (to the second half of 2024)",
                 "oil_first_oil_sangomar": "Sangomar first oil",
                 "gas_gta_first_well": "First GTA well opened",
                 "imf_ecf_sla": "IMF staff-level agreement on a new 36-month ECF (about 2.2 billion US dollars), subject to Board approval"}[fid]
        rows.append((str(r["date_or_period"]), when(str(r["date_or_period"])), label, src, str(r["quote"])))
    lng = mo["lng_first_month"]
    rows.append((lng, c.month_label(lng), "First LNG export recorded in ANSD's monthly trade bulletin", "ANSD, BMSCE monthly bulletins (data, not a cargo date)",
                 f"LNG line first positive: {c.fmt(mo['lng_first_value_bn'])} billion FCFA, {c.fmt(mo['lng_first_kt'], 0)} thousand tonnes"))
    rows.sort(key=lambda r: r[0])
    table_rows = [[d, e, s, q] for _, d, e, s, q in rows]
    fo = c.first_oil()
    n = len(table_rows)
    owners_month = when(str(tl.loc["owners_2019_sangomar", "date"]))
    note = (f"{n} dated events. Every row rests on a quote from a saved file of an approved source (IMF country reports and press "
            f"releases, BCEAO reports and web pages, the World Bank's Macro Poverty Outlook, ANSD bulletins), checked by script before it "
            f"was written here. Dates about the oil and gas start-up come from BCEAO's 2024 balance of payments report only. The owners "
            f"and their shares are the IMF's table of {owners_month}, years before first oil, and BCEAO's 2024 report names the Sangomar "
            f"partners. Not stated because no approved source gives them: {c.names_list(c.NOT_STATED)}. The ANSD row is a data "
            f"observation, the month the LNG export line first turns positive.")
    take = (f"Ten years passed between the 2014 discovery and first oil on {c.date_label(fo['date_or_period'])}, and the money arrived "
            f"into a hidden-debt crisis that surfaced in 2025. The policy response to the Dutch disease risk was written before production: "
            f"a local content law in 2019 and a revenue law with a stabilization fund and an intergenerational fund in 2022.")
    c.write_chart({
        "id": "s9-timeline",
        "title": "From discovery to first oil and a debt crisis: the dated events behind the case study",
        "subtitle": "Each event with its approved source and the quote that supports it",
        "type": "table",
        "units": "dates",
        "data": {"columns": ["When", "What happened", "Source", "Quote checked in the source file"], "rows": table_rows},
        "sources": [
            c.src_country_report("CR19-28_2019-01_senegal_selected-issues.pdf", "IMF Country Report 19/28, Selected Issues (Jan 2019): discoveries, the 2019 production plan and Table 1 (owners and shares in 2019)"),
            c.src_country_report("CR23-250_2023-07_senegal_program-request.pdf", "IMF Country Report 23/250 (July 2023), Annex IV: the 2022 hydrocarbon revenue law"),
            c.src_press("pr24226_2024-06-18_2nd-reviews-mission-senegal.html", "IMF Press Release 24/226 (June 2024): program approval date"),
            c.src_press("pr25282_2025-08-26_staff-visit-senegal.html", "IMF Press Release 25/282 (Aug 2025): audit and debt revision"),
            c.src_from_rows(c.case_facts()[c.case_facts()["fact_id"].isin(["oil_first_oil_sangomar", "gas_gta_first_well"])],
                            "BCEAO, Balance des paiements et position exterieure globale du Senegal 2024: first oil and first GTA well, local content law and the Sangomar partners (Box 3)"),
            c.src_from_rows(c.case_facts()[c.case_facts()["fact_id"] == "cfa_devaluation_1994"], "BCEAO, Chronologie des evenements marquants de l'histoire de la BCEAO et de l'UMOA (Oct 2025)"),
            c.source("data/raw/bceao/t18_bceao_histoire-du-franc-cfa.html", "BCEAO, Histoire du franc CFA: the 1999 euro peg at 655.957 FCFA per euro"),
            c.src_from_rows(c.case_facts()[c.case_facts()["fact_id"] == "imf_2023_hydrocarbon_delay"], "IMF Country Report 23/435 (Dec 2023): production delay"),
            c.src_from_rows(c.case_facts()[c.case_facts()["fact_id"] == "imf_ecf_sla"], "IMF Press Release 26/282 (1 Sep 2026): staff-level agreement"),
            c.src_mpo_senegal(), c.src_ansd(),
        ],
        "note": note, "takeaway": take, "rubric_rows": ["9.1"], "script": SCRIPT,
    })
    c.write_facts("timeline", {"n_rows": n, "rows": [list(r) for r in rows]})
    print("s9-timeline written")


if __name__ == "__main__":
    main()
