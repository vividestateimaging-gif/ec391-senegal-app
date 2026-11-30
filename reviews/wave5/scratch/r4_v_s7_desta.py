"""T5.1 r4: try to re-derive DESTA depth (7 flags) from the content coding, validate on coded treaties, apply to AfCFTA."""
import pandas as pd, numpy as np
v = pd.read_csv("data/raw/desta/desta_version_02_03.csv", encoding="latin-1", low_memory=False)
ix = pd.read_csv("data/raw/desta/desta_indices_version_02_03.csv", encoding="latin-1", low_memory=False)
need = {"full_fta": ["mar_typedepth"], "standards": ["sps_prov", "tbt_prov"], "investments": ["inv_chapter", "inv_reference_service", "inv_reference_bit"],
        "services": ["ser_specific"], "procurement": ["proc_prov"], "competition": ["comp_chap"],
        "iprs": ["ipr_nt", "ipr_mfn", "ipr_scope_substantial_dummy", "ipr_specific_enforcement_dummy", "ipr_specific_prov"]}
cols = set(v.columns)
for k, vs in need.items():
    print(k, [(c, c in cols) for c in vs])
import sys
PROC = float(sys.argv[1]) if len(sys.argv) > 1 else 1
print("proc_prov value counts (all treaties):", v["proc_prov"].value_counts(dropna=False).to_dict())
print("proc_prov vs official procurement flag:", pd.crosstab(v.set_index(v.columns[0])["proc_prov"].reindex(ix["number"].astype(str)).values, ix["procurement"].values).to_dict() if False else "")
key = "number" if "number" in v.columns else v.columns[0]
v[key] = v[key].astype(str)
def flags(row):
    out = {}
    for k, vs in need.items():
        vals = [pd.to_numeric(row.get(c), errors="coerce") for c in vs if c in cols]
        if k == "full_fta":
            out[k] = int(any(x >= 2 for x in vals if not pd.isna(x)))   # mar_typedepth: 1 partial scope, 2 FTA, 3 customs union
        elif k == "procurement":
            out[k] = int(any(x >= PROC for x in vals if not pd.isna(x)))
        else:
            out[k] = int(any(x >= 1 for x in vals if not pd.isna(x)))
    return out
ids = ["3", "253", "366", "367", "584", "585", "586", "587", "688", "689", "690", "769", "780"]
ok = 0; tot = 0
for i in ids:
    r = v[v[key] == i]
    if r.empty:
        print(i, "not in version file"); continue
    f = flags(r.iloc[0])
    off = ix[ix["number"].astype(str) == i].iloc[0]
    offd = {k: int(off[k]) for k in ["full_fta", "standards", "investments", "services", "procurement", "competition", "iprs"]}
    same = f == offd
    ok += same; tot += 1
    print(i, off["name"][:40], "mine", sum(f.values()), "official", off["depth_index"], "same flags" if same else f"DIFF mine={f} off={offd}",
          "| mar_typedepth=", r.iloc[0].get("mar_typedepth"))
print(f"rule reproduces {ok}/{tot} coded treaties")
for i in ["988", "1110", "1110a"]:
    r = v[v[key] == i]
    if r.empty:
        print(i, "not in version file"); continue
    f = flags(r.iloc[0])
    print("AfCFTA", i, f, "depth", sum(f.values()), "| raw:", {c: r.iloc[0].get(c) for vs in need.values() for c in vs if c in cols})
