"""r5_lib: independent helpers for the T6.3/T5.1 number check. Read-only on project files.
Everything here is written from scratch and reads data/raw directly where possible."""
import glob
import json
import os

import numpy as np
import pandas as pd

ROOT = os.getcwd()
RAW = os.path.join(ROOT, "data", "raw")
CLEAN = os.path.join(ROOT, "data", "clean")
CHARTS = os.path.join(ROOT, "charts")

_wdi_cache = {}


def wdi(code):
    """Long frame iso3, year, value from the raw WDI bulk CSV in data/raw/wdi/<code>/."""
    if code in _wdi_cache:
        return _wdi_cache[code]
    fs = []
    for base in ("wdi", "wgi", "lpi", "wdi_tariffs"):
        fs += [f for f in glob.glob(os.path.join(RAW, base, code, "API_*.csv"))]
    assert len(fs) == 1, (code, fs)
    df = pd.read_csv(fs[0], skiprows=4, keep_default_na=False, na_values=[""])
    df = df.rename(columns={"Country Code": "iso3"})
    yrs = [c for c in df.columns if str(c).isdigit()]
    long = df.melt(id_vars=["iso3"], value_vars=yrs, var_name="year", value_name="value")
    long["year"] = long["year"].astype(int)
    long = long.dropna(subset=["value"])
    _wdi_cache[code] = long
    return long


def wdi_val(code, iso3, year):
    d = wdi(code)
    s = d[(d.iso3 == iso3) & (d.year == year)]["value"]
    return float(s.iloc[0]) if len(s) else None


_lpi_cache = {}


def lpi66(code):
    """Long frame iso3, year, value from data/raw/lpi/<code>_source66.json (LPI database, full precision, 2007-2023)."""
    if code in _lpi_cache:
        return _lpi_cache[code]
    j = json.load(open(os.path.join(RAW, "lpi", code + "_source66.json")))
    r = regions()
    i2 = dict(zip(r.iso2, r.iso3))
    i2["TW"] = "TWN"  # Taiwan, China: scored by the LPI, not in the World Bank country list

    def key(e):
        return e["countryiso3code"] or i2.get(e["country"]["id"], e["country"]["id"])

    rows = [(key(e), int(e["date"]), e["value"]) for e in j[1] if e["value"] is not None]
    df = pd.DataFrame(rows, columns=["iso3", "year", "value"])
    _lpi_cache[code] = df
    return df


def lpi66_year(code, year):
    d = lpi66(code)
    d = d[d.year == year]
    return dict(zip(d.iso3, d.value))


def regions():
    r = pd.read_csv(os.path.join(CLEAN, "regions.csv"), keep_default_na=False)
    return r


def economies():
    """World Bank economies (non-aggregates in regions.csv) plus Taiwan, China (scored by LPI, CPI, Doing Business)."""
    r = regions()
    # the 217 World Bank economies = non-aggregates WITH a World Bank region (10 territories in regions.csv have none)
    return set(r.loc[(r["is_aggregate"].astype(str) == "0") & (r["region_code"] != ""), "iso3"]) | {"TWN"}


def economies_all():
    """Every non-aggregate code in regions.csv (World Bank economies plus territories without a region) plus Taiwan.
    Used where a chart says its global N counts every economy the index covers (WGI)."""
    r = regions()
    return set(r.loc[r["is_aggregate"].astype(str) == "0", "iso3"]) | {"TWN"}


def ssa():
    r = regions()
    return set(r.loc[(r["is_aggregate"].astype(str) == "0") & (r["region_code"] == "SSF"), "iso3"])


def rank_of(values, iso3="SEN", higher_better=True, universe=None):
    """values: dict iso3 -> value. Competition rank (1 + count strictly better). Returns (rank, N)."""
    v = {k: x for k, x in values.items() if x is not None and not (isinstance(x, float) and np.isnan(x))}
    if universe is not None:
        v = {k: x for k, x in v.items() if k in universe}
    if iso3 not in v:
        return None, len(v)
    me = v[iso3]
    if higher_better:
        better = sum(1 for x in v.values() if x > me)
    else:
        better = sum(1 for x in v.values() if x < me)
    return better + 1, len(v)


def ranks(values, iso3="SEN", higher_better=True, universe=None):
    g = rank_of(values, iso3, higher_better, economies() if universe is None else universe)
    r = rank_of(values, iso3, higher_better, ssa())
    return {"global": g[0], "global_n": g[1], "regional": r[0], "regional_n": r[1]}


def wdi_year_dict(code, year):
    d = wdi(code)
    d = d[d.year == year]
    return dict(zip(d.iso3, d.value))


def chart(cid):
    return json.load(open(os.path.join(CHARTS, cid + ".json")))


def series(c, name=None, iso3=None):
    for s in c["data"]["series"]:
        if (name is not None and s.get("name") == name) or (iso3 is not None and s.get("iso3") == iso3):
            return s
    return None


def close(a, b, tol_abs=None, rel=None, dec=None):
    """Equal after rounding: if dec given, compare round(b, dec) with a."""
    if a is None or b is None:
        return False
    try:
        a = float(a)
        b = float(b)
    except Exception:
        return a == b
    if dec is not None:
        return abs(round(b, dec) - a) <= 10 ** (-dec) * 0.5000001 + 1e-12 or abs(a - b) <= 10 ** (-dec) * 0.5000001
    if tol_abs is not None:
        return abs(a - b) <= tol_abs
    if rel is not None:
        return abs(a - b) <= rel * max(abs(a), abs(b), 1e-12)
    return abs(a - b) <= 1e-6 * max(1, abs(a), abs(b))


class Log:
    def __init__(self, name):
        self.name = name
        self.rows = []

    def add(self, where, shown, derived, raw, ok, note=""):
        if isinstance(ok, (bool, np.bool_)):
            ok = bool(ok)
        status = "match" if ok is True else ("mismatch" if ok is False else ok)
        self.rows.append({"where": where, "shown": shown, "derived": derived, "raw": raw, "status": status, "note": note})

    def dump(self):
        out = os.path.join(ROOT, "reviews", "wave6", "scratch", f"r5_out_{self.name}.json")
        json.dump(self.rows, open(out, "w"), indent=1, default=str)
        c = {}
        for r in self.rows:
            c[r["status"]] = c.get(r["status"], 0) + 1
        print(self.name, c)
        for r in self.rows:
            if r["status"] != "match":
                print("  ", r["status"].upper(), "|", r["where"], "| shown", r["shown"], "| derived", r["derived"], "|", r["note"])


def compare_series(log, cid, s, ref, dec, label=None, raw="", years=None):
    """Compare chart series s (x,y) with ref dict year->value, rounding ref to dec places."""
    n_ok, bad = 0, []
    for x, y in zip(s["x"], s["y"]):
        if years is not None and x not in years:
            continue
        if y is None:
            continue
        key = int(x) if isinstance(x, (int, float)) or str(x).isdigit() else x
        r = ref.get(key)
        if r is None or (isinstance(r, float) and np.isnan(r)):
            bad.append((x, y, None))
            continue
        if close(y, r, dec=dec):
            n_ok += 1
        else:
            bad.append((x, y, round(r, dec + 2)))
    where = f"{cid} / {label or s.get('name')}"
    if bad:
        log.add(where, f"{len(bad)} of {n_ok+len(bad)} points differ", str(bad[:6]), raw, False)
    else:
        log.add(where, f"all {n_ok} points", "equal after rounding", raw, True)
    return n_ok, bad
