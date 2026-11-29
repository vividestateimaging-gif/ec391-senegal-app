import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *
u = pd.read_csv(os.path.join(ROOT, "data/raw/unctadstat/US_FdiFlowsStock.csv"), low_memory=False)
ec = u[["Economy", "Economy Label"]].drop_duplicates()
pa = json.load(open(os.path.join(ROOT, "data/raw/comtrade/t18_ref_partnerAreas.json")))["results"]
c2 = {int(r["id"]): (r.get("PartnerCodeIsoAlpha3") or "").strip() for r in pa if str(r["id"]).isdigit()}
M = meta(); E = economies(); NM = dict(zip(M.iso3, M.name))
ec["iso"] = ec.Economy.map(c2)
ok = ec[ec.iso.isin(E)]
print("UNCTAD economies:", len(ec), "mapped to WB economies via Comtrade codes:", len(ok))
bad = ec[~ec.iso.isin(E)]
print(bad.to_string())
print("WB economies not matched:", sorted(E - set(ok.iso)))
