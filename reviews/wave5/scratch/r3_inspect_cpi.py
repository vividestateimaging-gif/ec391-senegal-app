import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *

x = read_xlsx_any("data/raw/ti_cpi/CPI2025_Results.xlsx")
ts = x["CPI Timeseries 2012 - 2025"]
print(list(ts.iloc[3]))
sen = ts[ts[1] == "SEN"]
print(list(sen.iloc[0]))
