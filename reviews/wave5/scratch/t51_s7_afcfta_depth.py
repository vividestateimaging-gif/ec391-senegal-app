"""T5.1: re-derive AfCFTA's DESTA depth (site: 5, 'derived, not an official DESTA value') by applying DESTA's published
rule (explanatory note, PDF p.3) to DESTA's coding. Each flag's mapping is checked on all treaties that have an official
index. Read-only on the project."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('s7_afcfta')
V = pd.read_csv(os.path.join(ROOT, 'data/raw/desta/desta_version_02_03.csv'), encoding='latin-1', low_memory=False)
I = pd.read_csv(os.path.join(ROOT, 'data/raw/desta/desta_indices_version_02_03.csv'), encoding='latin-1', low_memory=False)
m = I.merge(V, on='number', suffixes=('', '_v'))
print('merged', len(m))
print(pd.crosstab(m.mar_typedepth, m.full_fta))
pos = lambda cols: (m[[c for c in cols if c in m]].fillna(0) > 0).any(axis=1).astype(int)
rules = {
    'full_fta': lambda df: (df.mar_typedepth.fillna(0) >= 2).astype(int),
    'standards': lambda df: ((df[['sps_prov', 'tbt_prov']].fillna(0) > 0).any(axis=1)).astype(int),
    'investments': lambda df: ((df[[c for c in ['inv_chapter', 'inv_reference_service', 'inv_reference_bit'] if c in df]].fillna(0) > 0).any(axis=1)).astype(int),
    'services': lambda df: (df.ser_specific.fillna(0) > 0).astype(int),
    'procurement': lambda df: (df.proc_prov.fillna(0) > 0).astype(int),
    'competition': lambda df: (df.comp_chap.fillna(0) > 0).astype(int),
    'iprs': lambda df: ((df[[c for c in ['ipr_nt', 'ipr_mfn', 'ipr_scope_substantial_dummy', 'ipr_specific_enforcement_dummy', 'ipr_specific_prov'] if c in df]].fillna(0) > 0).any(axis=1)).astype(int),
}
agree = {}
for k, f in rules.items():
    got = f(m)
    agree[k] = float((got == m[k]).mean())
print('rule agreement with official flags:', {k: round(v, 3) for k, v in agree.items()})
af = V[V.base_treaty == 988]
flags = {k: int(f(af).iloc[0]) for k, f in rules.items()}
depth = sum(flags.values())
print('AfCFTA flags', flags, 'depth', depth)
row = [r for r in chart('s7-agreements')['data']['rows'] if r[0].startswith('African Continental')][0]
log('s7-agreements (+ takeaway)', 'AfCFTA DESTA depth derived with DESTA rule (shown 5)', row[6], f'{depth} {flags}; rule agrees with official flags on {min(agree.values()):.1%}-{max(agree.values()):.1%} of coded treaties', 'data/raw/desta/desta_version_02_03.csv + explanatory_notes_indices_final.pdf',
    'match' if depth == 5 else 'mismatch', 'full_fta rule mar_typedepth >= 2 inferred from the official index')
