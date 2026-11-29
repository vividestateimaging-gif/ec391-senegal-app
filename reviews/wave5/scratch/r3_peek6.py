import os
import pandas as pd
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
for f in ["data/raw/unctadstat/US_FdiFlowsStock.csv", "data/raw/imf/imf_bop_di_flows.csv", "data/raw/imf/imf_iip_di_positions.csv", "data/raw/imf/imf_dip_SEN_all_indicators.csv"]:
    d = pd.read_csv(os.path.join(ROOT, f), low_memory=False)
    print("=====", f, d.shape)
    print(d.columns.tolist())
    print(d.head(3).to_string()[:2500])
    for c in d.columns:
        if d[c].dtype == object and d[c].nunique() < 40:
            print("  ", c, d[c].unique()[:40])
