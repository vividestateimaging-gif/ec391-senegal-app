"""T5.1 r4 verifier library: independent loaders for raw files + rank helpers + result log.
Reads only data/raw (and data/clean where no raw exists, flagged). Writes only under reviews/."""
import json, glob, os, csv, math, re
import pandas as pd
import numpy as np

ROOT = os.getcwd()
SCR = os.path.join(ROOT, "reviews/wave5/scratch")

# ---------- WDI raw ----------
def wdi(ind, folder="data/raw/wdi"):
    fs = glob.glob(os.path.join(ROOT, folder, ind, "API_*.csv"))
    if not fs:
        raise FileNotFoundError(ind)
    df = pd.read_csv(fs[0], skiprows=4, keep_default_na=False, na_values=[""])
    df = df.rename(columns={"Country Code": "iso3", "Country Name": "country"})
    yrs = [c for c in df.columns if re.fullmatch(r"\d{4}", str(c))]
    long = df.melt(id_vars=["iso3", "country"], value_vars=yrs, var_name="year", value_name="value")
    long["year"] = long.year.astype(int)
    long["value"] = pd.to_numeric(long.value, errors="coerce")
    return long.dropna(subset=["value"]), os.path.relpath(fs[0], ROOT)

def wdi_wide(ind, folder="data/raw/wdi"):
    l, f = wdi(ind, folder)
    return l.pivot(index="iso3", columns="year", values="value"), f

# ---------- country metadata (own derivation from raw JSON) ----------
_meta = None
def meta():
    global _meta
    if _meta is None:
        d = json.load(open(os.path.join(ROOT, "data/raw/wdi/country_metadata.json")))[1]
        rows = []
        for c in d:
            agg = c["region"]["id"] == "NA" and c["region"]["value"].strip() == "Aggregates"
            rows.append(dict(iso3=c["id"], name=c["name"], region=c["region"]["value"].strip(),
                             region_id=c["region"]["id"], income=c["incomeLevel"]["value"],
                             is_agg=agg, lat=c["latitude"], lon=c["longitude"], capital=c["capitalCity"]))
        _meta = pd.DataFrame(rows).set_index("iso3")
    return _meta

def economies():
    m = meta()
    return set(m.index[~m.is_agg])

def ssa():
    m = meta()
    return set(m.index[(~m.is_agg) & (m.region == "Sub-Saharan Africa")])

def rank(series, iso="SEN", high_best=True, universe=None):
    """series: pd.Series indexed by iso3. Returns (rank, n). method=min (ties share best rank)."""
    s = series.dropna()
    if universe is not None:
        s = s[s.index.isin(universe)]
    if iso not in s.index:
        return (None, len(s))
    r = s.rank(ascending=not high_best, method="min")
    return (int(r[iso]), len(s))

def rank_pair(series, iso="SEN", high_best=True, universe=None):
    eco = economies() if universe is None else universe
    g = rank(series, iso, high_best, eco)
    r = rank(series, iso, high_best, eco & ssa())
    return g, r

# ---------- results log ----------
class Log:
    def __init__(self, section):
        self.section = section
        self.rows = []
    def add(self, where, item, shown, derived, raw, tol=None, note="", status=None):
        if status is None:
            status = match(shown, derived, tol)
        self.rows.append(dict(section=self.section, where=where, item=item, shown=fmt(shown),
                              derived=fmt(derived), raw=raw, status=status, note=note))
        return status
    def save(self):
        out = os.path.join(SCR, f"r4_v_results_{self.section}.csv")
        pd.DataFrame(self.rows).to_csv(out, index=False)
        df = pd.DataFrame(self.rows)
        print(f"[{self.section}] saved {len(df)} rows -> {os.path.relpath(out, ROOT)}")
        print(df.status.value_counts().to_string())
        bad = df[df.status != "match"]
        with pd.option_context("display.width", 250, "display.max_colwidth", 90, "display.max_rows", 500):
            if len(bad):
                print(bad[["where", "item", "shown", "derived", "status", "note"]].to_string())

def fmt(v):
    if isinstance(v, float):
        if math.isnan(v):
            return "nan"
        return f"{v:.6g}"
    if isinstance(v, (tuple, list)):
        return "/".join(fmt(x) for x in v)
    return str(v)

def ndp(x):
    """number of decimals in a shown value (string or number)."""
    s = str(x)
    if "." in s:
        return len(s.split(".")[1])
    return 0

def match(shown, derived, tol=None):
    if derived is None or (isinstance(derived, float) and math.isnan(derived)):
        return "untraceable"
    if isinstance(shown, (tuple, list)):
        return "match" if all(match(a, b, tol) == "match" for a, b in zip(shown, derived)) else "mismatch"
    try:
        s = float(str(shown).replace(",", ""))
        d = float(derived)
    except Exception:
        return "match" if str(shown).strip() == str(derived).strip() else "mismatch"
    if tol is None:
        tol = 0.5 * 10 ** (-ndp(shown)) + 1e-9
    return "match" if abs(s - d) <= tol else "mismatch"

def chart(cid):
    return json.load(open(os.path.join(ROOT, "charts", cid + ".json")))

def series(c, name=None, iso=None):
    for s in c["data"]["series"]:
        if (name is not None and s.get("name") == name) or (iso is not None and s.get("iso3") == iso):
            return pd.Series(s["y"], index=s["x"])
    raise KeyError((name, iso))

def r1(x, d=1):
    """round half away from zero like a reader would"""
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return x
    q = 10 ** d
    return math.floor(abs(x) * q + 0.5) / q * (1 if x >= 0 else -1)

# ---------- strict OOXML xlsx reader (openpyxl cannot read 'strict' workbooks) ----------
def xlsx_strict(path, sheet_name):
    import zipfile
    import defusedxml.ElementTree as ET
    z = zipfile.ZipFile(path)
    wb = z.read("xl/workbook.xml").decode()
    rid = re.search(r'<sheet name="%s"[^>]*r:id="(rId\d+)"' % re.escape(sheet_name), wb).group(1)
    rels = z.read("xl/_rels/workbook.xml.rels").decode()
    tgt = re.search(r'Id="%s"[^>]*Target="([^"]+)"' % rid, rels) or re.search(r'Target="([^"]+)"[^>]*Id="%s"' % rid, rels)
    target = "xl/" + tgt.group(1).lstrip("/").replace("xl/", "")
    ss = []
    if "xl/sharedStrings.xml" in z.namelist():
        root = ET.fromstring(z.read("xl/sharedStrings.xml"))
        for si in root:
            ss.append("".join(t.text or "" for t in si.iter() if t.tag.endswith("}t")))
    root = ET.fromstring(z.read(target))
    rows = {}
    for c in root.iter():
        if not c.tag.endswith("}c"):
            continue
        ref = c.get("r"); t = c.get("t")
        m = re.match(r"([A-Z]+)(\d+)", ref)
        col = 0
        for ch in m.group(1):
            col = col * 26 + ord(ch) - 64
        r = int(m.group(2))
        v = None
        for ch in c:
            if ch.tag.endswith("}v"):
                v = ch.text
            elif ch.tag.endswith("}is"):
                v = "".join(t.text or "" for t in ch.iter() if t.tag.endswith("}t"))
        if t == "s" and v is not None:
            v = ss[int(v)]
        elif t not in ("str", "inlineStr", "s") and v is not None:
            try:
                v = float(v)
            except ValueError:
                pass
        rows.setdefault(r, {})[col] = v
    n = max(max(d) for d in rows.values())
    out = [[rows[r].get(c) for c in range(1, n + 1)] for r in sorted(rows)]
    return out
