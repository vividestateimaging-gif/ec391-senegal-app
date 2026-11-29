"""Independent check that every quote in data/clean/t16_brief_evidence.csv is present in its saved raw file
(alphanumeric-only, case-insensitive containment, using our own text extraction)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
import pandas as pd
from r3_lib import ROOT, OUT
from r3_docs import text_of

def squash(s):
    s = s.lower()
    s = s.replace("œ", "oe")
    return re.sub(r"[^0-9a-zàâäçéèêëîïôöùûüÿ]", "", s)

ev = pd.read_csv(os.path.join(ROOT, "data/clean/t16_brief_evidence.csv"), keep_default_na=False)
cache = {}
rows = []
for _, r in ev.iterrows():
    f = r["raw_file"]
    if f not in cache:
        try:
            cache[f] = squash(text_of(f))
        except Exception as e:
            cache[f] = ""
    q = squash(r["quote"])
    found = bool(q) and q in cache[f]
    if not found and len(q) > 30:
        # allow split columns: every 25-char chunk present
        chunks = [q[i:i + 25] for i in range(0, len(q), 25)]
        found = all(ch in cache[f] for ch in chunks) and "chunks"
    rows.append({"claim_id": r["claim_id"], "claim": r["claim"][:120], "raw_file": f, "quote": r["quote"][:150], "found": found})
df = pd.DataFrame(rows)
df.to_csv(os.path.join(OUT, "t16_quotes_check.csv"), index=False)
print(df.found.astype(str).value_counts().to_string())
with pd.option_context("display.width", 250, "display.max_colwidth", 150, "display.max_rows", 300):
    print(df[df.found == False][["claim_id", "raw_file", "quote"]].to_string())
