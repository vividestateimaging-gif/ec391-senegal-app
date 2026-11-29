"""Add the headline checks done with the WebFetch tool on 2026-11-29 (IMF DataMapper blocks scripted requests;
WB Gini request timed out in the script). Values transcribed from the live responses."""
import os
import pandas as pd
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
p = os.path.join(ROOT, "reviews/wave5/scratch/r3_out/results_headline.csv")
d = pd.read_csv(p, dtype=str, keep_default_na=False)
d = d[d.status != "UNTRACEABLE"]
add = [
    ("Gini 2021 (and 2018)", "36.2 (38.3)", "36.2 (38.3)", "World Bank API v2 SI.POV.GINI (live via WebFetch, lastupdated 2026-11-11)", "match", "checked 2026-11-29; WDI updated 2026-11-11 after our 2026-11-07 download, values unchanged"),
    ("Government debt 2025, % of GDP (IMF WEO); also 2019, 2023, 2024", "127.7; 80 (2019); 120.6; 136.1", "127.7; 79.5; 120.6; 136.1", "IMF DataMapper API GGXWDG_NGDP/SEN (live via WebFetch)", "match", "checked 2026-11-29; equal to the saved raw file"),
    ("Inflation 2024 and 2025 (IMF WEO), %", "0.8; 1.4", "0.8; 1.4", "IMF DataMapper API PCPIPCH/SEN (live via WebFetch)", "match", "checked 2026-11-29; equal to the saved raw file"),
    ("Current account 2023, 2024, 2025 (IMF WEO), % of GDP", "-19.8; -11.5; -1.2", "-19.8; -11.5; -1.2", "IMF DataMapper API BCA_NGDPD/SEN (live via WebFetch)", "match", "checked 2026-11-29"),
    ("Non-oil growth 2024, 2025 and 2015-2019 average (IMF Africa REO), %", "3.0; 2.2; 6.2", "3.01; 2.23; 6.19", "IMF DataMapper API NGDPXO_RPCH/SEN (live via WebFetch)", "match", "checked 2026-11-29"),
    ("Net FDI 2023 and 2025 (IMF Africa REO), % of GDP", "15.4; 3.3", "15.37; 3.31", "IMF DataMapper API BFD_GDP/SEN (live via WebFetch)", "match", "checked 2026-11-29"),
    ("REER 2025 and change 2022-2025 (IMF Africa REO)", "101.1; +8.2%", "101.09; +8.22%", "IMF DataMapper API EREER/SEN (live via WebFetch)", "match", "checked 2026-11-29"),
    ("CPI 2025 score and global rank (Transparency International)", "46; 65 of 182", "46; 65 of 182", "transparency.org/en/countries/senegal (live via WebFetch)", "match", "checked 2026-11-29"),
    ("HDI 2023 value and rank (UNDP)", "0.530; 169 of 193", "", "hdr.undp.org data center (JavaScript page, no values returned)", "not re-derived", "live page not readable by the tool; the site's values equal UNDP's own published CSV saved in data/raw/undp_hdr (see s1 results). Cayden can confirm on hdr.undp.org"),
]
rows = [{"section": "headline", "where": "headline (home page)", "item": a, "shown": b, "derived": c, "raw_file": s, "status": st, "note": n, "points": 1} for a, b, c, s, st, n in add]
d = pd.concat([d, pd.DataFrame(rows)], ignore_index=True)
d.to_csv(p, index=False)
print(d.status.value_counts().to_dict())
print(d[["item", "shown", "derived", "status", "note"]].to_string())
