"""F-20261126-8 scratch: inspect the trade-weighted tariff and import rows for SEN and peers in the clean file.
Prints only. Run: .venv/bin/python reviews/fix/scratch/F-20261126-8/inspect_tw.py
"""
import pandas as pd

t = pd.read_csv("data/clean/policy_tariffs.csv", keep_default_na=False, na_values=[""])
peers = ["SEN", "CIV", "GHA", "MLI"]
keep = ["mfn_applied_trade_weighted_avg", "imports_bn_usd", "mfn_applied_simple_avg"]
m = t[t["iso3"].isin(peers) & t["measure"].isin(keep) & t["product_group"].isna()]
pd.set_option("display.width", 250)
pd.set_option("display.max_colwidth", 70)
print(m[["iso3", "scope", "measure", "year", "value", "unit", "source"]].to_string())
print()
tw = t[(t["measure"] == "mfn_applied_trade_weighted_avg") & (t["scope"] == "all") & t["product_group"].isna()]
print("trade-weighted 'all' rows, year counts:", tw["year"].value_counts(dropna=False).sort_index().to_dict())
print("sources:", tw["source"].unique())
sa = t[(t["measure"] == "mfn_applied_simple_avg") & (t["scope"] == "all") & t["product_group"].isna()
       & t["source"].str.contains("summary tariff")]
both = tw.set_index("iso3")["year"].to_frame("tw_year").join(sa.set_index("iso3")["year"].to_frame("simple_year"), how="inner")
print("economies with both:", len(both))
print("tw_year minus simple_year:", (both["tw_year"] - both["simple_year"]).value_counts(dropna=False).sort_index().to_dict())
