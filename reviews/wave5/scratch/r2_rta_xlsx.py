"""r2: print the WTO RTA export rows for the West African agreements, and look for the 1980 SAL approval date
in the saved World Bank files. Run: .venv/bin/python -I reviews/wave5/scratch/r2_rta_xlsx.py"""
import re, os
import pandas as pd
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
OUT = open(f'{ROOT}/reviews/wave5/scratch/r2_rta_xlsx_out.txt', 'w', encoding='utf-8')
pd.set_option('display.width', 250)
x = pd.read_excel(f'{ROOT}/data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx', sheet_name=None)
pat = re.compile(r'ECOWAS|WAEMU|UEMOA|African Continental|West Africa|Lom|Yaound|Cotonou|Economic Partnership|Senegal', re.I)
for name, df in x.items():
    OUT.write(f'SHEET {name} shape {df.shape}\ncolumns: {list(df.columns)}\n')
    for _, r in df.iterrows():
        row = ' | '.join(f'{k}={v}' for k, v in r.items() if str(v) != 'nan')
        if pat.search(row):
            OUT.write('----\n' + row + '\n')
OUT.write('\n=== search for 1980-12-18 / Dec 1980 approval in data/raw/worldbank and data/clean ===\n')
for base in (f'{ROOT}/data/raw/worldbank', f'{ROOT}/data/clean'):
    for dp, dn, fn in os.walk(base):
        for f in fn:
            p = os.path.join(dp, f)
            if os.path.getsize(p) > 50_000_000 or f.lower().endswith(('.pdf', '.xlsx', '.zip')):
                continue
            try:
                t = open(p, 'rb').read().decode('utf-8', errors='ignore')
            except Exception:
                continue
            for m in re.finditer(r'1980-12-1\d[^\n]{0,160}|18 Dec(ember)? 1980[^\n]{0,160}', t):
                OUT.write(f'{os.path.relpath(p, ROOT)}: {m.group(0)[:220]}\n')
OUT.close()
print('ok')
