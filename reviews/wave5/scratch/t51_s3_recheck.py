"""T5.1: recheck the two open s3_wdi flags (SSF openness start year; widest goods deficit). Read-only. Re-logs both
rows under tag s3_wdi_recheck, and drops the two original rows from the s3_wdi tag so they are not double-counted."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
op = wb('NE.TRD.GNFS.ZS')
ssf = op[op.iso3 == 'SSF'].sort_values('year')
yrs = list(ssf.year)
print('SSF openness years with data:', yrs[:5], '...', yrs[-5:], 'n', len(yrs))
missing = [y for y in range(1960, 2026) if y not in yrs]
print('SSF openness missing years:', missing)
in_window = [y for y in yrs if 2003 <= y <= 2025]
gx = wb('BX.GSR.MRCH.CD'); gm = wb('BM.GSR.MRCH.CD'); gdp = wb('NY.GDP.MKTP.CD')
rows = []
for y in range(2003, 2024):
    a, b, g = at(gx, 'SEN', y), at(gm, 'SEN', y), at(gdp, 'SEN', y)
    rows.append((y, (a - b) / 1e9, 100 * (a - b) / g))
df = pd.DataFrame(rows, columns=['year', 'bn', 'pct'])
print(df.round(2).to_string())
w_usd = int(df.loc[df.bn.idxmin(), 'year']); w_pct = int(df.loc[df.pct.idxmin(), 'year'])
print('widest in USD:', w_usd, 'widest in % GDP:', w_pct)
# rewrite results: drop the two s3_wdi rows and log under a recheck tag
res = pd.read_csv(RESULTS, dtype=str, keep_default_na=False)
drop = (res.tag == 's3_wdi') & res.item.isin(['SSF openness series start year', 'Goods deficit 2023 widest of period (% GDP)'])
print('dropping', int(drop.sum()), 'rows')
res[~drop].to_csv(RESULTS, index=False)
start('s3_wdi_recheck')
log('s3-openness note', 'SSF aggregate series starts in 2011 (within the chart window 2003-2025)', '2011', f'first year in 2003-2025: {min(in_window)}; raw series also has {yrs[0]}-{max(y for y in yrs if y < 2003)} with no values {min(missing)}-{max(m for m in missing if m < 2011)}' if missing else f'{yrs[0]}', op.attrs['file'],
    'match' if min(in_window) == 2011 else 'mismatch', 'OBS wording: the raw SSF series exists before 2003 but is empty 2003-2010, so within the chart window it starts in 2011')
log('s3 page', "Goods gap 2023 '5.3 billion or 17.3% of GDP, the widest of the period'", '2023 widest', f'widest in US$: {w_usd} ({df.bn.min():.2f} bn); widest in % of GDP: {w_pct} ({df.pct.min():.2f}%); 2023: {df.set_index("year").loc[2023, "pct"]:.2f}%', gx.attrs['file'] + ' / ' + gdp.attrs['file'],
    'match' if w_usd == 2023 else 'mismatch', 'OBS wording: 2023 is the widest in dollars; as a share of GDP the widest year is ' + str(w_pct) + '. The sentence puts both measures before "the widest of the period", so it can be read as a GDP claim.')
