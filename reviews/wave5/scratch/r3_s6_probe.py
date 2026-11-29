import sys, os, json, re
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *
SSA = ssa(); ECON = economies()
u = pd.read_csv(os.path.join(ROOT, "data/raw/unctadstat/US_FdiFlowsStock.csv"), low_memory=False)
pa = json.load(open(os.path.join(ROOT, "data/raw/comtrade/t18_ref_partnerAreas.json")))["results"]
M49 = {int(r["id"]): (r.get("PartnerCodeIsoAlpha3") or "").strip() for r in pa if str(r["id"]).isdigit()}
M49[412] = "XKX"
u["iso"] = u.Economy.map(M49)
dup = u[["Economy", "Economy Label", "iso"]].drop_duplicates().groupby("iso").filter(lambda g: len(g) > 1)
print("ISO codes with more than one UNCTAD economy:\n", dup.to_string())
fl = u[(u["Flow Label"] == "Flow") & (u["Direction Label"] == "Inward")]
for code in (729, 736, 728, 230, 231):
    s = fl[fl.Economy == code].set_index("Year")["Millions of US$ at current prices"]
    print(code, s.get(2003), s.get(2011), s.get(2012), s.get(2024))
# WIR names not matched, SSA
from r3_lib import read_xlsx_any
x = read_xlsx_any("data/raw/unctad_wir/wir26_tab14.xlsx")["Sheet1"]
names = [re.sub(r"\s+", " ", str(v)).strip() for v in x.iloc[3:, 0] if v is not None]
n2i = {re.sub(r"\s+", " ", str(l)).strip().lower(): M49.get(c) for c, l in zip(u.Economy, u["Economy Label"])}
print("WIR names not matched:", [n for n in names if n.lower() not in n2i])
c = json.load(open(os.path.join(ROOT, "charts/s6-outward-destinations.json")))
for s in c["data"]["series"]:
    print(s["name"], list(zip(s["x"], s["y"])))
