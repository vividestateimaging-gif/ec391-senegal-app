"""Shared helpers for the T5.1 round-3 independent re-derivation. Reads only data/raw (plus regions.csv for the
SSA list cross-check) and charts/*.json. Writes only under reviews/."""
import os, json, glob, math, re
import numpy as np
import pandas as pd

ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
OUT = os.path.join(ROOT, "reviews/wave5/scratch/r3_out")
os.makedirs(OUT, exist_ok=True)


# ---------------------------------------------------------------- raw readers
def wdi_path(code, base="data/raw/wdi"):
    fs = [f for f in glob.glob(os.path.join(ROOT, base, code, "API_*.csv"))]
    if not fs:
        raise FileNotFoundError(code)
    return fs[0]


def wdi(code, base="data/raw/wdi"):
    """Long frame iso3, name, year, value from a WDI bulk CSV (API_<code>_DS*.csv)."""
    f = wdi_path(code, base)
    df = pd.read_csv(f, skiprows=4, keep_default_na=False, na_values=[""], dtype={"Country Code": str})
    years = [c for c in df.columns if str(c).strip().isdigit()]
    long = df.melt(id_vars=["Country Name", "Country Code"], value_vars=years, var_name="year", value_name="value")
    long = long.rename(columns={"Country Name": "name", "Country Code": "iso3"})
    long["year"] = long["year"].astype(int)
    long = long[pd.to_numeric(long["value"], errors="coerce").notna()].copy()
    long["value"] = long["value"].astype(float)
    return long


def wdi_wide(code, base="data/raw/wdi"):
    return wdi(code, base).pivot(index="iso3", columns="year", values="value")


def wb_api_json(path):
    """World Bank API v2 JSON (country/indicator) -> long frame iso3, year, value."""
    j = json.load(open(os.path.join(ROOT, path)))
    rows = []
    pages = j if isinstance(j, list) else [j]
    # file may be [meta, data] or a list of pages
    data = []
    if isinstance(j, list) and len(j) == 2 and isinstance(j[1], list):
        data = j[1]
    elif isinstance(j, list):
        for p in j:
            if isinstance(p, list) and len(p) == 2 and isinstance(p[1], list):
                data += p[1]
            elif isinstance(p, dict) and "countryiso3code" in p:
                data.append(p)
    elif isinstance(j, dict):
        for k in ("data", "rows"):
            if k in j:
                data = j[k]
    i2 = None
    for d in data:
        v = d.get("value")
        if v is None:
            continue
        iso = d.get("countryiso3code")
        if not iso:
            # some WB API rows leave countryiso3code blank (COD, SRB, TWN, YEM); map the ISO2 id via metadata
            if i2 is None:
                mm = meta()
                i2 = dict(zip(mm.iso2, mm.iso3))
                i2.update({"TW": "TWN"})
            cid = (d.get("country") or {}).get("id")
            iso = i2.get(cid, cid)
        rows.append({"iso3": iso, "name": (d.get("country") or {}).get("value"), "year": int(d["date"]), "value": float(v)})
    return pd.DataFrame(rows)


def meta():
    j = json.load(open(os.path.join(ROOT, "data/raw/wdi/country_metadata.json")))
    rows = []
    for r in j[1]:
        rows.append({"iso3": r["id"], "iso2": r["iso2Code"], "name": r["name"], "region": r["region"]["id"],
                     "region_name": r["region"]["value"].strip(), "income": r["incomeLevel"]["id"],
                     "capital": r["capitalCity"], "lat": r["latitude"], "lon": r["longitude"]})
    df = pd.DataFrame(rows)
    df["is_agg"] = df["region_name"].eq("Aggregates")
    return df


_META = None


def economies():
    global _META
    if _META is None:
        _META = meta()
    return set(_META.loc[~_META.is_agg, "iso3"])


def ssa():
    global _META
    if _META is None:
        _META = meta()
    return set(_META.loc[(~_META.is_agg) & (_META.region == "SSF"), "iso3"])


def regions_clean():
    return pd.read_csv(os.path.join(ROOT, "data/clean/regions.csv"), keep_default_na=False, dtype=str)


def read_xlsx_any(path):
    """Minimal xlsx reader that also handles 'strict' OOXML (which openpyxl cannot read). Returns {sheet: DataFrame grid}."""
    import zipfile
    import defusedxml.ElementTree as ET
    z = zipfile.ZipFile(os.path.join(ROOT, path))
    names = z.namelist()
    def ns_of(tag):
        return tag.split("}")[0] + "}" if tag.startswith("{") else ""
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    N = ns_of(wb.tag)
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    rmap = {}
    for r in rels:
        rmap[r.attrib["Id"]] = r.attrib["Target"]
    ss = []
    if "xl/sharedStrings.xml" in names:
        sroot = ET.fromstring(z.read("xl/sharedStrings.xml"))
        SN = ns_of(sroot.tag)
        for si in sroot.findall(SN + "si"):
            ss.append("".join(t.text or "" for t in si.iter(SN + "t")))
    out = {}
    sheets = wb.find(N + "sheets")
    for sh in sheets:
        rid = [v for k, v in sh.attrib.items() if k.endswith("}id")][0]
        tgt = rmap[rid]
        tgt = tgt.lstrip("/")
        if not tgt.startswith("xl/"):
            tgt = "xl/" + tgt
        root = ET.fromstring(z.read(tgt))
        SN = ns_of(root.tag)
        cells = {}
        maxr = maxc = 0
        for c in root.iter(SN + "c"):
            ref = c.attrib.get("r")
            col = "".join(ch for ch in ref if ch.isalpha())
            row = int("".join(ch for ch in ref if ch.isdigit()))
            ci = 0
            for ch in col:
                ci = ci * 26 + (ord(ch) - 64)
            t = c.attrib.get("t")
            v = c.find(SN + "v")
            val = None
            if t == "s" and v is not None:
                val = ss[int(v.text)]
            elif t == "inlineStr":
                val = "".join(x.text or "" for x in c.iter(SN + "t"))
            elif v is not None:
                try:
                    val = float(v.text)
                except Exception:
                    val = v.text
            cells[(row, ci)] = val
            maxr, maxc = max(maxr, row), max(maxc, ci)
        grid = [[cells.get((r, cc)) for cc in range(1, maxc + 1)] for r in range(1, maxr + 1)]
        out[sh.attrib["name"]] = pd.DataFrame(grid)
    return out


# ---------------------------------------------------------------- ranking
def rank_of(values, iso, higher_better=True, universe=None):
    """values: dict iso->value. Rank = 1 + number strictly better. Returns (rank, N)."""
    vals = {}
    for k, v in values.items():
        if v is None:
            continue
        try:
            fv = float(v)
        except Exception:
            continue
        if math.isnan(fv):
            continue
        if universe is not None and k not in universe:
            continue
        vals[k] = fv
    if iso not in vals:
        return None, len(vals)
    v = vals[iso]
    if higher_better:
        better = sum(1 for x in vals.values() if x > v)
    else:
        better = sum(1 for x in vals.values() if x < v)
    return better + 1, len(vals)


def latest_in_window(df_long, year, window=5, universe=None):
    """dict iso -> (value, year) using latest non-missing value in [year-window+1, year]."""
    d = df_long[(df_long.year <= year) & (df_long.year > year - window)]
    if universe is not None:
        d = d[d.iso3.isin(universe)]
    d = d.sort_values("year").groupby("iso3").last()
    return {k: (r.value, int(r.year)) for k, r in d.iterrows()}


# ---------------------------------------------------------------- charts
def chart(cid):
    return json.load(open(os.path.join(ROOT, "charts", cid + ".json")))


def series(c, key):
    """Find series by iso3 or name; returns dict x->y."""
    for s in c["data"]["series"]:
        if s.get("iso3") == key or s.get("name") == key:
            return dict(zip(s["x"], s["y"]))
    raise KeyError(key)


def series_list(c):
    return [(s.get("name"), s.get("iso3")) for s in c["data"]["series"]]


def decimals_of(x):
    if x is None:
        return 0
    if isinstance(x, int):
        return 0
    s = repr(float(x))
    if "e" in s:
        return 6
    if "." in s:
        d = s.split(".")[1].rstrip("0")
        return len(d)
    return 0


def close(shown, derived, dec=None, tol=None):
    if shown is None and derived is None:
        return True
    if shown is None or derived is None:
        return False
    try:
        if isinstance(derived, float) and math.isnan(derived):
            return shown is None
    except Exception:
        pass
    if dec is None:
        dec = decimals_of(shown)
    if tol is None:
        tol = 0.5 * 10 ** (-dec) + 1e-9 + abs(float(shown)) * 1e-12
    return abs(float(shown) - float(derived)) <= tol


# ---------------------------------------------------------------- results
class Results:
    def __init__(self, section):
        self.section = section
        self.rows = []

    def add(self, where, item, shown, derived, raw, status, note="", points=1):
        self.rows.append({"section": self.section, "where": where, "item": item, "shown": shown, "derived": derived,
                          "raw_file": raw, "status": status, "note": note, "points": points})

    def num(self, where, item, shown, derived, raw, dec=None, tol=None, note=""):
        ok = close(shown, derived, dec, tol)
        dshow = derived
        if isinstance(derived, float):
            dshow = round(derived, 6)
        self.add(where, item, shown, dshow, raw, "match" if ok else "MISMATCH", note)
        return ok

    def rank(self, where, item, shown_r, shown_n, der_r, der_n, raw, note=""):
        ok = (shown_r == der_r) and (shown_n == der_n)
        self.add(where, item, f"{shown_r} of {shown_n}", f"{der_r} of {der_n}", raw, "match" if ok else "MISMATCH", note)
        return ok

    def ser(self, where, item, shown_dict, derived_dict, raw, dec=None, tol=None, note="", keys=None):
        """Compare all points of a series. Missing derived points count as mismatches."""
        ks = keys if keys is not None else list(shown_dict.keys())
        bad = []
        n = 0
        for k in ks:
            sv = shown_dict.get(k)
            dv = derived_dict.get(k)
            if sv is None and (dv is None or (isinstance(dv, float) and math.isnan(dv))):
                continue
            n += 1
            if not close(sv, dv, dec, tol):
                bad.append((k, sv, None if dv is None else round(float(dv), 4)))
        status = "match" if not bad else "MISMATCH"
        extra = f"{n - len(bad)}/{n} points match"
        if bad:
            extra += "; first diffs: " + "; ".join(f"{k}: shown {a} vs {b}" for k, a, b in bad[:6])
        self.add(where, item, f"series n={n}", f"{n - len(bad)}/{n} equal", raw, status, (note + " " + extra).strip(), points=n)
        return not bad

    def save(self):
        df = pd.DataFrame(self.rows)
        df.to_csv(os.path.join(OUT, f"results_{self.section}.csv"), index=False)
        c = df.status.value_counts().to_dict() if len(df) else {}
        print(f"[{self.section}] rows={len(df)} points={int(df.points.sum()) if len(df) else 0} {c}")
        bad = df[df.status != "match"]
        if len(bad):
            with pd.option_context("display.width", 250, "display.max_colwidth", 200, "display.max_rows", 500):
                print(bad[["where", "item", "shown", "derived", "status", "note"]].to_string())
        return df
