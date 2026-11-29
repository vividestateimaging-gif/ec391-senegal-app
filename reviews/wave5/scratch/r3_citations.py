"""Citation check: every chart source {url, retrieved} against data/MANIFEST.csv.
Writes reviews/wave5/scratch/r3_out/citations.csv and prints a summary."""
import os, json, csv
from urllib.parse import unquote
import pandas as pd

ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
OUT = os.path.join(ROOT, "reviews/wave5/scratch/r3_out")
m = pd.read_csv(os.path.join(ROOT, "data/MANIFEST.csv"), dtype=str, keep_default_na=False)

def norm(u):
    u = unquote(u.strip())
    u = u.replace("http://", "https://")
    u = u.rstrip("/")
    if u.startswith("https://www."):
        u = "https://" + u[len("https://www."):]
    return u.lower()

by_url = {}
by_norm = {}
for _, r in m.iterrows():
    by_url.setdefault(r["url"].strip(), []).append(r)
    by_norm.setdefault(norm(r["url"]), []).append(r)
# also index URLs that appear inside the notes column (some rows list several URLs)
import re
url_re = re.compile(r"https?://[^\s,;\)\]\"']+")
in_notes = {}
for _, r in m.iterrows():
    for u in url_re.findall(r["notes"] + " " + r["url"]):
        in_notes.setdefault(norm(u.rstrip(".")), []).append(r)

rows = []
files = sorted(f for f in os.listdir(os.path.join(ROOT, "charts")) if f.endswith(".json"))
for f in files:
    c = json.load(open(os.path.join(ROOT, "charts", f)))
    for s in c.get("sources", []):
        url, ret, name = s.get("url", ""), s.get("retrieved", ""), s.get("name", "")
        hits = by_url.get(url.strip(), [])
        how = "exact"
        if not hits:
            hits = by_norm.get(norm(url), [])
            how = "normalized"
        if not hits:
            hits = in_notes.get(norm(url), [])
            how = "in manifest url/notes text"
        if not hits:
            status = "URL NOT IN MANIFEST"
            dates = ""
            mfiles = ""
        else:
            dates = sorted(set(h["retrieved"] for h in hits))
            mfiles = "; ".join(sorted(set(h["file"] for h in hits))[:4])
            status = "OK" if ret in dates else "DATE MISMATCH"
            dates = ",".join(dates)
            exist = [os.path.exists(os.path.join(ROOT, h["file"])) for h in hits if h["retrieved"] == ret]
            if status == "OK" and not any(exist):
                status = "OK (manifest file not on disk)"
        rows.append({"chart": c["id"], "source_name": name, "url": url, "retrieved": ret,
                     "status": status, "match_how": how if hits else "", "manifest_dates": dates, "manifest_files": mfiles})
df = pd.DataFrame(rows)
df.to_csv(os.path.join(OUT, "citations.csv"), index=False)
print("source entries:", len(df), "charts:", df.chart.nunique())
print(df.status.value_counts().to_string())
print(df.match_how.value_counts().to_string())
bad = df[df.status != "OK"]
pd.set_option("display.width", 250)
pd.set_option("display.max_colwidth", 140)
pd.set_option("display.max_rows", 500)
print(bad[["chart", "status", "retrieved", "manifest_dates", "url"]].to_string())
