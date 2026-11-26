"""r2 helper library for the T5.1 independent number check. Read-only helpers.
Every loader reads data/raw (or data/clean where the raw file is not on the Mac)."""
import json, glob, os, math, re
import pandas as pd
import numpy as np

ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'


def chart(cid):
    return json.load(open(f'{ROOT}/charts/{cid}.json'))


def series(c):
    """name -> dict(x, y, iso3) for line/bar/scatter charts."""
    out = {}
    for s in c['data']['series']:
        out[s['name']] = s
    return out


def wdi(code, sub=None):
    """Raw WDI bulk CSV -> long DataFrame iso3, country, year, value."""
    folder = f'{ROOT}/data/raw/wdi/{code}' if sub is None else f'{ROOT}/data/raw/{sub}/{code}'
    f = [p for p in glob.glob(f'{folder}/API_*.csv')]
    assert len(f) == 1, (code, f)
    df = pd.read_csv(f[0], skiprows=4)
    df = df.rename(columns={'Country Code': 'iso3', 'Country Name': 'country'})
    yrs = [c for c in df.columns if re.fullmatch(r'\d{4}', str(c))]
    long = df.melt(id_vars=['iso3', 'country'], value_vars=yrs, var_name='year', value_name='value')
    long['year'] = long.year.astype(int)
    return long.dropna(subset=['value'])


def wdi_wide(code, sub=None):
    l = wdi(code, sub)
    return l.pivot(index='iso3', columns='year', values='value')


def regions():
    return pd.read_csv(f'{ROOT}/data/clean/regions.csv', keep_default_na=False)


def economies():
    r = regions()
    return set(r[r.is_aggregate == 0].iso3)


def ssa():
    r = regions()
    return set(r[(r.region == 'Sub-Saharan Africa') & (r.is_aggregate == 0)].iso3)


def wb_economies():
    """World Bank economies with a WB region (excludes the 10 non-WB index-only codes)."""
    r = regions()
    return set(r[(r.is_aggregate == 0) & (r.region != '')].iso3)


def rank_of(values: dict, iso='SEN', higher_better=True, method='min'):
    """Competition rank of iso among values (dict iso->value), 1 = best. Returns (rank, n)."""
    s = pd.Series(values).dropna()
    r = s.rank(ascending=not higher_better, method=method)
    return int(r[iso]), len(s)


def close(a, b, tol=None, dp=None):
    """True when a equals b after rounding b's precision (dp), or within tol."""
    if a is None or b is None:
        return a is None and b is None
    try:
        a = float(a); b = float(b)
    except Exception:
        return str(a) == str(b)
    if math.isnan(a) and math.isnan(b):
        return True
    if dp is not None:
        return round(a, dp) == round(b, dp) or abs(a - b) <= 0.5 * 10 ** (-dp) + 1e-9
    if tol is None:
        tol = 1e-6 * max(1, abs(b))
    return abs(a - b) <= tol


def dp_of(x):
    """Number of decimals a shown value carries."""
    s = repr(float(x)) if not isinstance(x, str) else x
    if 'e' in s:
        return 10
    if '.' in s:
        d = s.split('.')[1].rstrip('0')
        return len(d)
    return 0


def compare_series(shown_x, shown_y, truth: dict, label, out, dp=None, tol=None):
    """Compare a shown series with truth (dict x->value). Appends rows to out.
    Matching rule: shown equals truth after rounding to shown precision (dp default = decimals in shown)."""
    n = 0; bad = []
    for x, y in zip(shown_x, shown_y):
        if y is None:
            continue
        n += 1
        t = truth.get(x, truth.get(str(x), truth.get(int(x) if str(x).isdigit() else x)))
        if t is None or (isinstance(t, float) and math.isnan(t)):
            bad.append((x, y, None))
            continue
        d = dp if dp is not None else dp_of(y)
        if not close(t, y, dp=d, tol=tol):
            bad.append((x, y, t))
    out.append(dict(label=label, n=n, bad=len(bad), examples=bad[:5]))
    return bad
