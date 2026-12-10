"""r5 citations: compare every chart source {url, retrieved} with data/MANIFEST.csv.
Outputs reviews/wave6/scratch/r5_citations.txt. Read-only on project files."""
import json, glob, os, re
from urllib.parse import unquote, urlparse
import pandas as pd

ROOT = os.getcwd()
man = pd.read_csv(os.path.join(ROOT, "data", "MANIFEST.csv"), dtype=str, keep_default_na=False)


def norm(u):
    u = unquote(u.strip())
    u = re.sub(r"^https?://", "", u)
    u = u.rstrip("/")
    u = u.replace("www.", "")
    return u.lower()


man["nurl"] = man["url"].map(norm)
by_url = {}
for _, r in man.iterrows():
    by_url.setdefault(r["nurl"], []).append(r)

# also index notes text for URLs mentioned there
notes_text = "\n".join(man["notes"].tolist()).lower()

res = []
counts = {"exact_url_date": 0, "url_ok_date_differs": 0, "url_in_notes_only": 0, "url_not_in_manifest": 0, "template_url": 0}
for f in sorted(glob.glob(os.path.join(ROOT, "charts", "*.json"))):
    c = json.load(open(f))
    for s in c.get("sources", []):
        u, d = s.get("url", ""), s.get("retrieved", "")
        if "<" in u:
            counts["template_url"] += 1
            res.append(("TEMPLATE", c["id"], u, d, ""))
            continue
        nu = norm(u)
        rows = by_url.get(nu)
        if rows:
            dates = sorted(set(r["retrieved"] for r in rows))
            if d in dates:
                counts["exact_url_date"] += 1
            else:
                counts["url_ok_date_differs"] += 1
                res.append(("DATE", c["id"], u, d, "manifest dates: " + ",".join(dates) + " files: " + ";".join(r["file"] for r in rows)[:200]))
        else:
            # strip query for a looser match
            base = nu.split("?")[0]
            cands = [k for k in by_url if k.split("?")[0] == base]
            if cands:
                dates = sorted(set(r["retrieved"] for k in cands for r in by_url[k]))
                tag = "QUERYDIFF" if d in dates else "QUERYDIFF+DATE"
                counts["exact_url_date" if d in dates else "url_ok_date_differs"] += 1
                if tag != "QUERYDIFF":
                    res.append((tag, c["id"], u, d, "manifest dates: " + ",".join(dates)))
            elif nu in notes_text or base in notes_text:
                counts["url_in_notes_only"] += 1
                res.append(("NOTES", c["id"], u, d, ""))
            else:
                counts["url_not_in_manifest"] += 1
                res.append(("MISSING", c["id"], u, d, ""))

lines = [json.dumps(counts)]
for r in res:
    lines.append(" | ".join(r))
open(os.path.join(ROOT, "reviews", "wave6", "scratch", "r5_citations.txt"), "w").write("\n".join(lines))
print(json.dumps(counts))
print(len(res), "issues listed")
