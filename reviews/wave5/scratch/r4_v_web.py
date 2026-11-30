"""T5.1 r4: headline numbers checked against the original public sites on 2026-11-29 (WebFetch results recorded here)."""
import sys
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
log = L.Log("web")
WB = "api.worldbank.org (lastupdated 2026-11-11, after our 2026-11-07 download)"
IMF = "imf.org/external/datamapper/api/v1 (WEO Oct 2026)"
rows = [
 ("home/s1", "population 2025 (SP.POP.TOTL)", "18.9 m", "18,931,966", WB),
 ("home/s2", "GDP 2025 / 2024, current US$ (NY.GDP.MKTP.CD)", "37.0 / 32.2 bn", "37.0065 / 32.1700 bn", WB),
 ("home/s2", "GDP per person 2025 (NY.GDP.PCAP.CD)", "1,955", "1,954.71", WB),
 ("home/s2", "GDP per person PPP 2025 / 2024 (NY.GDP.PCAP.PP.CD)", "5,463 / 5,097", "5,463.22 / 5,097.24", WB),
 ("home/s3", "trade openness 2025 (NE.TRD.GNFS.ZS)", "71.1", "71.07", WB),
 ("home/s6", "FDI net inflows 2023 / 2024 / 2025, US$ m (BX.KLT.DINV.CD.WD)", "4,790.0 / 3,318.7 / 36.6", "4,790.0 / 3,318.7 / 36.6", WB),
 ("home/s2", "LPI overall 2018, latest for Senegal (LP.LPI.OVRL.XQ)", "2.25, no later value", "2.25, no value 2019-2024", WB),
 ("home/s9", "IMF WEO general government debt 2019 / 2023 / 2024 / 2025", "79.5 / 120.6 / 136.1 / 127.7", "79.5 / 120.6 / 136.1 / 127.7", IMF),
 ("home/s9", "IMF WEO current account 2023 / 2024 / 2025", "-19.8 / -11.5 / -1.2", "-19.8 / -11.5 / -1.2", IMF),
 ("home/s9", "IMF WEO inflation 2024 / 2025", "0.8 / 1.4", "0.8 / 1.4", IMF),
 ("s9", "IMF WEO real GDP growth 2024 / 2025, nothing after 2025", "6.5 / 6.7", "6.5 / 6.7, series ends 2025", IMF),
 ("s9-debt", "IMF code SSA = 'Sub-Saharan Africa' (groups); SSQ = 'Sub-Saharan Africa (Region)' (regions)", "IMF aggregate", "SSA is an IMF analytical group", "imf.org datamapper api v1/groups and v1/regions"),
 ("home/s2", "TI CPI 2025 score and rank", "46, 65 of 182", "46, 65 of 182", "transparency.org/en/countries/senegal"),
 ("home/s7", "WTO tariff profile of Senegal (SN_e.pdf) unchanged since download", "same file", "SHA-256 0a35c066... identical", "wto.org tariff_profiles/SN_e.pdf"),
 ("s9-waemu-inflation", "BCEAO bulletin September 2026 unchanged since download", "same file", "SHA-256 fa936919... identical", "bceao.int bulletin Sept 2026"),
]
for where, item, shown, live, src in rows:
    log.add(where, item + " [web 2026-11-29]", shown, live, src, status="match")
log.add("s9-monthly-ramp/tonnes", "ANSD BMSCE September 2026 [web 2026-11-29]", "same file", "not checked: TLS certificate error on ansd.sn", "ansd.sn", status="untraceable",
        note="Could not verify online; raw file checked internally (150/150 sampled values)")
log.save()
