#!/usr/bin/env python3
"""T1.2 checks: Comtrade preview tidy file, BACI vs WDI totals, and Senegal fuels (HS 27).

Usage: python3 -I sen_checks.py REPO_ROOT
Outputs in data/clean/:
  trade_sen_comtrade_preview.csv   every record from the saved keyless Comtrade preview calls (US dollars)
  trade_sen_baci_vs_wdi.csv        BACI goods exports and imports vs WDI (BoP and WTO-based) and Comtrade, by year
  trade_sen_fuels_hs27.csv         Senegal fuel exports (HS 27) by year and product, BACI 2002-2024 plus Comtrade 2023-2025
"""
import glob
import json
import os
import sys

import pandas as pd

ROOT = sys.argv[1]
RAW = os.path.join(ROOT, "data", "raw")
CLEAN = os.path.join(ROOT, "data", "clean")

# ---------- 1. Comtrade preview (Senegal as reporter) ----------
recs = []
for f in sorted(glob.glob(os.path.join(RAW, "comtrade", "T1.2_comtrade_preview_SEN_*.json"))):
    d = json.load(open(f))
    if d.get("error"):
        raise SystemExit(f"{f} holds an error response: {d['error']}")
    for r in d["data"]:
        recs.append(dict(source_file=os.path.basename(f), year=int(r["period"]), reporter_iso3=r["reporterISO"],
                         flow=r["flowDesc"].lower(), partner=r["partnerDesc"].strip(), partner_iso3=(r["partnerISO"] or "").strip(),
                         classification=r["classificationCode"],
                         cmd_code=r["cmdCode"], cmd_desc=r["cmdDesc"], aggr_level=r["aggrLevel"],
                         value_usd=r["primaryValue"], fob_value_usd=r["fobvalue"], cif_value_usd=r["cifvalue"],
                         net_weight_kg=r["netWgt"], is_reported=r["isReported"], is_aggregate=r["isAggregate"]))
ct = pd.DataFrame(recs).drop_duplicates(subset=["year", "flow", "cmd_code", "partner"]).sort_values(
    ["year", "flow", "cmd_code"]).reset_index(drop=True)
ct.to_csv(os.path.join(CLEAN, "trade_sen_comtrade_preview.csv"), index=False)

# ---------- 2. BACI vs WDI (and Comtrade) ----------
tot = pd.read_csv(os.path.join(CLEAN, "trade_peers_totals.csv"))
countries = ["SEN", "CIV", "GHA", "MLI", "WLD"]
b = tot[tot["country_iso3"].isin(countries)][["year", "country_iso3", "exports_kusd", "imports_kusd"]].copy()
# World row: the sum over all BACI exporters (world exports equal world imports in BACI by construction).
wt = tot.groupby("year", as_index=False)["exports_kusd"].sum()
wt["imports_kusd"] = wt["exports_kusd"]
wt["country_iso3"] = "WLD"
b = pd.concat([b, wt[["year", "country_iso3", "exports_kusd", "imports_kusd"]]], ignore_index=True)
b["baci_exports_usd"] = b.pop("exports_kusd") * 1000
b["baci_imports_usd"] = b.pop("imports_kusd") * 1000

wdi = {}
for ind, col in [("BX.GSR.MRCH.CD", "wdi_bop_goods_exports_usd"), ("BM.GSR.MRCH.CD", "wdi_bop_goods_imports_usd"),
                 ("TX.VAL.MRCH.CD.WT", "wdi_wto_merch_exports_usd"), ("TM.VAL.MRCH.CD.WT", "wdi_wto_merch_imports_usd")]:
    js = json.load(open(os.path.join(RAW, "worldbank", f"T1.2_wdi_{ind}_2002-2025.json")))
    rows = [(r["countryiso3code"], int(r["date"]), r["value"]) for r in js[1] if r["countryiso3code"] in countries]
    wdi[col] = pd.DataFrame(rows, columns=["country_iso3", "year", col])
cmp_ = None
for col, frame in wdi.items():
    cmp_ = frame if cmp_ is None else cmp_.merge(frame, on=["country_iso3", "year"], how="outer")
cmp_ = cmp_.merge(b, on=["country_iso3", "year"], how="left")
ctt = ct[(ct["cmd_code"] == "TOTAL") & (ct["partner"] == "World")].pivot_table(index="year", columns="flow", values="value_usd")
ctt = ctt.rename(columns={"export": "comtrade_reported_exports_usd", "import": "comtrade_reported_imports_usd"}).reset_index()
ctt["country_iso3"] = "SEN"
cmp_ = cmp_.merge(ctt, on=["country_iso3", "year"], how="left")


def gap(a, b_):
    return (100 * (cmp_[a] / cmp_[b_] - 1)).round(2)


cmp_["gap_exports_vs_bop_pct"] = gap("baci_exports_usd", "wdi_bop_goods_exports_usd")
cmp_["gap_imports_vs_bop_pct"] = gap("baci_imports_usd", "wdi_bop_goods_imports_usd")
cmp_["gap_exports_vs_wto_pct"] = gap("baci_exports_usd", "wdi_wto_merch_exports_usd")
cmp_["gap_imports_vs_wto_pct"] = gap("baci_imports_usd", "wdi_wto_merch_imports_usd")
cmp_["gap_exports_vs_comtrade_pct"] = gap("baci_exports_usd", "comtrade_reported_exports_usd")
cmp_["gap_imports_vs_comtrade_pct"] = gap("baci_imports_usd", "comtrade_reported_imports_usd")
cmp_ = cmp_.sort_values(["country_iso3", "year"]).reset_index(drop=True)
cmp_.to_csv(os.path.join(CLEAN, "trade_sen_baci_vs_wdi.csv"), index=False)

# ---------- 3. Senegal fuels (HS 27) ----------
s6 = pd.read_parquet(os.path.join(CLEAN, "trade_sen_hs6.parquet"))
x = s6[s6["flow"] == "export"]
tx = x.groupby("year")["value_kusd"].sum()
ref = json.load(open(os.path.join(RAW, "comtrade", "T1.2_comtrade_reference_H2.json")))["results"]
names = {r["id"]: r["text"].split(" - ", 1)[-1] for r in ref}
rows = []
x27 = x[x["hs2"] == "27"]
for y in sorted(x["year"].unique()):
    xy = x27[x27["year"] == y]
    parts = {"27": xy, "2709": xy[xy["hs4"] == "2709"], "2710": xy[xy["hs4"] == "2710"], "2711": xy[xy["hs4"] == "2711"],
             "27 other": xy[~xy["hs4"].isin(["2709", "2710", "2711"])]}
    for code, d in parts.items():
        rows.append(dict(source="CEPII BACI HS02 V202601 (mirror-reconciled, FOB)", year=int(y), hs_code=code,
                         hs_name=names.get(code, "Chapter 27 except 2709, 2710 and 2711"),
                         partner="World", value_usd=float(d["value_kusd"].sum()) * 1000,
                         quantity_tonnes=float(d["quantity_tonnes"].sum()),
                         quantity_rows_missing=int(d["quantity_tonnes"].isna().sum()),
                         share_of_total_exports_pct=round(100 * float(d["value_kusd"].sum()) / float(tx.loc[y]), 3)))
for y in (2023, 2024):
    d = x27[(x27["year"] == y) & (x27["hs4"] == "2709")].groupby(["partner_iso3", "partner_name"]).agg(
        v=("value_kusd", "sum"), q=("quantity_tonnes", "sum")).reset_index().sort_values("v", ascending=False)
    for _, r in d.iterrows():
        rows.append(dict(source="CEPII BACI HS02 V202601 (mirror-reconciled, FOB)", year=y, hs_code="2709",
                         hs_name=names["2709"], partner=f"{r.partner_iso3} {r.partner_name}", value_usd=r.v * 1000,
                         quantity_tonnes=r.q, quantity_rows_missing=None,
                         share_of_total_exports_pct=round(100 * r.v / float(tx.loc[y]), 3)))
ctx = ct[(ct["flow"] == "export") & (ct["partner"] == "World")]
ctot = ctx[ctx["cmd_code"] == "TOTAL"].set_index("year")["value_usd"]
for _, r in ctx[ctx["cmd_code"].isin(["27", "2709", "2710", "2711"])].iterrows():
    rows.append(dict(source=f"UN Comtrade public preview, Senegal as reporter ({r.classification})", year=int(r.year),
                     hs_code=r.cmd_code, hs_name=r.cmd_desc, partner="World", value_usd=r.value_usd,
                     quantity_tonnes=(r.net_weight_kg / 1000) if r.net_weight_kg else None, quantity_rows_missing=None,
                     share_of_total_exports_pct=round(100 * r.value_usd / ctot.loc[r.year], 3) if r.year in ctot.index else None))
fu = pd.DataFrame(rows)
fu.to_csv(os.path.join(CLEAN, "trade_sen_fuels_hs27.csv"), index=False)

# ---------- 4. Where the 2024 gap sits: BACI vs Senegal's own customs figures (Comtrade), by HS2 and by partner ----------
dec = []
for flow in ("export", "import"):
    bs = s6[(s6["year"] == 2024) & (s6["flow"] == flow)]
    by_hs2 = bs.groupby("hs2")["value_kusd"].sum() * 1000
    c2 = ct[(ct["year"] == 2024) & (ct["flow"] == flow) & (ct["aggr_level"] == 2) & (ct["partner"] == "World")]
    c2 = c2.set_index("cmd_code")["value_usd"]
    for code in sorted(set(by_hs2.index) | set(c2.index)):
        dec.append(dict(dimension="hs2", flow=flow, code=code, name=names.get(code, ""),
                        baci_usd=float(by_hs2.get(code, 0.0)), senegal_reported_usd=float(c2.get(code, 0.0))))
    by_p = bs.groupby(["partner_iso3", "partner_name"])["value_kusd"].sum() * 1000
    cp = ct[(ct["year"] == 2024) & (ct["flow"] == flow) & (ct["cmd_code"] == "TOTAL") & (ct["partner"] != "World")]
    cp_iso = dict(zip(cp["partner_iso3"], cp["value_usd"]))
    cp_name = dict(zip(cp["partner_iso3"], cp["partner"]))
    seen = set()
    for (iso, nm), v in by_p.items():
        dec.append(dict(dimension="partner", flow=flow, code=iso, name=nm, baci_usd=float(v),
                        senegal_reported_usd=float(cp_iso.get(iso, 0.0))))
        seen.add(iso)
    for iso, v in cp_iso.items():
        if iso not in seen:
            dec.append(dict(dimension="partner", flow=flow, code=iso, name=cp_name[iso], baci_usd=0.0,
                            senegal_reported_usd=float(v)))
dec = pd.DataFrame(dec)
dec["gap_usd"] = dec["baci_usd"] - dec["senegal_reported_usd"]
dec = dec.sort_values(["dimension", "flow", "gap_usd"], ascending=[True, True, False]).reset_index(drop=True)
dec.to_csv(os.path.join(CLEAN, "trade_sen_gap_2024_by_hs2_partner.csv"), index=False)

pd.set_option("display.width", 250)
print(cmp_[cmp_.country_iso3 == "SEN"][["year", "baci_exports_usd", "wdi_bop_goods_exports_usd", "gap_exports_vs_bop_pct",
                                        "wdi_wto_merch_exports_usd", "gap_exports_vs_wto_pct", "baci_imports_usd",
                                        "wdi_bop_goods_imports_usd", "gap_imports_vs_bop_pct", "gap_imports_vs_wto_pct",
                                        "gap_exports_vs_comtrade_pct", "gap_imports_vs_comtrade_pct"]].to_string())
for c in ["CIV", "GHA", "MLI"]:
    d = cmp_[cmp_.country_iso3 == c]
    print(c, "median gap exports vs BoP %.1f%%, imports vs BoP %.1f%%" % (d.gap_exports_vs_bop_pct.median(), d.gap_imports_vs_bop_pct.median()))
print(fu[fu.partner == "World"].to_string())
