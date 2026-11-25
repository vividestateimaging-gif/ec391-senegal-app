"""Read-only check of the world rank group used in section 9 (fix round 1, number-verifier finding M3).

For each ranked IMF measure it prints Senegal's rank two ways:
  old rule: IMF codes matched to regions.csv as they are, every row with is_aggregate == 0 counted
            (this kept Taiwan, which has no World Bank region, and lost Kosovo and West Bank and Gaza, whose IMF codes
            UVK and WBG differ from the World Bank's XKX and PSE)
  stated rule: World Bank economies = regions.csv rows with a World Bank region, IMF codes UVK and WBG mapped to XKX and PSE
It also lists the IMF codes that match no World Bank economy under the stated rule (aggregates and non-World Bank
territories) and the regions.csv economies that have no World Bank region. Prints only, writes nothing.
Run: .venv/bin/python -I analysis/s9/explore_rank_group.py
"""
from __future__ import annotations

import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
IMF_TO_WB = {"UVK": "XKX", "WBG": "PSE"}

reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
imf = pd.read_csv(CLEAN / "t18_imf_datamapper_checks.csv", keep_default_na=False, na_values=[""])
imf["year"] = imf["year"].astype(int)

econ_old = set(reg.loc[reg["is_aggregate"].astype(int) == 0, "iso3"])
econ_new = set(reg.loc[(reg["is_aggregate"].astype(int) == 0) & (reg["region"].str.strip() != ""), "iso3"])
ssa = set(reg.loc[(reg["is_aggregate"].astype(int) == 0) & (reg["region_code"] == "SSF"), "iso3"])

print("regions.csv rows with is_aggregate == 0 and no World Bank region (not World Bank economies):")
no_region = reg[(reg["is_aggregate"].astype(int) == 0) & (reg["region"].str.strip() == "")]
for _, r in no_region.iterrows():
    print(f"  {r['iso3']:4} {r['country']:30} note: {r['note'][:80]}")
print(f"  {len(econ_old)} economies under the old rule, {len(econ_new)} under the stated rule, {len(ssa)} in Sub-Saharan Africa\n")


def ranks(ind: str, year: int, higher_is_better: bool, econ: set, mapping: dict) -> tuple:
    d = imf[(imf["indicator"] == ind) & (imf["year"] == year)].dropna(subset=["value"])
    v = d.set_index("iso3")["value"].astype(float)
    v = v.rename(index=mapping)
    if v.index.has_duplicates:
        raise ValueError(f"{ind} {year}: duplicate codes after mapping {sorted(v.index[v.index.duplicated()])}")
    v = v[v.index.isin(econ)]
    g = v.rank(ascending=not higher_is_better, method="min").astype(int)
    s = v[v.index.isin(ssa)]
    r = s.rank(ascending=not higher_is_better, method="min").astype(int)
    return int(g["SEN"]), len(v), int(r["SEN"]), len(s), v


MEASURES = [("Current account 2025 (1 = largest surplus)", "BCA_NGDPD", 2025, True),
            ("Current account 2023 (1 = largest surplus)", "BCA_NGDPD", 2023, True),
            ("Government debt 2025 (1 = lowest)", "GGXWDG_NGDP", 2025, False),
            ("Government debt 2023 (1 = lowest)", "GGXWDG_NGDP", 2023, False),
            ("Real GDP growth 2025 (1 = fastest)", "NGDP_RPCH", 2025, True),
            ("Real GDP growth 2024 (1 = fastest)", "NGDP_RPCH", 2024, True),
            ("Inflation 2025 (1 = lowest)", "PCPIPCH", 2025, False),
            ("Inflation 2024 (1 = lowest)", "PCPIPCH", 2024, False)]

print(f"{'measure':46} {'old rule':>16} {'stated rule':>16}   values that move the world rank")
for label, ind, year, hib in MEASURES:
    go, gno, ro, rno, vo = ranks(ind, year, hib, econ_old, {})
    gn, gnn, rn, rnn, vn = ranks(ind, year, hib, econ_new, IMF_TO_WB)
    sen = vn["SEN"]
    moved = []
    for code in sorted(set(vn.index) ^ set(vo.index)):
        val = vn.get(code, vo.get(code))
        better = (val > sen) if hib else (val < sen)
        moved.append(f"{code} {val:+.1f} ({'better' if better else 'worse'} than SEN {sen:+.1f})")
    print(f"{label:46} {go:>3} of {gno:<3} / {ro:>2} of {rno:<3} {gn:>3} of {gnn:<3} / {rn:>2} of {rnn:<3}   {'. '.join(moved)}")

print("\nIMF codes with a 2025 debt value that match no World Bank economy under the stated rule (should be aggregates only):")
d = imf[(imf["indicator"] == "GGXWDG_NGDP") & (imf["year"] == 2025)].dropna(subset=["value"])
codes = sorted(set(d["iso3"].replace(IMF_TO_WB)) - econ_new)
print("  " + ", ".join(codes))
print("\nIMF codes in the file that are economies in regions.csv under the old rule but not the stated rule:")
print("  " + ", ".join(sorted((set(d["iso3"]) & econ_old) - econ_new)))
print("\nWorld Bank economies with no 2025 debt value in the IMF file after the code map:")
print("  " + ", ".join(sorted(econ_new - set(d["iso3"].replace(IMF_TO_WB)))))
