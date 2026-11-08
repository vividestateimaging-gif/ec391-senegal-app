#!/usr/bin/env python3
"""T1.2 step 2: build the clean trade files from the per-year aggregates written by baci_extract_years.py.

Usage: python3 -I baci_build_clean.py ZIP INTERDIR REPO_ROOT

Reads country_codes_V202601.csv and product_codes_HS02_V202601.csv from the BACI zip (and saves copies of
those small files plus the readme into data/raw/baci/ if they are not there yet).

Writes into REPO_ROOT/data/clean/ (all values in thousand current US dollars, as in BACI):
  trade_world_hs2.parquet               every exporter x HS2 x year, plus world totals (exporter_iso3 = WLD)
  trade_world_hs2_world_totals.csv      the world rows only
  trade_world_hs4.parquet               SEN and every country in config/peers.json x HS4 x year, plus world totals
  trade_world_hs4_world_totals.csv      the world rows only
  trade_sen_hs6.parquet                 Senegal exports and imports by HS6 x partner x year (raw BACI rows)
  trade_bilateral_totals.parquet        every exporter x importer x year total (for partner concentration of any country)
  trade_peers_totals.csv                every country: total exports and imports by year
  trade_sen_partner_year.csv            Senegal exports and imports by partner and year
"""
import glob
import json
import os
import sys
import zipfile

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

VERSION = "V202601"
ZIP, INTER, ROOT = sys.argv[1], sys.argv[2], sys.argv[3]
CLEAN = os.path.join(ROOT, "data", "clean")
RAWB = os.path.join(ROOT, "data", "raw", "baci")
os.makedirs(CLEAN, exist_ok=True)

# ---------- code lists from the zip ----------
with zipfile.ZipFile(ZIP) as zf:
    names = zf.namelist()
    small = [n for n in names if not n.startswith("BACI_")]
    for n in small:
        dest = os.path.join(RAWB, os.path.basename(n))
        if not os.path.exists(dest):
            with zf.open(n) as src, open(dest, "wb") as out:
                out.write(src.read())
    with zf.open(f"country_codes_{VERSION}.csv") as fh:
        cc = pd.read_csv(fh, dtype=str, keep_default_na=False)
cc["country_code"] = cc["country_code"].astype(int)


def fix_mojibake(s):
    """BACI V202601 country_codes has 4 double-encoded names (e.g. 'CÃ´te d'Ivoire'). Repair them in clean files only."""
    if "Ã" in s or "Â" in s:
        try:
            return s.encode("latin-1").decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            return s
    return s


cc["country_name"] = cc["country_name"].map(fix_mojibake)
code2iso = dict(zip(cc["country_code"], cc["country_iso3"]))
code2name = dict(zip(cc["country_code"], cc["country_name"]))
SEN = int(cc.loc[cc["country_iso3"] == "SEN", "country_code"].iloc[0])

peers = json.load(open(os.path.join(ROOT, "config", "peers.json")))
focus_iso = sorted(peers["countries"].keys())
iso2code = {}
for iso in focus_iso:
    hit = cc.loc[cc["country_iso3"] == iso, "country_code"]
    if len(hit) != 1:
        raise SystemExit(f"{iso} does not map to exactly one BACI code: {hit.tolist()}")
    iso2code[iso] = int(hit.iloc[0])
focus_codes = set(iso2code.values())


def years_available():
    ys = sorted(int(os.path.basename(p)[6:10]) for p in glob.glob(os.path.join(INTER, "stats_*.json")))
    return ys


YEARS = years_available()
print("years:", YEARS[0], "to", YEARS[-1], "n =", len(YEARS))


def load(prefix):
    parts = []
    for y in YEARS:
        d = pd.read_parquet(os.path.join(INTER, f"{prefix}_{y}.parquet"))
        d.insert(0, "year", y)
        parts.append(d)
    return pd.concat(parts, ignore_index=True)


def write_parquet(df, name):
    path = os.path.join(CLEAN, name)
    pq.write_table(pa.Table.from_pandas(df, preserve_index=False), path, compression="zstd")
    return path


def label(df, code_col, prefix):
    df.insert(df.columns.get_loc(code_col) + 1, f"{prefix}_iso3", df[code_col].map(code2iso))
    df.insert(df.columns.get_loc(code_col) + 2, f"{prefix}_name", df[code_col].map(code2name))
    if df[f"{prefix}_iso3"].isna().any():
        raise SystemExit(f"unmapped {code_col}: {sorted(df.loc[df[prefix + '_iso3'].isna(), code_col].unique())}")
    return df


summary = {}

# ---------- HS4 and HS2 exports ----------
hs4 = load("exp_hs4").rename(columns={"i": "exporter_code", "v_kusd": "export_value_kusd"})
hs4["hs4"] = hs4["hs4"].astype(int).map(lambda x: f"{x:04d}")
hs4["hs2"] = hs4["hs4"].str[:2]

hs2 = hs4.groupby(["year", "exporter_code", "hs2"], as_index=False)[["export_value_kusd", "n_lines"]].sum()
hs2 = label(hs2, "exporter_code", "exporter")
hs2["is_world_total"] = False
w2 = hs2.groupby(["year", "hs2"], as_index=False)[["export_value_kusd", "n_lines"]].sum()
w2["exporter_code"] = pd.NA
w2["exporter_iso3"] = "WLD"
w2["exporter_name"] = "World (sum of all BACI exporters)"
w2["is_world_total"] = True
cols2 = ["year", "exporter_code", "exporter_iso3", "exporter_name", "hs2", "export_value_kusd", "n_lines", "is_world_total"]
hs2_all = pd.concat([hs2[cols2], w2[cols2]], ignore_index=True)
hs2_all["exporter_code"] = hs2_all["exporter_code"].astype("Int32")
hs2_all = hs2_all.sort_values(["year", "is_world_total", "exporter_iso3", "hs2"]).reset_index(drop=True)
write_parquet(hs2_all, "trade_world_hs2.parquet")
w2[["year", "hs2", "export_value_kusd", "n_lines"]].sort_values(["year", "hs2"]).to_csv(
    os.path.join(CLEAN, "trade_world_hs2_world_totals.csv"), index=False)
summary["trade_world_hs2.parquet"] = len(hs2_all)
summary["trade_world_hs2_world_totals.csv"] = len(w2)

f4 = hs4[hs4["exporter_code"].isin(focus_codes)].copy()
f4 = label(f4, "exporter_code", "exporter")
f4["is_world_total"] = False
w4 = hs4.groupby(["year", "hs4", "hs2"], as_index=False)[["export_value_kusd", "n_lines"]].sum()
w4["exporter_code"] = pd.NA
w4["exporter_iso3"] = "WLD"
w4["exporter_name"] = "World (sum of all BACI exporters)"
w4["is_world_total"] = True
cols4 = ["year", "exporter_code", "exporter_iso3", "exporter_name", "hs2", "hs4", "export_value_kusd", "n_lines", "is_world_total"]
hs4_out = pd.concat([f4[cols4], w4[cols4]], ignore_index=True)
hs4_out["exporter_code"] = hs4_out["exporter_code"].astype("Int32")
hs4_out = hs4_out.sort_values(["year", "is_world_total", "exporter_iso3", "hs4"]).reset_index(drop=True)
write_parquet(hs4_out, "trade_world_hs4.parquet")
w4[["year", "hs2", "hs4", "export_value_kusd", "n_lines"]].sort_values(["year", "hs4"]).to_csv(
    os.path.join(CLEAN, "trade_world_hs4_world_totals.csv"), index=False)
summary["trade_world_hs4.parquet"] = len(hs4_out)
summary["trade_world_hs4_world_totals.csv"] = len(w4)
missing_focus = sorted(set(focus_iso) - set(f4["exporter_iso3"].unique()))
summary["focus_countries_missing_in_hs4"] = missing_focus

# ---------- bilateral totals and country totals ----------
bil = load("bilat").rename(columns={"i": "exporter_code", "j": "importer_code", "v_kusd": "value_kusd"})
bil = label(bil, "exporter_code", "exporter")
bil = label(bil, "importer_code", "importer")
bil = bil.sort_values(["year", "exporter_iso3", "importer_iso3"]).reset_index(drop=True)
write_parquet(bil, "trade_bilateral_totals.parquet")
summary["trade_bilateral_totals.parquet"] = len(bil)

ex = bil.groupby(["year", "exporter_code"]).agg(exports_kusd=("value_kusd", "sum"), n_export_partners=("importer_code", "nunique"))
im = bil.groupby(["year", "importer_code"]).agg(imports_kusd=("value_kusd", "sum"), n_import_partners=("exporter_code", "nunique"))
ex.index.names = ["year", "country_code"]
im.index.names = ["year", "country_code"]
tot = ex.join(im, how="outer").reset_index()
tot = label(tot, "country_code", "country")
for c in ["exports_kusd", "imports_kusd"]:
    tot[c] = tot[c].fillna(0.0)
for c in ["n_export_partners", "n_import_partners"]:
    tot[c] = tot[c].fillna(0).astype(int)
tot["in_peers_json"] = tot["country_iso3"].isin(focus_iso)
tot = tot.sort_values(["year", "country_iso3"]).reset_index(drop=True)
tot.to_csv(os.path.join(CLEAN, "trade_peers_totals.csv"), index=False)
summary["trade_peers_totals.csv"] = len(tot)

# ---------- Senegal HS6 by partner ----------
sen = load("sen").drop(columns=["t"])
x = sen[sen["i"] == SEN].rename(columns={"j": "partner_code"})
x.insert(1, "flow", "export")
m = sen[sen["j"] == SEN].rename(columns={"i": "partner_code"})
m.insert(1, "flow", "import")
cols = ["year", "flow", "partner_code", "k", "v", "q"]
s6 = pd.concat([x[cols], m[cols]], ignore_index=True)
s6 = label(s6, "partner_code", "partner")
s6["hs6"] = s6["k"].astype(int).map(lambda v: f"{v:06d}")
s6["hs4"] = s6["hs6"].str[:4]
s6["hs2"] = s6["hs6"].str[:2]
s6 = s6.rename(columns={"v": "value_kusd", "q": "quantity_tonnes"}).drop(columns=["k"])
s6 = s6[["year", "flow", "partner_code", "partner_iso3", "partner_name", "hs2", "hs4", "hs6", "value_kusd", "quantity_tonnes"]]
s6 = s6.sort_values(["year", "flow", "partner_iso3", "hs6"]).reset_index(drop=True)
write_parquet(s6, "trade_sen_hs6.parquet")
summary["trade_sen_hs6.parquet"] = len(s6)

pyr = s6.pivot_table(index=["year", "partner_code", "partner_iso3", "partner_name"], columns="flow",
                     values="value_kusd", aggfunc="sum", fill_value=0.0).reset_index()
pyr.columns.name = None
pyr = pyr.rename(columns={"export": "exports_kusd", "import": "imports_kusd"})
for c in ["exports_kusd", "imports_kusd"]:
    if c not in pyr:
        pyr[c] = 0.0
pyr["total_trade_kusd"] = pyr["exports_kusd"] + pyr["imports_kusd"]
pyr = pyr.sort_values(["year", "total_trade_kusd"], ascending=[True, False]).reset_index(drop=True)
pyr.to_csv(os.path.join(CLEAN, "trade_sen_partner_year.csv"), index=False)
summary["trade_sen_partner_year.csv"] = len(pyr)

# ---------- cross-checks between the files ----------
chk = {}
st = {y: json.load(open(os.path.join(INTER, f"stats_{y}.json"))) for y in YEARS}
for y in YEARS:
    raw_total = st[y]["v_total_kusd"]
    a = hs2_all[(hs2_all.year == y) & hs2_all.is_world_total].export_value_kusd.sum()
    b = bil[bil.year == y].value_kusd.sum()
    c = tot[tot.year == y].exports_kusd.sum()
    d = tot[tot.year == y].imports_kusd.sum()
    sx = s6[(s6.year == y) & (s6.flow == "export")].value_kusd.sum()
    sx2 = tot[(tot.year == y) & (tot.country_iso3 == "SEN")].exports_kusd.sum()
    sm = s6[(s6.year == y) & (s6.flow == "import")].value_kusd.sum()
    sm2 = tot[(tot.year == y) & (tot.country_iso3 == "SEN")].imports_kusd.sum()
    w4t = hs4_out[(hs4_out.year == y) & hs4_out.is_world_total].export_value_kusd.sum()
    ok = all(abs(v - raw_total) <= 1e-6 * raw_total for v in (a, b, c, d, w4t)) and abs(sx - sx2) < 1e-3 and abs(sm - sm2) < 1e-3
    chk[y] = dict(raw_total_kusd=raw_total, ok=bool(ok))
    if not ok:
        raise SystemExit(f"cross-check failed for {y}: {raw_total} {a} {b} {c} {d} {w4t} {sx} {sx2} {sm} {sm2}")
summary["cross_checks"] = "all years pass: world HS2, world HS4, bilateral, exports and imports totals equal the raw BACI total, and Senegal HS6 sums equal Senegal totals"
json.dump(summary, open(os.path.join(INTER, "build_summary.json"), "w"), indent=1, default=str)
print(json.dumps(summary, indent=1, default=str))
