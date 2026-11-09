"""Sanity checks behind the section 3 text. Prints only, writes nothing.

Run: .venv/bin/python analysis/s3/checks.py
"""
from __future__ import annotations

import pandas as pd

import common as c

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 20)
pd.set_option("display.max_colwidth", 60)


def main() -> None:
    mt = c.macro_trade()
    for iso in ["SSF", "WLD"]:
        s = mt[(mt["iso3"] == iso) & (mt["indicator_code"] == "NE.TRD.GNFS.ZS")].dropna(subset=["value"])
        print(f"{iso} openness years:", sorted(s["year"].tolist()))

    h = c.sen_hs6()
    pg = c.product_groups()[["hs2", "sub_group", "broad_group"]]
    h = h.merge(pg, on="hs2", how="left")
    latest = int(h["year"].max())

    # Nicaragua appears among the top 10 import sources in 2024 in both BACI and Senegal's own report
    nic = h[(h["year"] == latest) & (h["flow"] == "import") & (h["partner_iso3"] == "NIC")]
    print(f"\nImports from Nicaragua {latest}, top HS4 (thousand USD):")
    print(nic.groupby(["hs4", "sub_group"])["value_kusd"].sum().sort_values(ascending=False).head(5))

    # Top sub-groups per main destination
    print(f"\nTop export sub-groups by destination, {latest}:")
    for iso in ["MLI", "CHN", "IND", "CHE", "ESP", "USA", "ITA"]:
        x = h[(h["year"] == latest) & (h["flow"] == "export") & (h["partner_iso3"] == iso)]
        tot = x["value_kusd"].sum()
        g = (x.groupby("sub_group")["value_kusd"].sum().sort_values(ascending=False) / tot * 100).head(3)
        print(iso, round(tot / 1e6, 2), "bn USD |", " / ".join(f"{k} {v:.0f}%" for k, v in g.items()))

    # Chemicals sub-groups at the start year
    x0 = h[(h["year"] == c.START_YEAR) & (h["flow"] == "export")]
    chem = x0[x0["broad_group"] == "Chemicals"].groupby("sub_group")["value_kusd"].sum() / x0["value_kusd"].sum() * 100
    print(f"\nChemicals sub-groups, share of exports {c.START_YEAR}:")
    print(chem.sort_values(ascending=False))

    # HS names available in clean files
    f = pd.read_csv(c.CLEAN / "trade_sen_fuels_hs27.csv", dtype={"hs_code": str})
    print("\nHS names in trade_sen_fuels_hs27.csv:")
    print(f[["hs_code", "hs_name"]].drop_duplicates().to_string())

    # Round 2: why does Mali's manufactures share read 95% in 2003 (s3-commodity-shift)?
    # Whole HS2 chapters are classed as commodity or manufacture, so raw cotton (HS 52) counts as a manufacture.
    w = pd.read_parquet(c.CLEAN / "trade_world_hs2.parquet")
    w["hs2"] = w["hs2"].astype(str).str.zfill(2)
    w = w.merge(c.product_groups()[["hs2", "sub_group", "commodity_or_manufacture"]], on="hs2", how="left")
    for iso in ["MLI", "SEN"]:
        for yr in [c.START_YEAR, 2013, latest]:
            x = w[(w["exporter_iso3"] == iso) & (w["year"] == yr)]
            tot = x["export_value_kusd"].sum()
            top = (x.groupby(["hs2", "sub_group", "commodity_or_manufacture"])["export_value_kusd"].sum()
                   .sort_values(ascending=False).head(4) / tot * 100)
            print(f"\n{iso} {yr} top HS2 chapters, % of exports (total {tot / 1e6:.2f} bn USD):")
            print(top.round(1).to_string())

    # Mali's top export partner in BACI (peer check)
    bl = pd.read_parquet(c.CLEAN / "trade_bilateral_totals.parquet")
    m = bl[(bl["exporter_iso3"] == "MLI") & (bl["year"].isin([latest - 1, latest]))]
    print(f"\nMali's top export destinations in BACI, {latest - 1} and {latest}:")
    print(m.sort_values(["year", "value_kusd"], ascending=[True, False]).groupby("year").head(3)[["year", "importer_iso3", "value_kusd"]])


if __name__ == "__main__":
    main()
