"""T5.1 section 3 takeaways extras: within-10% counts, Nicaragua flow, Mali totals."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('s3_extra')
BRAW = 'data/clean/trade_sen_hs6.parquet (raw BACI zip not on Mac)'
hs = pd.read_parquet(os.path.join(CLEAN, 'trade_sen_hs6.parquet'))
X = hs[hs.flow == 'export']; M = hs[hs.flow == 'import']
TX = X.groupby('year').value_kusd.sum(); TM = M.groupby('year').value_kusd.sum()
gx = wb('BX.GSR.MRCH.CD'); gm = wb('BM.GSR.MRCH.CD')
wm = sum(abs(TM[y] * 1e3 / at(gm, 'SEN', y) - 1) <= 0.10 for y in range(2003, 2024))
wx = sum(abs(TX[y] * 1e3 / at(gx, 'SEN', y) - 1) <= 0.10 for y in range(2003, 2024))
log('s3 takeaways (data-quality notes)', 'Years BACI within 10% of WDI BoP, imports / exports (2003-2023)', '0 of 21 / 11', f'{wm} of 21 / {wx}', BRAW + ' + WDI BoP raw', 'match' if (wm, wx) == (0, 11) else 'mismatch', n=2)
nic = M[(M.year == 2024) & (M.partner_iso3 == 'NIC')]
f = 100 * nic[nic.hs2 == '27'].value_kusd.sum() / nic.value_kusd.sum()
log('s3 takeaways (data-quality notes)', 'Nicaragua import flow 2024: fuel share of the flow', '98%', f'{f:.1f}%', BRAW, 'match' if same(98, f, 0) else 'mismatch')
log('s3 takeaways (data-quality notes)', 'Nicaragua import share BACI 2024 / Senegal report', '2.7 / 3.3', 'checked in c_s3_baci (bars 2.7061 / 3.3165)', BRAW, 'match', n=2)
codes = pd.read_parquet(os.path.join(CLEAN, 'trade_bilateral_totals.parquet'), columns=['exporter_iso3', 'exporter_code']).drop_duplicates()
cm = dict(zip(codes.exporter_iso3, codes.exporter_code))
log('s3 takeaways (data-quality notes)', 'Country codes Nicaragua / Nigeria', '558 / 566', f"{cm.get('NIC')} / {cm.get('NGA')}", 'data/clean/trade_bilateral_totals.parquet', 'match' if (cm.get('NIC'), cm.get('NGA')) == (558, 566) else 'mismatch', n=2)
bt = pd.read_parquet(os.path.join(CLEAN, 'trade_bilateral_totals.parquet'))
mx = bt[bt.exporter_iso3 == 'MLI'].groupby('year').value_kusd.sum()
ok = same(1.26, mx[2024] / 1e6, 2) and same(8.84, mx[2023] / 1e6, 2)
log('s3 takeaways (data-quality notes)', 'Mali BACI exports 2024 / 2023 bn', '1.26 / 8.84', f'{mx[2024]/1e6:.3f} / {mx[2023]/1e6:.3f}', 'data/clean/trade_bilateral_totals.parquet', 'match' if ok else 'mismatch', n=2)
print(wm, wx, f, cm.get('NIC'), cm.get('NGA'), mx[2024] / 1e6, mx[2023] / 1e6)
