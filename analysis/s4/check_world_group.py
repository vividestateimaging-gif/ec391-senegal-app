"""Read-only check of verify-report.md M2 and section 3 item 10 (F-20261125-2).

Recomputes the section 4 world-group numbers under two rules and prints both:
  old rule: regions.csv rows with is_aggregate == 0 (keeps codes with no World Bank region)
  new rule: is_aggregate == 0 and a World Bank region (region != "")
Also lists the peer-switcher (year, country) points where BACI shows exports but no HS 27 row
(the s4-fuel-share gaps of item 10), and the facts behind the typed years:
the newest BACI year, whether it is the least complete year (largest gap to WDI's world total),
and the newest PWT year with data.

Writes nothing. Run: .venv/bin/python analysis/s4/check_world_group.py
"""
from __future__ import annotations

import json
import pathlib
import sys

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from common import CLEAN, CONFIG, FOCUS, FUEL_HS2, START_YEAR, baci_world_gap_pct, global_and_ssa_rank  # noqa: E402

TOP5 = ["67", "25", "03", "28", "12"]
PEERS = ["SEN", "CIV", "GHA", "MLI"]


def regions(rule: str) -> pd.DataFrame:
    reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
    reg = reg[reg["is_aggregate"].astype(str) == "0"]
    if rule == "new":
        reg = reg[reg["region"] != ""]
    return reg


def baci_numbers(rule: str, year: int) -> dict:
    reg = regions(rule)
    economies = set(reg["iso3"])
    ssa = set(reg.loc[reg["region_code"] == "SSF", "iso3"])
    h2 = pd.read_parquet(CLEAN / "trade_world_hs2.parquet")
    h2 = h2[(h2["year"] == year) & (~h2["is_world_total"])].copy()
    h2["hs2"] = h2["hs2"].astype(str).str.zfill(2)
    world = h2.groupby("hs2")["export_value_kusd"].sum()
    w_share = world / world.sum()
    h2 = h2[h2["exporter_iso3"].isin(economies)]
    tot = h2.groupby("exporter_iso3")["export_value_kusd"].sum()
    out = {"n_exporters": int(len(tot)), "kept_non_wb": sorted(set(h2["exporter_iso3"]) - set(regions("new")["iso3"]))}
    for k in TOP5:
        xk = h2[h2["hs2"] == k].groupby("exporter_iso3")["export_value_kusd"].sum().reindex(tot.index).fillna(0.0)
        rca = (xk / tot) / w_share[k]
        out[f"rca_rank_hs{k}"] = global_and_ssa_rank(rca, FOCUS, ssa)
    fuel = h2[h2["hs2"] == FUEL_HS2].groupby("exporter_iso3")["export_value_kusd"].sum().reindex(tot.index).fillna(0.0)
    out["fuel_share_rank"] = global_and_ssa_rank(100 * fuel / tot, FOCUS, ssa)
    return out


def pwt_numbers(rule: str, year: int) -> dict:
    reg = regions(rule)
    economies = set(reg["iso3"])
    ssa = set(reg.loc[reg["region_code"] == "SSF", "iso3"])
    pwt = pd.read_csv(CLEAN / "macro_pwt.csv")
    pwt = pwt[pwt["iso3"].isin(economies)]
    wide = pwt.pivot_table(index=["iso3", "year"], columns="indicator_code", values="value")
    wide.columns = [c.replace("PWT.", "") for c in wide.columns]
    xs = wide.xs(year, level="year")
    kl = xs["cn_per_emp"].dropna()
    hc = xs["hc"].dropna()
    base = xs.dropna(subset=["emp", "cn", "cgdpo"])
    base = base.assign(skilled=base["hc"] * base["emp"])
    base_h = base.dropna(subset=["hc"])

    def ratio(frame: pd.DataFrame, factor: str, members: list[str]) -> float:
        sel = frame.index.isin(members)
        return float((frame.loc[sel, factor].sum() / frame[factor].sum()) / (frame.loc[sel, "cgdpo"].sum() / frame["cgdpo"].sum()))

    ratios = {}
    for c in PEERS + ["SSF"]:
        members = sorted(ssa) if c == "SSF" else [c]
        ratios[c] = {
            "labour": round(ratio(base, "emp", members), 2),
            "capital": round(ratio(base, "cn", members), 2),
            "human": round(ratio(base_h, "skilled", members), 2),
        }
    return {
        "kept_non_wb_in_pwt": sorted(set(xs.index) - set(regions("new")["iso3"])),
        "kl_rank": global_and_ssa_rank(kl, FOCUS, ssa),
        "kl_world_median": round(float(kl.median())),
        "kl_sen_over_world_median": round(float(kl[FOCUS] / kl.median()), 2),
        "hc_rank": global_and_ssa_rank(hc, FOCUS, ssa),
        "hc_world_median": round(float(hc.median()), 2),
        "abundance_n": {"labour_capital": int(len(base)), "human_capital": int(len(base_h))},
        "abundance_ratios": ratios,
    }


def fuel_gaps() -> list[tuple[str, int]]:
    """(iso3, year) where a peers.json country exported in BACI but has no HS 27 row (drawn as a gap today)."""
    peers = json.loads((CONFIG / "peers.json").read_text(encoding="utf-8"))
    codes = list(peers["countries"])
    h2 = pd.read_parquet(CLEAN / "trade_world_hs2.parquet")
    h2 = h2[(~h2["is_world_total"]) & (h2["year"] >= START_YEAR) & (h2["exporter_iso3"].isin(codes))].copy()
    h2["hs2"] = h2["hs2"].astype(str).str.zfill(2)
    have = set(map(tuple, h2[["exporter_iso3", "year"]].drop_duplicates().itertuples(index=False)))
    fuel = set(map(tuple, h2.loc[h2["hs2"] == FUEL_HS2, ["exporter_iso3", "year"]].drop_duplicates().itertuples(index=False)))
    return sorted((c, int(y)) for c, y in have - fuel)


def compare_fuel_share_with_git(ref: str = "HEAD") -> None:
    """Point-by-point comparison of charts/s4-fuel-share.json with the version at `ref` (git show, read-only).
    Prints the gaps in the old version and every value that differs, so the fix can be shown to touch only them."""
    import subprocess

    root = HERE.parents[1]
    old_txt = subprocess.run(["git", "show", f"{ref}:charts/s4-fuel-share.json"], cwd=root, capture_output=True, text=True, check=True).stdout
    old = json.loads(old_txt)["data"]["series"]
    new = json.loads((root / "charts" / "s4-fuel-share.json").read_text(encoding="utf-8"))["data"]["series"]
    o = {(s["iso3"], x): y for s in old for x, y in zip(s["x"], s["y"])}
    n = {(s["iso3"], x): y for s in new for x, y in zip(s["x"], s["y"])}
    gaps_old = sorted(k for k, v in o.items() if v is None)
    gaps_new = sorted(k for k, v in n.items() if v is None)
    diff = sorted((k, o[k], n.get(k)) for k in o if o[k] != n.get(k))
    print(f"s4-fuel-share vs {ref}: same points {set(o) == set(n)}, gaps before {len(gaps_old)} {gaps_old}")
    print(f"  gaps now {len(gaps_new)} {gaps_new}")
    print(f"  values that differ {len(diff)}: {diff}")


def main() -> None:
    wt = pd.read_csv(CLEAN / "trade_world_hs2_world_totals.csv", dtype={"hs2": str})
    newest = int(wt["year"].max())
    gaps = {int(y): baci_world_gap_pct(int(y)) for y in sorted(wt["year"].unique()) if y >= START_YEAR}
    print("BACI world totals: years", int(wt["year"].min()), "to", newest)
    print("BACI vs WDI world export gap % by year:", {y: round(v, 1) for y, v in gaps.items()})
    print("Year with the largest gap:", max(gaps, key=gaps.get), "(newest year is", newest, ")")
    pwt = pd.read_csv(CLEAN / "macro_pwt.csv", usecols=["iso3", "year", "indicator_code", "value"])
    pwt_last = int(pwt.loc[(pwt["indicator_code"] == "PWT.cn_per_emp") & pwt["value"].notna(), "year"].max())
    pwt_last_sen = int(pwt.loc[(pwt["iso3"] == FOCUS) & (pwt["indicator_code"] == "PWT.cn_per_emp") & pwt["value"].notna(), "year"].max())
    print("PWT newest year with cn_per_emp data:", pwt_last, "(Senegal:", pwt_last_sen, ")")
    print()
    for rule in ("old", "new"):
        print(f"=== rule: {rule} ({'is_aggregate == 0' if rule == 'old' else 'is_aggregate == 0 and region != empty'}) ===")
        print("BACI", newest, json.dumps(baci_numbers(rule, newest), indent=None))
        print("PWT", pwt_last, json.dumps(pwt_numbers(rule, pwt_last), indent=None))
        print()
    g = fuel_gaps()
    print("Item 10: peer-switcher points with exports but no HS 27 row (drawn as gaps before the fix):", len(g), g)
    if "--compare-head" in sys.argv:
        compare_fuel_share_with_git("HEAD")


if __name__ == "__main__":
    main()
