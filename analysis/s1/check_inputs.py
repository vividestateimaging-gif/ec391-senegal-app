"""Print the shape and coverage of every input file section 1 reads.

Run: .venv/bin/python analysis/s1/check_inputs.py
Read-only. It writes nothing. It also cross-checks T1.1's macro_longrun.csv
against T1.6's t16_sen_longrun_wdi.csv for Senegal (same WDI series).
"""
from __future__ import annotations

import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_rows", 200)


def section(title: str) -> None:
    print()
    print("=" * 78)
    print(title)
    print("=" * 78)


def main() -> None:
    regions = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
    econ = regions[regions["is_aggregate"].astype(int) == 0]
    ssa = set(econ.loc[econ["region_code"] == "SSF", "iso3"])
    section("regions.csv")
    print("rows", len(regions), "economies", len(econ), "SSA economies", len(ssa))
    print("Namibia row present:", "NAM" in set(regions["iso3"]),
          "iso2 of NAM:", regions.loc[regions["iso3"] == "NAM", "iso2"].tolist())
    print("SEN row:")
    print(regions[regions["iso3"] == "SEN"].T)
    print("is_aggregate values:", regions["is_aggregate"].unique())
    print("non-WB entities (region_code empty):",
          econ.loc[econ["region_code"] == "", "iso3"].tolist())

    section("t16_sen_longrun_wdi.csv")
    lr = pd.read_csv(CLEAN / "t16_sen_longrun_wdi.csv")
    print(lr.shape)
    print(lr.notna().sum())

    section("macro_longrun.csv (T1.1)")
    ml = pd.read_csv(CLEAN / "macro_longrun.csv")
    print(ml.shape)
    print(ml.groupby("indicator_code")["year"].agg(["min", "max", "count"]))
    print("iso3 codes:", sorted(ml["iso3"].unique()))
    # Cross-check Senegal against T1.6
    pairs = {
        "NY.GDP.PCAP.KD": "gdp_pc_const2015_usd",
        "SP.POP.TOTL": "population",
        "NY.GDP.MKTP.KD.ZG": "gdp_real_growth_pct",
        "PA.NUS.FCRF": "xof_per_usd_official_avg",
    }
    for code, col in pairs.items():
        a = ml[(ml["iso3"] == "SEN") & (ml["indicator_code"] == code)][["year", "value"]]
        if a.empty:
            print(f"  {code}: not in macro_longrun for SEN")
            continue
        m = a.merge(lr[["year", col]], on="year", how="outer")
        m["diff"] = (m["value"] - m[col]).abs()
        both = m.dropna(subset=["value", col])
        print(f"  {code} vs {col}: years in both {len(both)}, "
              f"max abs diff {both['diff'].max():.6g}, "
              f"only macro_longrun {int(m[col].isna().sum())}, only t16 {int(m['value'].isna().sum())}")
    # Peer coverage of real GDP per capita from 1960
    g = ml[ml["indicator_code"] == "NY.GDP.PCAP.KD"].dropna(subset=["value"])
    print("NY.GDP.PCAP.KD first/last year by iso3:")
    print(g.groupby("iso3")["year"].agg(["min", "max", "count"]))

    section("macro_hdi.csv")
    hdi = pd.read_csv(CLEAN / "macro_hdi.csv")
    print(hdi.shape)
    print(hdi.groupby("indicator_code")["year"].agg(["min", "max", "count"]))
    codes = set(hdi["iso3"])
    print("codes not in regions.csv:", sorted(codes - set(regions["iso3"])))
    aggs = hdi[~hdi["iso3"].isin(econ["iso3"])][["iso3", "country"]].drop_duplicates()
    print("non-economy codes in HDI file:")
    print(aggs)
    h23 = hdi[(hdi["indicator_code"] == "HDR.hdi") & (hdi["year"] == 2023)].dropna(subset=["value"])
    h23e = h23[h23["iso3"].isin(econ["iso3"])]
    print("HDI 2023 values: all rows", len(h23), "WB economies", len(h23e),
          "SSA economies with value", len(h23e[h23e["iso3"].isin(ssa)]))
    print("SSA economies without HDI 2023:", sorted(ssa - set(h23e["iso3"])))
    print("HDI 2023 for countries not in WB economies list:",
          sorted(set(h23["iso3"]) - set(econ["iso3"])))
    rk = hdi[hdi["indicator_code"] == "HDR.hdi_rank"]
    print("hdi_rank rows:", len(rk), "years:", rk["year"].unique(), "unit:", rk["unit"].unique())
    print(rk[rk["iso3"].isin(["SEN", "CIV", "GHA", "MLI"])][["iso3", "year", "value"]])
    sen = hdi[hdi["iso3"] == "SEN"].pivot_table(index="year", columns="indicator_code", values="value")
    print("SEN HDI table (tail):")
    print(sen.tail(8))

    section("macro_social.csv")
    so = pd.read_csv(CLEAN / "macro_social.csv")
    print(so.shape)
    print(so.groupby(["indicator_code", "unit"])["year"].agg(["min", "max", "count"]))
    for iso in ["SEN", "SSF", "CIV", "GHA", "MLI", "WLD"]:
        sub = so[so["iso3"] == iso].dropna(subset=["value"])
        print(f"--- {iso}")
        for code, grp in sub.groupby("indicator_code"):
            yrs = sorted(grp["year"].astype(int).tolist())
            print(f"   {code}: {len(yrs)} years, {yrs[0]}-{yrs[-1]}, latest value {grp.sort_values('year')['value'].iloc[-1]:.2f}"
                  + (f", years {yrs}" if len(yrs) < 15 else ""))
    print("source column values:", so["source"].unique()[:3])


if __name__ == "__main__":
    main()
