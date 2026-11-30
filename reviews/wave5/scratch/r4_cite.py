"""T5.1 r4: citation check. Every chart source {name,url,retrieved} vs data/MANIFEST.csv.
Also: script path exists. Writes reviews/wave5/scratch/r4_cite_out.csv and a summary."""
import json, os, glob, csv
from urllib.parse import urlsplit, parse_qsl, urlencode, unquote
import pandas as pd

ROOT = os.getcwd()
OUT = os.path.join(ROOT, "reviews/wave5/scratch")
man = pd.read_csv(os.path.join(ROOT, "data/MANIFEST.csv"), dtype=str, keep_default_na=False)

def norm(u):
    u = (u or "").strip()
    if not u:
        return ""
    s = urlsplit(u)
    host = s.netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    path = unquote(s.path).rstrip("/")
    q = urlencode(sorted(parse_qsl(s.query)))
    return f"{host}{path}?{q}" if q else f"{host}{path}"

man["nurl"] = man["url"].map(norm)
by_url = {}
for i, r in man.iterrows():
    by_url.setdefault(r["url"].strip(), []).append(i)
by_nurl = {}
for i, r in man.iterrows():
    by_nurl.setdefault(r["nurl"], []).append(i)

rows = []
for p in sorted(glob.glob(os.path.join(ROOT, "charts/*.json"))):
    c = json.load(open(p))
    cid = c["id"]
    script = c.get("script", "")
    script_ok = os.path.exists(os.path.join(ROOT, script)) if script else False
    for s in c.get("sources", []):
        url, ret, name = s.get("url", ""), s.get("retrieved", ""), s.get("name", "")
        idx = by_url.get(url.strip(), [])
        how = "exact"
        if not idx:
            idx = by_nurl.get(norm(url), [])
            how = "normalized" if idx else "none"
        if not idx:
            # prefix match: manifest url starts with chart url or vice versa (same host+path)
            nu = norm(url).split("?")[0]
            cand = [i for i, r in man.iterrows() if r["nurl"].split("?")[0] == nu]
            if cand:
                idx, how = cand, "path-only"
        dates = sorted({man.loc[i, "retrieved"] for i in idx})
        status = "url-missing"
        if idx:
            status = "ok" if ret in dates else "date-mismatch"
        rows.append(dict(chart=cid, script=script, script_exists=script_ok, name=name, url=url,
                         retrieved=ret, url_match=how, manifest_dates=";".join(dates),
                         manifest_files=";".join(man.loc[i, "file"] for i in idx[:4]) + (f" (+{len(idx)-4})" if len(idx) > 4 else ""),
                         status=status))

df = pd.DataFrame(rows)
df.to_csv(os.path.join(OUT, "r4_cite_out.csv"), index=False)
print("source entries:", len(df), "charts:", df.chart.nunique())
print(df.status.value_counts().to_string())
print(df.url_match.value_counts().to_string())
print("scripts missing:", sorted(df.loc[~df.script_exists, "chart"].unique()))
bad = df[df.status != "ok"]
pd.set_option("display.width", 250)
pd.set_option("display.max_colwidth", 120)
for _, r in bad.iterrows():
    print(f"- {r.chart} | {r.status} | {r.url_match} | {r['name'][:60]} | {r.url} | chart {r.retrieved} | manifest {r.manifest_dates}")
