import os
import pandas as pd
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
d = pd.read_csv(os.path.join(ROOT, "data/raw/imf/imf_dip_SEN_all_indicators.csv"), low_memory=False)
q = d[(d.INDICATOR == "INWD_D_NETLA_FALL_ALL") & (d.TIME_PERIOD == 2022) & (d.DV_TYPE == "O")]
q = q.sort_values("OBS_VALUE", ascending=False)
print(q[["COUNTERPART_COUNTRY", "OBS_VALUE", "STATUS"]].head(20).to_string())
codes = sorted(c for c in d.COUNTERPART_COUNTRY.unique() if not (len(c) == 3 and c.isalpha()))
print("non-ISO3 counterpart codes:", codes)
q2 = d[(d.INDICATOR == "INWD_D_NETLA_FALL_ALL") & (d.TIME_PERIOD == 2024) & (d.DV_TYPE == "SCC")].sort_values("OBS_VALUE", ascending=False)
print(q2[["COUNTERPART_COUNTRY", "OBS_VALUE", "STATUS"]].head(15).to_string())
print("confidential 2024 SCC:", sorted(q2[q2.STATUS == "C"].COUNTERPART_COUNTRY))
print("years official:", sorted(d[(d.DV_TYPE == "O") & (d.INDICATOR == "INWD_D_NETLA_FALL_ALL")].TIME_PERIOD.unique()))
p = pd.read_csv(os.path.join(ROOT, "data/raw/imf/imf_dip_peers_totals.csv"), low_memory=False, nrows=5)
print(p.columns.tolist()); print(p.head(3).to_string())
