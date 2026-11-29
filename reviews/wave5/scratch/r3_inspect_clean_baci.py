import pandas as pd, os
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
for f in ["trade_world_hs2.parquet", "trade_world_hs4.parquet", "trade_sen_hs6.parquet", "trade_bilateral_totals.parquet"]:
    d = pd.read_parquet(os.path.join(ROOT, "data/clean", f))
    print(f, d.shape, list(d.columns))
    print(d.head(3).to_string())
for f in ["trade_peers_totals.csv", "trade_sen_partner_year.csv", "trade_world_hs2_world_totals.csv", "trade_world_hs4_world_totals.csv", "trade_sen_baci_vs_wdi.csv", "trade_sen_fuels_hs27.csv", "trade_partner_capitals.csv"]:
    d = pd.read_csv(os.path.join(ROOT, "data/clean", f), keep_default_na=False, nrows=5)
    print(f, list(d.columns))
    print(d.head(3).to_string())
print(open(os.path.join(ROOT, "config/product_groups.csv")).read()[:3000])
print(open(os.path.join(ROOT, "config/product_groups_fish_hs.csv")).read()[:1500])
