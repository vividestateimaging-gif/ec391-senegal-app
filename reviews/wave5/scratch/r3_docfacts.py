"""Document facts (dates and numbers quoted from saved documents): search the raw file text for each one.
Usage: r3_docfacts.py <section>  -> appends to r3_out/results_<section>_docs.csv"""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import Results
from r3_docs import find

S = sys.argv[1]
FACTS = {
    "s1": [
        ("s1-facts-table / s1.md", "Coast 700 km", "data/raw/wto/T1.6/wto_tpr_s119_ch1_senegal_2003.doc", r"700\s*km"),
        ("s1-facts-table / s1.md", "EEZ 180,000 km2", "data/raw/wto/T1.6/wto_tpr_s119_ch1_senegal_2003.doc", r"180[ ,.]?000\s*(km|square)"),
        ("s1-facts-table / s1.md", "Dakar region: nearly a quarter of people on 0.3% of territory", "data/raw/worldbank/T1.6/wb_senegal_country_overview.html", r"0\.3\s*%"),
        ("s1-facts-table note / s1.md", "WB country page population 18,032,473", "data/raw/worldbank/T1.6/wb_senegal_country_overview.html", r"18[ ,.]?032[ ,.]?473"),
        ("s1-facts-table note", "WTO 2017 area 196,712 km2", "data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf", r"196[ ,.]?712"),
        ("s1-facts-table / s1.md / home.md", "Constitution of January 2001", "data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf", r"January\s+2001"),
        ("s1-facts-table / s1.md", "Multi-party democracy since 1976", "data/raw/worldbank/T1.6/wb_cpf_fy20_24.pdf", r"1976"),
        ("s1-facts-table / s1.md / home.md", "655.957 per euro", "data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html", r"655[,.]957"),
        ("s1-facts-table / s1.md / home.md", "Peg since 1 January 1999", "data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html", r"1er\s+janvier\s+1999|janvier\s+1999"),
        ("s1-facts-table / home.md", "WAEMU of 8 countries (BCEAO lists 8 member states)", "data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html", r"Etats membres B[ée]nin Burkina C[ôo]te d'Ivoire Guin[ée]e-Bissau Mali Niger S[ée]n[ée]gal Togo"),
        ("s1-facts-table / s1.md / home.md", "WTO member since 1 January 1995", "data/raw/wto/T1.6/wto_senegal_member_page.htm", r"1\s+January\s+1995"),
        ("s1-facts-table / s1.md", "GATT since 27 September 1963", "data/raw/wto/T1.6/wto_senegal_member_page.htm", r"27\s+September\s+1963"),
        ("s1-timeline-events E02 / s1.md", "First SAL approved 18 Dec 1980", "data/raw/worldbank/T1.6/wb_projects_api_SN.json", r"1980-12-18"),
        ("s1-timeline-events E03 / s1.md", "Devaluation 12 January 1994", "data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html", r"12\s+janvier\s+1994"),
        ("s1-timeline-events E03 / s1.md", "50 to 100 CFA per French franc (1 FCFA = 0,02 FF -> 0,01 FF on 12 Jan 1994)", "data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html", r"12 janvier 1994 1 FCFA = 0,01 FF"),
        ("s1-timeline-events E03 / s1.md", "WAEMU treaty 10 January 1994 (two days before devaluation)", "data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf", r"10 janvier - Signature [àa] Dakar du Trait[ée] instituant l'Union Economique"),
        ("s1-timeline-events E04 / s1.md", "HIPC completion point April 2004", "data/raw/imf/press-releases/pr0478_2004-04-19_senegal-hipc-completion-point.html", r"completion point"),
        ("s1-timeline-events E04", "HIPC decision point June 2000", "data/raw/imf/press-releases/pr0478_2004-04-19_senegal-hipc-completion-point.html", r"June\s+2000"),
        ("s1-timeline-events E10 / s1.md", "PSE aims at upper-middle-income by 2035", "data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf", r"2035"),
        ("s1-timeline-events E10 / s1.md", "About 473 million barrels found in 2014", "data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf", r"473\s+million"),
        ("s1-timeline-events / s1.md / home.md", "First oil 11 June 2024", "data/raw/bceao/T1.6/bceao_bdp_peg_senegal_2024.pdf", r"11\s+juin\s+2024"),
        ("s1-timeline-events / s1.md", "Audit published 12 Feb 2025 (text: 'made public on February [page break] 12, 2025')", "data/raw/worldbank/T1.6/wb_pid_p510613_2025_04.pdf", r"made public on February .{0,160}?12, 2025"),
        ("s1-timeline-events / s1.md", "Audit: end-2023 debt 99.7% of GDP", "data/raw/worldbank/T1.6/wb_pid_p510613_2025_04.pdf", r"99\.7"),
        ("s1-timeline-events / s1.md", "Audit: 2023 deficit 12.3% of GDP", "data/raw/worldbank/T1.6/wb_pid_p510613_2025_04.pdf", r"12\.3"),
        ("s1-timeline-events E12 / home.md", "First GTA well 31 December 2024 (2024 report)", "data/raw/bceao/T1.6/bceao_bdp_peg_senegal_2024.pdf", r"Grand Tortue Ahmeyim \(GTA, 31 d[ée]cembre\)"),
        ("s1-timeline-events E01", "Mali Federation independence 20 June (1960 block)", "data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf", r"20 juin - Ind[ée]pendance de la F[ée]d[ée]ration du Mali"),
        ("s1-timeline-events E01", "Federation breaks up 20 August (1960 block)", "data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf", r"20 ao[uû]t - Eclatement de la F[ée]d[ée]ration du Mali"),
        ("s1-timeline-events E01", "4 April kept as independence day", "data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf", r"S[ée]n[ée]gal choisira le 4 avril comme date d'ind[ée]pendance"),
        ("s1-timeline-events E04 / s1.md", "HIPC 2004 and MDRI 2005", "data/raw/worldbank/T1.6/wb_per_2012_fr.pdf", r"PPTE \(2004\) et IADM \(2005\)"),
    ],
}

R = Results(S + "_docs")
for where, claim, rel, pat in FACTS[S]:
    try:
        ctx = find(rel, pat)
    except Exception as e:
        ctx = None
        claim += f" [read error {e}]"
    R.add(where, claim, "doc fact", (ctx or "")[:220], rel, "match" if ctx else "NOT FOUND", "text search in saved raw file")
R.save()
