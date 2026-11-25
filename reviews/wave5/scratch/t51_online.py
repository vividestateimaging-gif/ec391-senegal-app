"""T5.1 step 6: headline numbers against the original public sites, checked 2026-11-25 with WebFetch (values below are
what the live sources returned that day). Logs one row per check. Read-only on the project."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('online')
D = 'checked live 2026-11-25'
rows = [
    ('home / s1', 'Population 2025 (WDI API, lastupdated 2026-11-11)', '18.9 m (18,931,966)', '18,931,966', 'https://api.worldbank.org/v2/country/SEN/indicator/SP.POP.TOTL', True),
    ('home / s2', 'GDP 2025 current US$ (WDI API)', '37.0 bn', '37,006,536,238', 'https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.MKTP.CD', True),
    ('home / s2', 'GDP per person 2025 US$ / PPP (WDI API)', '1,955 / 5,463', '1,954.7 / 5,463.2', 'https://api.worldbank.org/v2/country/SEN/indicator/NY.GDP.PCAP.CD;NY.GDP.PCAP.PP.CD', True),
    ('home / s3', 'Openness 2025 / 2024 (WDI API)', '71.1 / 68.2', '71.07 / 68.24', 'https://api.worldbank.org/v2/country/SEN/indicator/NE.TRD.GNFS.ZS', True),
    ('home / s2', 'Real GDP growth 2005-2025 compound, SEN / SSF (WDI API annual growth 2006-2025)', '4.4 / 3.5', '4.44 / 3.53', 'https://api.worldbank.org/v2/country/SEN;SSF/indicator/NY.GDP.MKTP.KD.ZG', True),
    ('home / s2', 'Gini 2021 (WDI API)', '36.2', '36.2', 'https://api.worldbank.org/v2/country/SEN/indicator/SI.POV.GINI', True),
    ('home / s6', 'FDI net inflows 2023 / 2024 / 2025 US$ m (WDI API BoP; UNCTAD agrees 2012-2025)', '4,790.0 / 3,318.7 / 36.6', '4,790.0 / 3,318.7 / 36.6', 'https://api.worldbank.org/v2/country/SEN/indicator/BX.KLT.DINV.CD.WD', True),
    ('home / s6', 'UNCTAD WIR 2026 annex table 01 (FDI inflows): live file byte-identical to saved raw (sha256 fcdb7d11...)', 'unchanged', 'identical', 'https://unctad.org/system/files/non-official-document/wir26_tab01.xlsx', True),
    ('home / s9', 'IMF WEO debt 2019 / 2023 / 2024 / 2025', '80 / 120.6 / 136.1 / 127.7', '79.5 / 120.6 / 136.1 / 127.7', 'https://www.imf.org/external/datamapper/api/v1/GGXWDG_NGDP/SEN', True),
    ('s9', 'IMF WEO current account 2023 / 2024 / 2025', '-19.8 / -11.5 / -1.2', '-19.8 / -11.5 / -1.2', 'https://www.imf.org/external/datamapper/api/v1/BCA_NGDPD/SEN', True),
    ('home / s9', 'IMF WEO inflation 2024 / 2025', '0.8 / 1.4', '0.8 / 1.4', 'https://www.imf.org/external/datamapper/api/v1/PCPIPCH/SEN', True),
    ('s9', 'IMF WEO real GDP growth 2024 / 2025', '6.5 / 6.7', '6.5 / 6.7', 'https://www.imf.org/external/datamapper/api/v1/NGDP_RPCH/SEN', True),
    ('home / s7', 'WTO tariff profile Senegal: live PDF byte-identical to saved raw (12.0 / 15.7 / 11.5 / 9.2, 100% bound)', 'unchanged', 'identical (sha256 0a35c066...)', 'https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/SN_e.pdf', True),
    ('home / s2', 'Corruption Perceptions Index 2025 score and rank', '46; 65 of 182', '46; 65th of 182', 'https://www.transparency.org/en/countries/senegal', True),
    ('home / s2', 'WGI 2025 scores VA / PV / GE / RQ / RL / CC (API source 3, lastupdated 2026-09-25)', '60.7 / 62.7 / 57.5 / 51.0 / 55.5 / 51.1', '60.67 / 62.69 / 57.47 / 50.97 / 55.46 / 51.07', 'https://api.worldbank.org/v2/country/SEN/indicator/GOV_WGI_*.SC?source=3', True),
    ('home / s2', 'B-READY 2025 pillars RF / PS / OE and trade topic', '67.4 / 44.0 / 56.7 / 55.3', '67.42 / 44.00 / 56.74 / 55.31', 'https://api.worldbank.org/v2/country/SEN/indicator/IC.BRE.*?source=2', True),
    ('home / s2', 'LPI 2018 score (latest for Senegal)', '2.25', '2.25 (no later year)', 'https://api.worldbank.org/v2/country/SEN/indicator/LP.LPI.OVRL.XQ', True),
    ('home / s1', 'UNDP HDI 2023 / 1990 / rank', '0.530 / 0.377 / 169', '0.530 / 0.377 / 169', 'https://hdr.undp.org/sites/default/files/2025_HDR/HDR25_Composite_indices_complete_time_series.csv', True),
    ('home / s5', 'OECD TiVA 2025: FVA share and forward share 2022', '27.0 / 18.5', '27 / 18.53', 'https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,DSD_TIVA_MAINSH@DF_MAINSH,1.1/', True),
    ('s6 / G1.4', 'BCEAO: is a 2025 Senegal balance of payments report posted? (site says not at 2026-11-07)', 'not posted', 'not posted; latest is 2024, posted 1 Sep 2026', 'https://www.bceao.int/fr/publications/balance-des-paiements', True),
    ('home / s2', 'Poverty $2.15 a day (2017 PPP) 2021, World Bank PIP (the WDI archive file labels the series "$1.90 (2011 PPP)", a stale name)', '9.9', '9.93 (EHCVM 2021)', 'https://api.worldbank.org/pip/v1/pip?country=SEN&year=2021&povline=2.15&ppp_version=2017', True),
    ('home / s2', 'Poverty $3.00 a day (2021 PPP) 2021, World Bank PIP', '17.9', '17.89 (EHCVM 2021)', 'https://api.worldbank.org/pip/v1/pip?country=SEN&year=2021&povline=3.0&ppp_version=2021', True),
]
for where, item, shown, live, url, ok in rows:
    log(where, item, shown, live, url, 'match' if ok else 'mismatch', D, n=max(1, shown.count('/') + 1 if '/' in shown else 1))
print('logged', len(rows))
