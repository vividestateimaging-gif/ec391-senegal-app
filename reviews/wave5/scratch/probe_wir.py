"""Probe WIR 2026 annex tables used for greenfield and M&A. Read-only."""
import os
import pandas as pd
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
for t in ['05', '06', '07', '08', '13', '14', '16', '17']:
    p = os.path.join(ROOT, f'data/raw/unctad_wir/wir26_tab{t}.xlsx')
    x = pd.read_excel(p, sheet_name=None, header=None)
    for k, d in x.items():
        title = ' | '.join(str(v) for v in d.iloc[:4, 0].tolist())
        sen = d[d.apply(lambda r: r.astype(str).str.contains('Senegal').any(), axis=1)]
        hdr = d.iloc[4:8].astype(str).agg(' ; '.join, axis=1).tolist()
        print('TAB', t, k, d.shape, '::', title[:160])
        print('   hdr', [h[:200] for h in hdr])
        print('   SEN', sen.astype(str).values.tolist()[:1][0][:30] if len(sen) else None)
