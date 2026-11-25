"""Re-derive the verify-report findings for section 3 (M1 and items 2, 3, 4, 10) from data/clean and config.

Prints only, writes nothing. Run before and after the fix:
    .venv/bin/python analysis/s3/verify_fix_round1.py
"""
from __future__ import annotations

import pandas as pd

import common as c


def hs2_ranges(codes: list[str]) -> str:
    nums = sorted(int(x) for x in codes)
    out, start, prev = [], nums[0], nums[0]
    for n in nums[1:] + [None]:
        if n is not None and n == prev + 1:
            prev = n
            continue
        out.append(f"{start:02d}" if start == prev else f"{start:02d}-{prev:02d}")
        if n is not None:
            start = prev = n
    return ", ".join(out)


def main() -> None:
    reg = c.regions()
    no_region = reg[(reg["is_aggregate"].astype(int) == 0) & (reg["region"] == "")]
    print("M1. regions.csv rows with is_aggregate = 0 and no World Bank region:", no_region["iso3"].tolist())

    bl = pd.read_parquet(c.CLEAN / "trade_bilateral_totals.parquet")
    latest = int(bl["year"].max())

    def hhi_by(role: str, year: int) -> pd.Series:
        me, other = (("exporter_iso3", "importer_iso3") if role == "exporter" else ("importer_iso3", "exporter_iso3"))
        g = bl[bl["year"] == year].groupby([me, other], as_index=False)["value_kusd"].sum()
        g["sh"] = g["value_kusd"] / g.groupby(me)["value_kusd"].transform("sum")
        return (g["sh"] ** 2).groupby(g[me]).sum()

    econ_old = set(reg.loc[reg["is_aggregate"].astype(int) == 0, "iso3"])
    econ_new = set(reg.loc[(reg["is_aggregate"].astype(int) == 0) & (reg["region"] != ""), "iso3"])
    ssa = set(reg.loc[reg["region_code"] == "SSF", "iso3"])
    for role in ("exporter", "importer"):
        for year in (latest, latest - 1, latest - 11):
            h = hhi_by(role, year)
            for label, econ in (("is_aggregate==0", econ_old), ("has WB region", econ_new)):
                v = h[h.index.isin(econ)]
                kept = sorted(set(v.index) & set(no_region["iso3"]))
                r = v.rank(method="min").astype(int)
                r_ssa = v[v.index.isin(ssa)].rank(method="min").astype(int)
                peers = {iso: f"{r.get(iso)} of {len(v)}" for iso in c.peer_isos() if iso in r.index}
                print(f"  {role} {year} [{label}] N={len(v)} median={v.median():.4f} SEN {r.get('SEN')} of {len(v)} "
                      f"(SSA {r_ssa.get('SEN')} of {len(r_ssa)}) peers={peers} non-WB kept={kept}")

    # Item 2: goods balance as % of WDI GDP by year
    mt = c.macro_trade()
    gn = c.wdi_series(mt, "BN.GSR.MRCH.CD").merge(c.gdp_usd(), on=["iso3", "year"])
    gn = gn[(gn["iso3"] == "SEN") & (gn["year"] >= c.START_YEAR)].copy()
    gn["pct"] = gn["value"] / gn["gdp_usd"] * 100
    gn = gn.sort_values("pct")
    print("\nItem 2. Senegal goods balance, % of WDI GDP, widest first:")
    print(gn[["year", "value", "pct"]].head(5).to_string(index=False))
    print("  widest in dollars:", int(gn.loc[gn["value"].idxmin(), "year"]), "widest as % of GDP:", int(gn.iloc[0]["year"]))

    # Item 3: HS 2711 in Senegal's own Comtrade report
    fu = pd.read_csv(c.CLEAN / "trade_sen_fuels_hs27.csv", dtype={"hs_code": str})
    fc = fu[(~fu["source"].str.contains("BACI")) & (fu["hs_code"] == "2711") & (fu["partner"] == "World")]
    print("\nItem 3. HS 2711 exports in Senegal's own report, million USD:")
    print(fc[["year", "value_usd"]].assign(value_musd=lambda d: d["value_usd"] / 1e6)[["year", "value_musd"]].to_string(index=False))

    # Item 4: manufactures rule in config vs the note's rule
    pg = c.product_groups()
    manuf_cfg = pg.loc[pg["commodity_or_manufacture"] == "Manufactures", "hs2"].tolist()
    comm_cfg = pg.loc[pg["commodity_or_manufacture"] != "Manufactures", "hs2"].tolist()
    print("\nItem 4. config manufactures chapters:", hs2_ranges(manuf_cfg))
    print("        config primary commodity chapters:", hs2_ranges(comm_cfg))
    note_rule = [f"{n:02d}" for n in range(28, 97) if n != 71 and not 74 <= n <= 81]
    print("        note's rule (28-96 except 71, 74-81) differs from config on:", sorted(set(note_rule) ^ set(manuf_cfg)))
    w = pd.read_parquet(c.CLEAN / "trade_world_hs2.parquet")
    w = w[(w["exporter_iso3"] == "GHA") & (w["year"] == latest) & (~w["is_world_total"])]
    tot = w["export_value_kusd"].sum()
    print(f"        Ghana {latest} manufactures share: config rule {w[w['hs2'].isin(manuf_cfg)]['export_value_kusd'].sum() / tot * 100:.2f}%, "
          f"note's rule {w[w['hs2'].isin(note_rule)]['export_value_kusd'].sum() / tot * 100:.2f}%")

    # Item 10: Sub-Saharan Africa aggregate openness years in the clean file
    op = c.wdi_series(mt, "NE.TRD.GNFS.ZS")
    ssf_years = sorted(op.loc[op["iso3"] == "SSF", "year"].astype(int).tolist())
    print("\nItem 10. SSF openness years in data/clean/macro_trade.csv:", ssf_years[0], "to", ssf_years[-1],
          "continuous" if ssf_years == list(range(ssf_years[0], ssf_years[-1] + 1)) else "with gaps",
          "| clean file first year:", int(mt["year"].min()))


if __name__ == "__main__":
    main()
