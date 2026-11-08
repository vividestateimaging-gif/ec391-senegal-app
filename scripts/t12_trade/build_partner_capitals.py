#!/usr/bin/env python3
"""T1.2: capital city and coordinates for every BACI country (a superset of Senegal's partners).

Source of capitals and coordinates: World Bank API country list (api.worldbank.org/v2/country), saved as
data/raw/worldbank/T1.2_wb_country_metadata.json. This is the WDI API, which is on the approved list.
Countries in BACI that the World Bank list does not cover, or covers without a capital, are kept with
empty coordinates and flagged in the notes column, together with Senegal's trade with them, so the
gravity analyst can see whether the gap matters.

Usage: python3 -I build_partner_capitals.py REPO_ROOT
Output: data/clean/trade_partner_capitals.csv
"""
import json
import os
import sys

import pandas as pd

ROOT = sys.argv[1]
RAW = os.path.join(ROOT, "data", "raw")
CLEAN = os.path.join(ROOT, "data", "clean")

cc = pd.read_csv(os.path.join(RAW, "baci", "country_codes_V202601.csv"), dtype=str, keep_default_na=False)
cc["country_code"] = cc["country_code"].astype(int)
# BACI V202601 country_codes has 4 double-encoded names (e.g. 'CÃ´te d'Ivoire'). Repair them here, raw file untouched.
cc["country_name"] = cc["country_name"].map(
    lambda s: s.encode("latin-1").decode("utf-8") if ("Ã" in s or "Â" in s) else s)
wb = json.load(open(os.path.join(RAW, "worldbank", "T1.2_wb_country_metadata.json")))[1]
wbdf = pd.DataFrame([dict(iso3=r["id"], wb_name=r["name"], wb_region=r["region"]["value"].strip(),
                          capital=r["capitalCity"].strip(), longitude=r["longitude"], latitude=r["latitude"])
                     for r in wb])
wbdf = wbdf[wbdf["wb_region"] != "Aggregates"]
for c in ["latitude", "longitude"]:
    wbdf[c] = pd.to_numeric(wbdf[c].replace("", None), errors="coerce")

pyr = pd.read_csv(os.path.join(CLEAN, "trade_sen_partner_year.csv"))
sen_tot = pyr.groupby("partner_code").agg(sen_exports_2002_2024_kusd=("exports_kusd", "sum"),
                                          sen_imports_2002_2024_kusd=("imports_kusd", "sum"),
                                          first_year=("year", "min"), last_year=("year", "max")).reset_index()
grand = float(pyr["total_trade_kusd"].sum())

out = cc.rename(columns={"country_code": "baci_code", "country_name": "baci_name",
                         "country_iso2": "iso2", "country_iso3": "iso3"})
out = out.merge(wbdf, on="iso3", how="left")
out = out.merge(sen_tot, left_on="baci_code", right_on="partner_code", how="left").drop(columns=["partner_code"])
for c in ["sen_exports_2002_2024_kusd", "sen_imports_2002_2024_kusd"]:
    out[c] = out[c].fillna(0.0)
out["is_sen_partner"] = (out["sen_exports_2002_2024_kusd"] + out["sen_imports_2002_2024_kusd"]) > 0
out["share_of_sen_trade_2002_2024_pct"] = 100 * (out["sen_exports_2002_2024_kusd"] + out["sen_imports_2002_2024_kusd"]) / grand
out["coord_source"] = out["latitude"].notna().map({True: "World Bank API country list (capitalCity, latitude, longitude)", False: ""})


def note(r):
    if pd.isna(r["wb_name"]):
        return "No World Bank entry for this BACI ISO3 code. Coordinates missing, needs a cleared source."
    if pd.isna(r["latitude"]) or r["capital"] == "":
        return "World Bank entry has no capital or coordinates. Needs a cleared source."
    return ""


out["notes"] = out.apply(note, axis=1)

# ---------- cross-check against Natural Earth (public domain, NOT approved: check only) ----------
import io
import math
import struct
import zipfile

NE_ZIP = os.path.join(RAW, "naturalearth", "T1.2_ne_10m_populated_places_simple_v5.1.2.zip")


def read_dbf_bytes(b, enc="utf-8"):
    n = struct.unpack("<I", b[4:8])[0]
    hlen, rlen = struct.unpack("<HH", b[8:12])
    fields, pos = [], 32
    while b[pos] != 0x0D:
        d = b[pos:pos + 32]
        fields.append((d[:11].split(b"\x00")[0].decode(), d[16]))
        pos += 32
    rows = []
    for k in range(n):
        r = b[hlen + k * rlen: hlen + (k + 1) * rlen]
        if r[:1] == b"*":
            continue
        rec, p = {}, 1
        for name, flen in fields:
            rec[name] = r[p:p + flen].decode(enc, "replace").strip()
            p += flen
        rows.append(rec)
    return pd.DataFrame(rows)


def norm(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", str(s))
    return "".join(ch for ch in s if ch.isalnum() and not unicodedata.combining(ch)).lower()


def km(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371.0088 * math.asin(math.sqrt(a))


with zipfile.ZipFile(NE_ZIP) as z:
    ne = read_dbf_bytes(z.read("ne_10m_populated_places_simple.dbf"))
ne = ne[ne["featurecla"].isin(["Admin-0 capital", "Admin-0 capital alt", "Admin-0 region capital"])].copy()
ne["lat"] = ne["latitude"].astype(float)
ne["lon"] = ne["longitude"].astype(float)
NE_ALIAS = {"S19": "TWN", "PSE": "PSX"}  # BACI "Other Asia, nes" is mostly Taiwan. Natural Earth codes Palestine PSX.

cols_ne = []
for idx, r in out.iterrows():
    cand = ne[ne["adm0_a3"] == NE_ALIAS.get(r["iso3"], r["iso3"])]
    if cand.empty:
        cols_ne.append(("", None, None, None, "no Natural Earth capital to compare"))
        continue
    if pd.notna(r["latitude"]):
        d = cand.apply(lambda c: km(r["latitude"], r["longitude"], c["lat"], c["lon"]), axis=1)
        best = cand.loc[d.idxmin()]
        dist = float(d.min())
        same_name = cand[cand["name"].map(norm) == norm(r["capital"])]
        if dist > 50:
            flag = f"check: World Bank point is {dist:,.0f} km from the nearest Natural Earth capital ({best['name']})"
        elif len(same_name) and norm(best["name"]) != norm(r["capital"]):
            other = same_name.iloc[0]
            flag = (f"label differs: World Bank names {r['capital']} but its point is {dist:,.0f} km from {best['name']} "
                    f"and {km(r['latitude'], r['longitude'], other['lat'], other['lon']):,.0f} km from {other['name']}")
        else:
            flag = "ok (within 50 km)"
        cols_ne.append((best["name"], best["lat"], best["lon"], round(dist, 1), flag))
    else:
        prim = cand.sort_values(["adm0cap", "pop_max"], ascending=[False, False]).iloc[0]
        cols_ne.append((prim["name"], prim["lat"], prim["lon"], None,
                        "World Bank has no point. Natural Earth candidate shown, needs clearance before use"))
ne_df = pd.DataFrame(cols_ne, columns=["ne_capital_name", "ne_capital_lat", "ne_capital_lon", "wb_vs_ne_capital_km", "coord_check"],
                     index=out.index)
out = pd.concat([out, ne_df], axis=1)

out = out[["baci_code", "iso3", "iso2", "baci_name", "wb_name", "wb_region", "capital", "latitude", "longitude",
           "coord_source", "is_sen_partner", "first_year", "last_year", "sen_exports_2002_2024_kusd",
           "sen_imports_2002_2024_kusd", "share_of_sen_trade_2002_2024_pct", "notes",
           "coord_check", "wb_vs_ne_capital_km", "ne_capital_name", "ne_capital_lat", "ne_capital_lon"]]
out = out.sort_values("baci_code").reset_index(drop=True)
out.to_csv(os.path.join(CLEAN, "trade_partner_capitals.csv"), index=False)

gaps = out[(out["notes"] != "") & out["is_sen_partner"]]
print("BACI countries:", len(out), "| with coordinates:", int(out["latitude"].notna().sum()),
      "| Senegal partners:", int(out["is_sen_partner"].sum()),
      "| Senegal partners without coordinates:", len(gaps),
      "| their share of Senegal trade 2002-2024: %.3f%%" % gaps["share_of_sen_trade_2002_2024_pct"].sum())
print(gaps[["baci_code", "iso3", "baci_name", "share_of_sen_trade_2002_2024_pct", "notes", "ne_capital_name"]].to_string())
flag = out[out["is_sen_partner"] & out["coord_check"].str.startswith(("check", "label"))]
print("\nSenegal partners whose World Bank point needs a look (Natural Earth cross-check):")
print(flag[["iso3", "baci_name", "capital", "latitude", "longitude", "share_of_sen_trade_2002_2024_pct", "coord_check"]]
      .sort_values("share_of_sen_trade_2002_2024_pct", ascending=False).to_string())
