"""r5 s7 DESTA: calibrate DESTA's depth-flag rule on coded treaties (desta_version vs desta_indices), then apply to AfCFTA.
Run: .venv/bin/python -I reviews/wave6/scratch/r5_s7_desta.py"""
import os

import pandas as pd

RAW = os.path.join(os.getcwd(), "data", "raw", "desta")
v = pd.read_csv(os.path.join(RAW, "desta_version_02_03.csv"), encoding="latin-1", low_memory=False)
i = pd.read_csv(os.path.join(RAW, "desta_indices_version_02_03.csv"), encoding="latin-1")
v["number"] = v["number"].astype(str)
i["number"] = i["number"].astype(str)
VARS = {"full_fta": ["mar_typedepth"], "standards": ["sps_prov", "tbt_prov"], "investments": ["inv_chapter", "inv_reference_service", "inv_reference_bit"],
        "services": ["ser_specific"], "procurement": ["proc_prov"], "competition": ["comp_chap"],
        "iprs": ["ipr_nt", "ipr_mfn", "ipr_scope_substantial_dummy", "ipr_specific_enforcement_dummy", "ipr_specific_prov"]}
missing = [c for cs in VARS.values() for c in cs if c not in v.columns]
print("missing vars:", missing)
m = v.merge(i[["number"] + list(VARS)], on="number", how="inner", suffixes=("", "_idx"))
print("rows coded in both:", len(m))
for flag, cs in VARS.items():
    print("==", flag, cs)
    for c in cs:
        if c in m.columns:
            print("   ", c, pd.crosstab(m[c].fillna(-9), m[flag].fillna(-9)).to_dict())


def rule(r):
    out = {}
    out["full_fta"] = 1 if r.get("mar_typedepth") in (2, 2.0, 3, 3.0) else 0
    out["standards"] = 1 if (r.get("sps_prov") or 0) > 0 or (r.get("tbt_prov") or 0) > 0 else 0
    out["investments"] = 1 if any((r.get(c) or 0) > 0 for c in VARS["investments"]) else 0
    out["services"] = 1 if (r.get("ser_specific") or 0) > 0 else 0
    out["procurement"] = 1 if (r.get("proc_prov") or 0) > 0 else 0
    out["competition"] = 1 if (r.get("comp_chap") or 0) > 0 else 0
    out["iprs"] = 1 if any((r.get(c) or 0) > 0 for c in VARS["iprs"]) else 0
    return out


ok = {f: 0 for f in VARS}
n = 0
for _, r in m.iterrows():
    rr = {k: (None if pd.isna(x) else x) for k, x in r.items()}
    pr = rule(rr)
    if any(pd.isna(r[f]) for f in VARS):
        continue
    n += 1
    for f in VARS:
        ok[f] += int(pr[f] == int(r[f]))
print("rule agreement on", n, "treaties:", ok)
af = v[v["number"].isin(["988", "1110", "1110a"])]
for _, r in af.iterrows():
    rr = {k: (None if pd.isna(x) else x) for k, x in r.items()}
    pr = rule(rr)
    print("AfCFTA row", r["number"], r["name"], {c: rr.get(c) for cs in VARS.values() for c in cs}, "->", pr, "depth", sum(pr.values()))
