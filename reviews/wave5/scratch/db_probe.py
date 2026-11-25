"""Probe Doing Business JSON: ranked rows with empty iso3 or aggregate codes. Read-only."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
for fn in ['IC.BUS.EASE.XQ.json', 'TRD.ACRS.BRDR.RK.DB19.json']:
    d = json.load(open(os.path.join(RAW, 'doing_business', fn)))[1]
    ranked = [r for r in d if r['value'] is not None and r['date'] == '2019']
    print(fn, 'ranked rows', len(ranked))
    for r in ranked:
        if not r['countryiso3code'] or r['countryiso3code'] in AGG:
            print('  ', r['country'], repr(r['countryiso3code']), r['value'])
    vals = sorted(r['value'] for r in ranked)
    print('  max rank', vals[-1], 'distinct', len(set(vals)))
