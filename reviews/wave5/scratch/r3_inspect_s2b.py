import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *
d = wdi("IC.BRE.P1.RF")
print("B-READY years:", d.year.value_counts().to_dict(), "n econ", d[d.iso3.isin(economies())].iso3.nunique())
print(d[d.iso3 == "SEN"])
x = read_xlsx_any("data/raw/ti_cpi/CPI2025_Results.xlsx")
ts = x["CPI Timeseries 2012 - 2025"]
print(ts.iloc[2:5, :20].to_string())
print(ts[ts[1] == "SEN"].iloc[:, :54].to_string())
h = x["CPI Historical"]
print(h.iloc[2:5].to_string())
print(h[(h[1] == "SEN")].iloc[:3].to_string())
g = x["CPI2025"]
print(g.iloc[2:6].to_string())
