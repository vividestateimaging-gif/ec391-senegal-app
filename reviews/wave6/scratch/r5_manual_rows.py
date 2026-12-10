"""Hand-checked rows for the T6.3/T5.1 verify report. Run to write r5_manual.json."""
import json
import os

R = []


def add(kind, where, shown, derived, raw, status, note=""):
    R.append({"kind": kind, "where": where, "shown": shown, "derived": derived, "raw": raw, "status": status, "note": note})


# ---------------- citations (r5_citations.py over all 150 charts)
add("rules", "All charts / sources[].url + retrieved vs data/MANIFEST.csv", "664 source entries", "661 match a manifest row on URL and retrieved date exactly, 0 date differences, 0 URLs missing from the manifest",
    "data/MANIFEST.csv", "match", "r5_citations.py, URL compared after removing scheme, www and trailing slash")
add("rules", "s2-gini, s2-poverty-215, s2-poverty-300 / footnote source URL", "https://api.worldbank.org/v2/sources/2/footnote/<ISO3>~SI.POV.DDAY~YR<year>/metadata?format=json (2026-11-07)",
    "template URL with placeholders, matches the manifest row text but is not a working link", "data/MANIFEST.csv", "flag",
    "A reader who clicks it gets an error. Cite the WDI footnote API root or one real example URL.")

# ---------------- s1 quoted facts, found in the saved raw source with r5_quote.py (text search, not a computation)
Q = "quote found in saved source"
add("s1", "s1-facts-table, s1.md, home / nearly a quarter in Dakar region, 0.3% of territory; WB page 18,032,473 people; president Faye", "as shown",
    "'population of 18,032,473 people, nearly a quarter of whom live in the Dakar region (which accounts for only 0.3% of the country's territory)'; 'President Bassirou Diomaye Diakhar Faye'",
    "data/raw/worldbank/T1.6/wb_senegal_country_overview.html", "match", Q)
add("s1", "s1-facts-table, s1.md / 700 km coastline, EEZ 180,000 km2", "700 km, 180,000 km2", "'Senegal has 700 kilometres of coastline and its exclusive economic zone (EEZ) covers 180,000 km2'",
    "data/raw/wto/T1.6/wto_tpr_s119_ch1_senegal_2003.doc", "match", Q)
add("s1", "s1-facts-table, s1.md, home / 655.957 francs per euro since 1 January 1999", "655.957, 1 Jan 1999", "'Arrimage du FCFA a l'euro 1er janvier 1999 655,957 FCFA = 1 euro'",
    "data/raw/bceao/T1.6/bceao_histoire_du_franc_cfa.html", "match", Q)
add("s1", "s1-facts-table, s1.md, home / WTO member since 1 Jan 1995, GATT since 27 Sep 1963", "1 Jan 1995, 27 Sep 1963", "'WTO member since 1 January 1995 and a member of GATT since 27 September 1963'",
    "data/raw/wto/T1.6/wto_senegal_member_page.htm", "match", Q)
add("s1", "s1-facts-table, s1.md, home / constitution of January 2001, PM-led government; WTO area 196,712 km2", "Jan 2001, 196,712", "'Constitution ... adopted in January 2001' (p.12); 'area of 196,712 km 2' (p.5)",
    "data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf", "match", Q)
add("s1", "s1-facts-table, s1.md / never a military coup, multi-party democracy since 1976", "1976", "'never experienced a military coup ... multi-party democracy in 1 976' (p.9, PDF spacing)",
    "data/raw/worldbank/T1.6/wb_cpf_fy20_24.pdf", "match", Q)
add("s1", "s1-timeline-events, s1.md / 2014 oil find about 473 million barrels", "473 million barrels", "'In 2014, prospecting work revealed exploitable deposits with reserves estimated at 473 million barrels' (p.42)",
    "data/raw/wto/T1.6/wto_tpr_s362_annex7_senegal_2017.pdf", "match", Q)
add("s1", "s1-timeline-events, s1.md / audit: end-2023 debt 99.7% of GDP, 2023 deficit 12.3% of GDP", "99.7, 12.3", "'end-2023 fiscal deficit at 12.3 percent and debt to GDP at 99.7 percent' (p.4)",
    "data/raw/worldbank/T1.6/wb_pid_p510613_2025_04.pdf", "match", Q)
add("s1", "s1-timeline-events, s1.md / WAEMU treaty 10 Jan 1994 in Dakar, CFA devalued 50% on 12 Jan 1994", "10 and 12 Jan 1994, 50%", "'10 janvier - Signature a Dakar du Traite instituant l'UEMOA. 12 janvier - ... Le franc CFA est devalue de 50%' (p.77)",
    "data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf", "match", Q)

add("s3_text", "s3.md L67 / Senegal's own 2024 import report also puts China first, orders the next differently", "China first",
    "Comtrade 2024 M: China 11.81, France 9.89, Russia 8.36, UAE 5.67, Belgium 5.59, India 4.58 (BACI: China, France, Russia, India, Belgium, UAE)",
    "data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_M.json", "match")
add("s3_text", "s3.md L23, L97 / no surplus year since 2003 in goods or services; goods deficit widest of the four; manufactures share fell for all four", "as stated",
    "goods 21/21 deficits, services 0 surplus years; SEN -17.3 vs CIV +6.3, GHA +12.1, MLI 0.0; SEN 40.6->20.4, CIV 26.1->18.7, GHA 14.9->6.1, MLI 95.3->19.3",
    "wdi BoP + BACI clean (see s3 blocks)", "match")

add("s4_text", "s4.md L7, L11, L13, L21, L37, L39, L41, L45, L61, L89 / page sentences restating s4 chart values (largest top-5 chapter by value = HS 28 at 6.7%; HS 16 in 2023 top five; gold 57.0% of Ghana, 86.9% of Mali; 2013->2023 group RCAs; rising and falling chapter lists; 2023->2024 moves of the top five; peer labour ratios)",
    "as stated", "each equal to the re-derived chart values in blocks s4 and s4_hs4", "BACI clean + pwt (see s4 blocks)", "match")

add("gravity_text", "gravity-coefficients, gravity-distance-elasticity-by-year, gravity-peer-distance-elasticity, gravity.md, home / class benchmarks: slide 8 distance -1.12 (2000), -1.46 (2024), importer GDP 0.98, 1.00, R2 0.77, 0.63; slide 27 Feyrer -0.46",
    "as stated", "slide 8: 'year 2000: R2 = 0.77 ... -1.12 log dist ... 0.98 log GDPi'; 'year 2024: R2 = 0.63 ... -1.46 log dist ... 1.00 log GDPi'; slide 27: 'alpha = -0.46**'",
    "class deck 51 CAS_EC_391_gravity.pdf (EC391 materials, read-only; not a data file, so not in MANIFEST)", "match", "class material, quoted for comparison only")

add("s7_text", "s7.md L59 / In 2024, 25.9% of Senegal's goods exports went to the other WAEMU members and 33.3% to ECOWAS as a whole (s3-export-destinations-blocs)", "25.9, 33.3",
    "chart 2024: WAEMU 25.93; WAEMU + other ECOWAS 25.93 + 7.40 = 33.33 (chart series re-derived from BACI in block s3)", "BACI clean (s3 block)", "match")
add("s7_text", "s7 page and takeaways / sentences restating s7 chart values (tariff ranks and medians, bound shares, CET bands, market access, NTM counts and ratios, BIT and TIP counts, DESTA depth, s6 sector shares 41.6/37.8/24.0/58.4/13.1)",
    "as stated", "each equal to the re-derived values in blocks s7, s7_text and s6_imf (58.4 = (406.3+298.1+159.5+125.7)/1694.6)", "WTO tariff profiles, WITS, UNCTAD IIA, DESTA, BCEAO", "match")
add("s7", "s7-agreements / AfCFTA depth 5 (derived, not an official DESTA value)", "5",
    "r5_s7_desta.py: DESTA's flag rule calibrated on the 692 treaties DESTA coded (full_fta from mar_typedepth 2/3, standards from sps/tbt, investments, services, competition, iprs: 692/692 agreement; procurement needs proc_prov=2) applied to AfCFTA row 988: full FTA, standards, investment, services, IPR = 5",
    "desta/desta_version_02_03.csv + desta_indices_version_02_03.csv", "match")

# ---------------- headline numbers vs the original public sites (checked 2026-12-10; raw files retrieved 2026-11-07)
H = "checked live 2026-12-10"
add("headline", "home, s1-facts-table / population 18.9 million (2025)", "18.9m", "World Bank API SP.POP.TOTL SEN 2025 = 18,931,966 (lastupdated 2026-11-11); raw file identical", "https://api.worldbank.org/v2/country/SEN/indicator/SP.POP.TOTL", "match", H + "; no revision since retrieval")
add("headline", "home, s2-gdp-levels / GDP 37.0 billion US$ (2025)", "37.0bn", "World Bank API NY.GDP.MKTP.CD SEN 2025 = 37,006,536,238 (lastupdated 2026-11-11); raw file identical", "https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.MKTP.CD", "match", H)
add("headline", "home, s2-gdp-per-capita-ppp / 5,463 international $ (2025)", "5,463", "World Bank API NY.GDP.PCAP.PP.CD SEN 2025 = 5,463.2; raw file identical", "https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.PCAP.PP.CD", "match", H)
add("headline", "home, s3-openness / trade 71.1% of GDP (2025), 68.2% (2024)", "71.1, 68.2", "World Bank API NE.TRD.GNFS.ZS SEN 2025 = 71.07, 2024 = 68.24; raw file identical", "https://api.worldbank.org/v2/country/SEN/indicator/NE.TRD.GNFS.ZS", "match", H)
add("headline", "home, s2-poverty-300 / 17.9% at $3.00 (2021)", "17.9", "World Bank API SI.POV.DDAY SEN 2021 = 17.9 (2018 = 19.1)", "https://api.worldbank.org/v2/country/SEN/indicator/SI.POV.DDAY", "match", H)
add("headline", "home, s6-inflows-usd / FDI inflows 4,790.0m (2023), 3,318.7m (2024), 36.6m (2025, preliminary)", "4790.0, 3318.7, 36.6",
    "World Bank API BX.KLT.DINV.CD.WD SEN: 4,789,996,739 / 3,318,671,430 / 36,576,601 (lastupdated 2026-11-11), equal to UNCTAD's (block s6: agree within 0.1% from 2012)", "https://api.worldbank.org/v2/country/SEN/indicator/BX.KLT.DINV.CD.WD", "match", H + "; the 2025 value is still 36.6m, so the 'unexplained' label still stands")
add("headline", "home, s9-debt / IMF general government debt 79.5 (2019), 120.6 (2023), 136.1 (2024), 127.7 (2025)", "as stated", "IMF DataMapper GGXWDG_NGDP SEN: 79.5, 120.6, 136.1, 127.7", "https://www.imf.org/external/datamapper/api/v1/GGXWDG_NGDP/SEN", "match", H)
add("headline", "home, s9-current-account / IMF current account -19.8 (2023), -11.5 (2024), -1.2 (2025)", "as stated", "IMF DataMapper BCA_NGDPD SEN: -19.8, -11.5, -1.2", "https://www.imf.org/external/datamapper/api/v1/BCA_NGDPD/SEN", "match", H)
add("headline", "home, s2-cpi-ranks / CPI 46 out of 100, 65 of 182 (2025)", "46, 65/182", "Transparency International country page: 46/100, rank 65/182", "https://www.transparency.org/en/countries/senegal", "match", H)
add("headline", "home, s2-wgi-ranks / WGI Voice and Accountability 60.7, Government Effectiveness 57.5 (2025)", "60.7, 57.5", "World Bank API (source 3) GOV_WGI_VA.SC 2025 = 60.67, GOV_WGI_GE.SC 2025 = 57.47 (lastupdated 2026-09-25)", "https://api.worldbank.org/v2/country/SEN/indicator/GOV_WGI_VA.SC?source=3", "match", H)
add("headline", "home, s1-hdi-trend / HDI 0.530 (2023)", "0.530", "UNDP data center page renders by script, so not readable by the checker; matched against the saved UNDP file in block s1", "https://hdr.undp.org/data-center/specific-country-data#/countries/SEN", "not re-derived",
    "web cross-check not possible from this session; Cayden can open the link")
add("app", "app/src / hard-coded numbers in page code", "comments and method text", "numbers in app/src are code comments or examples (rank.ts, figure.ts, tableColumns.ts, Chart.tsx, noteLead.ts, PageParts.tsx) or method statements equal to checked values (24 named centres, 1 million people, 8 TiVA Sub-Saharan economies, LPI 2018, $3.00 and $2.15 lines, Public Law 119-103, Law 2017-07, BACI from 2003)",
    "app/src (r5_app_nums.py)", "match")

# ---------------- year, window or unit not stated where the number appears (r5_unitscan.py, read by eye)
add("rules", "analysis/s4/takeaways.md L16 (4.3 supporting numbers) / 'World rents 3.1%, Sub-Saharan Africa 10.0%, Ghana 13.3%, Mali 18.4%' and 'human capital (PWT hc 1.72) ranks 134 of 144'",
    "no year, no 'of GDP'", "values equal to s4-resource-rents (2021, % of GDP) and s4-endowments-table (hc 2023), both re-derived in block s4", "WDI NY.GDP.TOTL.RT.ZS, PWT 11.0", "flag",
    "year (2021, 2023) and unit (% of GDP) missing in that line; the charts state them")
add("rules", "analysis/s4/takeaways.md L17 (4.4) / 'apparel and footwear are 0.3% of Senegal's exports, with chapter RCAs of 0.06, 0.06 and 0.19 ... manufacturing as a whole at 0.23'; 'Peers' manufacturing RCA: Côte d'Ivoire 0.33, Ghana 0.10, Mali 0.12'",
    "no year in those sentences", "2023 values (s4-rca-broad-groups, re-derived in block s4); the next sentence says '2023 RCA'", "BACI clean", "flag", "minor: add 'in 2023'")
add("rules", "analysis/s7/takeaways.md L28 / 'Cabo Verde is the only West African profile off the common tariff (11.9%)'", "no year", "11.9% is Cabo Verde's 2024 tariff year (s7-bloc-members shows '11.9 (2024)')", "WTO tariff profiles", "flag", "minor: add '(2024)'")
add("rules", "analysis/s9/takeaways.md L51 + s9-what-to-watch takeaway / 'debt near 128% of GDP'", "no year", "IMF WEO 2025 value 127.7 (block s9)", "IMF DataMapper GGXWDG_NGDP", "flag", "minor: the year (2025) and source (IMF) are in the table row, not the sentence")

if __name__ == "__main__":
    json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "r5_manual.json"), "w"), indent=1, ensure_ascii=False)
    print(len(R), "manual rows")
