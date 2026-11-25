"""Shared helpers for T5.1 re-derivation. Read-only on the project. Writes only to reviews/wave5/scratch/."""
import csv, glob, json, os, math
import pandas as pd

ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
SCR = os.path.join(ROOT, 'reviews/wave5/scratch')
RAW = os.path.join(ROOT, 'data/raw')
CLEAN = os.path.join(ROOT, 'data/clean')

REG = pd.read_csv(os.path.join(CLEAN, 'regions.csv'), keep_default_na=False)
ECON = REG[(REG.is_aggregate == 0) & (REG.region != '')]          # 217 World Bank economies
SSA = set(ECON[ECON.region_code == 'SSF'].iso3)                    # 48
WB_ECON = set(ECON.iso3)
AGG = set(REG[REG.is_aggregate == 1].iso3)
NONWB = set(REG[(REG.is_aggregate == 0) & (REG.region == '')].iso3)


def wdi_file(ind):
    fs = sorted(glob.glob(os.path.join(RAW, 'wdi', ind, f'API_{ind}_DS*_en_csv_v2_*.csv')))
    return fs[0] if fs else None


def wdi(ind):
    """Raw WDI bulk CSV -> long frame iso3, year, value (non-missing)."""
    f = wdi_file(ind)
    df = pd.read_csv(f, skiprows=4)
    df = df.drop(columns=[c for c in df.columns if c.startswith('Unnamed')])
    long = df.melt(id_vars=['Country Name', 'Country Code', 'Indicator Name', 'Indicator Code'], var_name='year', value_name='value')
    long = long[long['year'].astype(str).str.isdigit()].copy()
    long['year'] = long['year'].astype(int)
    long = long.rename(columns={'Country Code': 'iso3', 'Country Name': 'name'})
    return long.dropna(subset=['value'])[['iso3', 'name', 'year', 'value']]


_WB_CACHE = {}


def wb(ind, folder='wdi'):
    """Any World Bank API bulk CSV under data/raw/<folder>/<ind>/ -> long frame iso3, name, year, value. Cached."""
    key = (folder, ind)
    if key in _WB_CACHE:
        return _WB_CACHE[key]
    fs = sorted(glob.glob(os.path.join(RAW, folder, ind, f'API_{ind}_DS*_en_csv_v2_*.csv')))
    df = pd.read_csv(fs[0], skiprows=4)
    df = df.drop(columns=[c for c in df.columns if c.startswith('Unnamed')])
    long = df.melt(id_vars=['Country Name', 'Country Code', 'Indicator Name', 'Indicator Code'], var_name='year', value_name='value')
    long = long[long['year'].astype(str).str.isdigit()].copy()
    long['year'] = long['year'].astype(int)
    long = long.rename(columns={'Country Code': 'iso3', 'Country Name': 'name'})
    out = long.dropna(subset=['value'])[['iso3', 'name', 'year', 'value']].reset_index(drop=True)
    out.attrs['file'] = os.path.relpath(fs[0], ROOT)
    out.attrs['indicator_name'] = df['Indicator Name'].iloc[0]
    _WB_CACHE[key] = out
    return out


def at(df, iso3, year):
    q = df[(df.iso3 == iso3) & (df.year == year)].value
    return float(q.iloc[0]) if len(q) else None


def yearframe(df, year):
    return df[df.year == year][['iso3', 'value']]


def wdi_val(ind, iso3, year):
    d = wdi(ind)
    v = d[(d.iso3 == iso3) & (d.year == year)].value
    return float(v.iloc[0]) if len(v) else None


def rank_of(df, iso3, higher_is_better=True, universe=None, col='value'):
    """Competition rank (ties share the better rank). df has iso3 and col. Returns (rank, N)."""
    d = df.dropna(subset=[col])
    if universe is not None:
        d = d[d.iso3.isin(universe)]
    if iso3 not in set(d.iso3):
        return (None, len(d))
    v = float(d[d.iso3 == iso3][col].iloc[0])
    if higher_is_better:
        r = int((d[col] > v).sum()) + 1
    else:
        r = int((d[col] < v).sum()) + 1
    return (r, len(d))


def ranks(df, iso3, higher_is_better=True, universe=WB_ECON, col='value'):
    g = rank_of(df, iso3, higher_is_better, universe, col)
    r = rank_of(df, iso3, higher_is_better, SSA if universe is WB_ECON else (set(universe) & SSA), col)
    return g, r


def chart(cid):
    return json.load(open(os.path.join(ROOT, 'charts', cid + '.json')))


def series(cid, iso3=None, name=None):
    d = chart(cid)['data']['series']
    for s in d:
        if (iso3 is None or s.get('iso3') == iso3) and (name is None or s.get('name') == name):
            return s
    return None


RESULTS = os.path.join(SCR, 'results.csv')
FIELDS = ['tag', 'where', 'item', 'shown', 'rederived', 'raw_file', 'match', 'n', 'note']
TAG = ['none']


def start(tag):
    """Set the check tag and drop earlier rows with this tag, so a re-run replaces them."""
    TAG[0] = tag
    if os.path.exists(RESULTS):
        df = pd.read_csv(RESULTS, dtype=str, keep_default_na=False)
        if 'tag' in df.columns:
            df = df[df.tag != tag]
            df.to_csv(RESULTS, index=False)


def log(where, item, shown, rederived, raw_file, match, note='', n=1):
    """match: 'match', 'mismatch', 'untraceable'. n = how many numbers this row covers."""
    new = not os.path.exists(RESULTS)
    with open(RESULTS, 'a', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow(dict(tag=TAG[0], where=where, item=item, shown=shown, rederived=rederived, raw_file=raw_file, match=match, n=n, note=note))


def same(shown, value, dp):
    """Equal after rounding value to dp decimals (dp may be negative for tens etc.)."""
    if shown is None or value is None:
        return False
    try:
        return round(float(value), dp) == round(float(shown), dp) or abs(round(float(value), dp) - float(shown)) < 10 ** (-dp) / 2 + 1e-9
    except Exception:
        return False


def cmp_series(x_shown, y_shown, ref, dp, tol=None):
    """ref: dict year->value. Returns (n, n_match, list of mismatches)."""
    n, ok, bad = 0, 0, []
    for x, y in zip(x_shown, y_shown):
        if y is None:
            continue
        n += 1
        r = ref.get(int(x)) if isinstance(x, (int, float)) or str(x).isdigit() else ref.get(x)
        if r is None:
            bad.append((x, y, None))
            continue
        if tol is not None:
            good = abs(float(r) - float(y)) <= tol
        else:
            good = abs(round(float(r), dp) - float(y)) <= 10 ** (-dp) * 0.5 + 1e-9
        if good:
            ok += 1
        else:
            bad.append((x, y, r))
    return n, ok, bad
