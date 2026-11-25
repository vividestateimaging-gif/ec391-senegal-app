"""Probe TiVA and Eora raw CSV layouts. Read-only."""
import os
import pandas as pd
ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
for f in ['data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv', 'data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv',
          'data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv', 'data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv',
          'data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv', 'data/clean/gvc_wb_country_year.csv', 'data/clean/gvc_wb_sector.csv',
          'data/clean/gvc_tiva_forward_by_foreign_industry.csv', 'data/clean/gvc_export_crosscheck.csv']:
    d = pd.read_csv(os.path.join(ROOT, f), low_memory=False, encoding_errors='replace')
    print('=' * 70); print(f, d.shape); print(list(d.columns)[:40])
    print(d.head(2).to_string()[:1200])
    for c in ['MEASURE', 'Measure', 'measure', 'UNIT_MEASURE', 'ACTIVITY', 'COUNTERPART_AREA', 'REF_AREA', 'variable', 'indicator', 'Indicator']:
        if c in d.columns:
            print('  distinct', c, d[c].nunique(), list(d[c].unique())[:30])
