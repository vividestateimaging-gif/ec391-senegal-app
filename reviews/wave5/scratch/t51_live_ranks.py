"""T5.1 step 6: re-rank Senegal on the LIVE WDI data (API pulled 2026-11-25 into scratch/dl_wdi_live/, WDI updated
2026-11-11, after the project's 2026-11-07 download). Universe: World Bank economies from regions.csv. Read-only.
Run with: .venv/bin/python -I reviews/wave5/scratch/t51_live_ranks.py (the -I flag: input files are downloads)."""
import json, os, sys
sys.path.insert(0, '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch')
from lib import *
start('live_ranks')
DL = os.path.join(SCR, 'dl_wdi_live')


def load(fn):
    d = json.load(open(os.path.join(DL, fn)))
    meta, recs = d[0], d[1]
    df = pd.DataFrame([(r['countryiso3code'], r['value']) for r in recs if r['value'] is not None], columns=['iso3', 'value'])
    return df, meta.get('lastupdated')
for fn, ind, shown, higher, label in [('gdp.json', 'NY.GDP.MKTP.CD', ((109, 200), (14, 46)), True, 'GDP 2024 (1 = largest)'),
                                       ('open.json', 'NE.TRD.GNFS.ZS', ((107, 172), (18, 42)), True, 'Openness 2024 (1 = most open)'),
                                       ('ppppc.json', 'NY.GDP.PCAP.PP.CD', ((160, 195), (20, 46)), True, 'GDP per person PPP 2024 (1 = richest)'),
                                       ('pop.json', 'SP.POP.TOTL', ((68, 217), (22, 48)), True, 'Population 2025 (1 = largest)')]:
    df, lu = load(fn)
    g, r = ranks(df, 'SEN', higher)
    ok = (g, r) == shown
    log('home / s1 / s2 / s3', f'{label}: rank on live WDI ({ind}, lastupdated {lu})', f'{shown[0][0]} of {shown[0][1]} / {shown[1][0]} of {shown[1][1]}', f'{g[0]} of {g[1]} / {r[0]} of {r[1]}', f'https://api.worldbank.org/v2/country/all/indicator/{ind} (pulled 2026-11-25)', 'match' if ok else 'mismatch', 'live check, not the project raw file', n=4)
    print(label, 'shown', shown, 'live', g, r, lu)
