import json, os, sys
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
j = json.load(open(os.path.join(ROOT, "data/raw/comtrade/T1.2_comtrade_preview_SEN_2025_HS2709-2711_X.json")))
for d in j["data"]:
    print({k: d[k] for k in ("cmdCode", "partnerCode", "flowCode", "primaryValue", "netWgt", "qty", "qtyUnitAbbr", "fobvalue", "cifvalue", "classificationCode") if k in d})
print(sorted(j["data"][0].keys()))
h = json.load(open(os.path.join(ROOT, "data/raw/comtrade/T1.2_comtrade_reference_H2.json")))
print(type(h), list(h.keys())[:10] if isinstance(h, dict) else len(h))
res = h.get("results") if isinstance(h, dict) else h
print(len(res), res[:3])
for r in res:
    if r.get("id") in ("2710", "2809", "8905", "3004"):
        print(r)
p = json.load(open(os.path.join(ROOT, "data/raw/comtrade/t18_ref_partnerAreas.json")))
pr = p.get("results") if isinstance(p, dict) else p
for r in pr:
    if r.get("id") in (558, 566, 837, "558", "566", "837"):
        print(r)
x = json.load(open(os.path.join(ROOT, "data/raw/comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_X.json")))
for d in x["data"]:
    if d["partnerCode"] in (0, 837, 899, 839) or "unker" in str(d.get("partnerDesc")):
        print(d["partnerCode"], d["partnerDesc"], d["primaryValue"])
