"""Independent re-check of section 5 headline numbers straight from data/clean/, without common.py.

Compares with the chart files and results JSON written by tiva.py, sectors.py and sources.py.
Prints PASS/FAIL per check. Exit code 1 if any check fails.

Run: .venv/bin/python analysis/s5/check_numbers.py
"""
from __future__ import annotations

import json
import pathlib
import sys

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
CHARTS = ROOT / "charts"
RES = ROOT / "analysis" / "s5" / "results"

fails = 0


def check(label: str, ok: bool, detail: str = "") -> None:
    global fails
    print(("PASS " if ok else "FAIL ") + label + (f"  [{detail}]" if detail else ""))
    if not ok:
        fails += 1


def main() -> int:
    reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
    agg = set(reg.loc[reg["is_aggregate"].astype(str) == "1", "iso3"])
    ssa = set(reg.loc[(reg["is_aggregate"].astype(str) == "0") & (reg["region_code"] == "SSF"), "iso3"])

    cy = pd.read_csv(CLEAN / "gvc_country_year.csv", keep_default_na=False, na_values=[""])
    tiva = cy[(cy["source"] == "OECD TiVA 2025 edition") & (~cy["iso3"].isin(agg))].copy()
    tiva["year"] = tiva["year"].astype(int)
    last = int(tiva["year"].max())
    t = tiva[tiva["year"] == last].set_index("iso3")
    T = json.loads((RES / "tiva.json").read_text(encoding="utf-8"))
    S = json.loads((RES / "sectors.json").read_text(encoding="utf-8"))
    R = json.loads((RES / "sources.json").read_text(encoding="utf-8"))

    # --- TiVA headline values and ranks (1 = highest)
    sen = t.loc["SEN"]
    check("TiVA last year is 2022 and 80 economies", last == 2022 and len(t) == 80, f"{last}, {len(t)}")
    check("8 Sub-Saharan economies in TiVA", len(set(t.index) & ssa) == 8, str(sorted(set(t.index) & ssa)))
    for col, key in [("backward_share", "backward"), ("forward_share", "forward"), ("participation", "participation")]:
        check(f"SEN {last} {key} = results", round(float(sen[col]), 1) == T["sen"][str(last)][key], f"{sen[col]:.3f} vs {T['sen'][str(last)][key]}")
        g = int((t[col] > sen[col]).sum()) + 1
        r = int((t.loc[t.index.isin(ssa), col] > sen[col]).sum()) + 1
        rk = T["ranks_last"]["SEN"][col]
        check(f"SEN {key} rank {g} of 80, {r} of 8", rk["global"] == g and rk["global_n"] == 80 and rk["regional"] == r and rk["regional_n"] == 8, str(rk))
    check("SEN participation = backward + forward", abs(sen["backward_share"] + sen["forward_share"] - sen["participation"]) < 0.05)
    check("SEN gross = dva + fva (USD m)", abs(sen["dva"] + sen["fva"] - sen["gross_exports"]) < 1.0, f"{sen['dva'] + sen['fva'] - sen['gross_exports']:.3f}")
    check("backward > forward in every TiVA year for SEN", bool((tiva[tiva["iso3"] == "SEN"]["backward_share"] > tiva[tiva["iso3"] == "SEN"]["forward_share"]).all()))
    med = float(t["participation"].median())
    check("TiVA participation median", round(med, 1) == T["median_all_last"]["participation"], f"{med:.3f}")

    # --- chart values agree with the clean file
    c = json.loads((CHARTS / "s5-participation-sen-civ.json").read_text(encoding="utf-8"))
    s = next(x for x in c["data"]["series"] if x["iso3"] == "SEN" and "backward" in x["name"])
    check("chart s5-participation-sen-civ SEN backward 2022", s["y"][-1] == round(float(sen["backward_share"]), 1) and s["x"][-1] == last)
    c = json.loads((CHARTS / "s5-rank-table.json").read_text(encoding="utf-8"))
    check("chart s5-rank-table participation rank cell", c["data"]["rows"][2][2] == f"{T['ranks_last']['SEN']['participation']['global']} of 80")

    # --- Eora 2015 (real years only) for GHA and MLI
    eora = cy[(cy["source"].str.startswith("UNCTAD-Eora")) & (cy["data_status"] == "Eora MRIO estimate") & (~cy["iso3"].isin(agg))].copy()
    eora["year"] = eora["year"].astype(int)
    elast = int(eora["year"].max())
    e = eora[eora["year"] == elast].set_index("iso3")
    check("Eora real data ends 2015", elast == 2015, str(elast))
    for code in ["GHA", "MLI", "SEN"]:
        check(f"Eora {elast} {code} participation = results", round(float(e.loc[code, "participation"]), 1) == R["eora"]["last"][code]["participation"],
              f"{e.loc[code, 'participation']:.3f} vs {R['eora']['last'][code]['participation']}")
    n_e = int(e["participation"].notna().sum())
    check("Eora economies with data", n_e == R["eora"]["n_econ"], f"{n_e} vs {R['eora']['n_econ']}")

    # --- World Bank forwardness, OECD tables, SEN 2022, rank of 80 (1 = most upstream)
    wb = pd.read_csv(CLEAN / "gvc_wb_country_year.csv", keep_default_na=False, na_values=[""])
    wb["year"] = wb["year"].astype(int)
    wt = wb[(wb["wb_source_table"] == "tiva") & (~wb["iso3"].isin(agg)) & (wb["iso3"].isin(set(reg["iso3"])))]
    wlast = int(wt["year"].max())
    w = wt[wt["year"] == wlast].set_index("iso3")
    check("WB OECD-table economies = 80", len(w) == 80, str(len(w)))
    fw = float(w.loc["SEN", "forwardness"])
    check("SEN forwardness 2022 = results", round(fw, 2) == R["forwardness"]["sen_oecd_last"], f"{fw:.4f}")
    g = int((w["forwardness"] > fw).sum()) + 1
    r = int((w.loc[w.index.isin(ssa), "forwardness"] > fw).sum()) + 1
    rk = R["forwardness"]["sen_rank_oecd_last"]
    check(f"SEN forwardness rank {g} of 80, {r} of 8", rk["global"] == g and rk["regional"] == r, str(rk))
    check("SEN forwardness negative in every OECD-table year", bool((wt[wt["iso3"] == "SEN"]["forwardness"] < 0).all()))
    pf = float(w.loc["SEN", "pure_forward_share"])
    print(f"info SEN pure forward share {wlast} raw = {pf:.4f} (results {R['disagree']['wb_oecd_last']['pure_forward']}, T1.3 said 14.0)")
    check("SEN pure forward rounding", round(pf, 1) == R["disagree"]["wb_oecd_last"]["pure_forward"])
    we = wb[(wb["wb_source_table"] == "eora") & (wb["iso3"] == "SEN")]
    check("SEN forwardness positive in every Eora-table year", bool((we["forwardness"] > 0).all()), f"{we['year'].min()}-{we['year'].max()}")

    # --- TiVA sectors: top 5 by export share and foreign content, SEN 2022
    sec = pd.read_csv(CLEAN / "gvc_sector.csv", keep_default_na=False, na_values=[""])
    b = sec[(sec["source"] == "OECD TiVA 2025 edition") & (sec["iso3"] == "SEN") & (sec["sector_level"] == "base (TiVA 50 industries)") & (sec["year"].astype(int) == last)]
    b = b.sort_values("sector_share_of_exports", ascending=False)
    top5 = b.head(5)
    print("info top 5 TiVA industries 2022:", [(r["sector_code"], round(r["sector_share_of_exports"], 1), round(r["backward_share"], 1)) for _, r in top5.iterrows()])
    check("results top-5 codes match", [x["code"] for x in S["tiva"]["top"][:5]] == top5["sector_code"].tolist())
    check("top-5 export shares match", [x["share"] for x in S["tiva"]["top"][:5]] == [round(v, 1) for v in top5["sector_share_of_exports"]])
    check("top-5 foreign content match", [x["fva_share"] for x in S["tiva"]["top"][:5]] == [round(v, 1) for v in top5["backward_share"]])
    b07 = b[b["sector_code"] == "B07"].iloc[0]
    m = b[b["sector_code"] == "M"].iloc[0]
    print(f"info T1.3 listed metal ore mining (B07, {b07['sector_share_of_exports']:.1f}%) as a largest industry but not professional services (M, {m['sector_share_of_exports']:.1f}%)")

    # --- World Bank sectors: forwardness of ores, refining, food, SEN 2022
    ws = pd.read_csv(CLEAN / "gvc_wb_sector.csv", keep_default_na=False, na_values=[""], dtype={"quality_flag": str})
    ws["year"] = ws["year"].astype(int)
    w1 = ws[(ws["iso3"] == "SEN") & (ws["wb_source_table"] == "tiva") & (ws["year"] == wlast)]
    def fwd(sub: str) -> float:
        return float(w1[w1["sect_name"].str.contains(sub, case=False, regex=False)].iloc[0]["forwardness"])
    check("ores upstream, refining and food downstream", fwd("metal ores") > 0 and fwd("refined petroleum") < 0 and fwd("food products") < 0,
          f"ores {fwd('metal ores'):.2f}, refining {fwd('refined petroleum'):.2f}, food {fwd('food products'):.2f}")
    big = w1[w1["sector_share_of_exports"] >= 1.0]
    # Same rule as the charts: read the index at two decimals, so one that rounds to 0.00 is in the middle, not up or down.
    f2 = big["forwardness"].astype(float).round(2)
    n_up, n_down, n_mid = int((f2 > 0).sum()), int((f2 < 0).sum()), int((f2 == 0).sum())
    check("WB big sectors count and up/down/middle split", len(big) == S["wb"]["n_big"] and n_up == S["wb"]["n_up"] and n_down == S["wb"]["n_down"]
          and n_mid == S["wb"].get("n_mid", 0) and n_up + n_down + n_mid == len(big),
          f"{len(big)}, up {n_up}, down {n_down}, middle {n_mid}")
    bv = big.sort_values("gvc", ascending=False).head(3)
    check("WB top-3 by GVC value match", [int(x["sector_num"]) for x in S["wb"]["by_gvc_value"][:3]] == bv["sector_num"].astype(int).tolist())

    # --- sources disagree: overlap year gap in participation (TiVA vs Eora)
    gap = float(e.loc["SEN", "participation"]) - float(tiva[(tiva["iso3"] == "SEN") & (tiva["year"] == elast)].iloc[0]["participation"])
    print(f"info participation gap in {elast}: Eora minus TiVA = {gap:.2f} points")

    # --- export coverage (crosscheck file)
    cc = pd.read_csv(CLEAN / "gvc_export_crosscheck.csv", keep_default_na=False, na_values=[""])
    cc["year"] = cc["year"].astype(int)
    for code, src, key in [("SEN", "OECD TiVA 2025 edition", "SEN_tiva"), ("GHA", "UNCTAD-Eora GVC database (2018 update rev0323)", "GHA_eora"), ("MLI", "UNCTAD-Eora GVC database (2018 update rev0323)", "MLI_eora")]:
        d = cc[(cc["iso3"] == code) & (cc["source"] == src) & cc["ratio_to_wdi_pct"].notna()]
        if "Eora" in src:
            d = d[d["year"] <= elast]
        check(f"coverage mean {key}", round(float(d["ratio_to_wdi_pct"].mean()), 1) == R["coverage"][key]["mean"], f"{d['ratio_to_wdi_pct'].mean():.2f}")

    print(f"\n{fails} check(s) failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
