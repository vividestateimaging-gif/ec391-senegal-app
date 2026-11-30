"""T5.1 r4: coverage of home.md numbers by verified result rows (all r4_v_results_*.csv). Prints uncovered tokens per line."""
import re, glob
import pandas as pd
rows = pd.concat([pd.read_csv(f) for f in glob.glob("reviews/wave5/scratch/r4_v_results_*.csv")], ignore_index=True)
rows = rows[rows.status == "match"]
shown = set()
for s in rows.shown.astype(str):
    for tok in re.findall(r"-?\d[\d,]*\.?\d*", s):
        shown.add(tok.replace(",", "").lstrip("-").rstrip("."))
txt = open("content/home.md", encoding="utf-8").read().splitlines()
unc = 0; tot = 0
for i, line in enumerate(txt, 1):
    if line.startswith("[[chart"):
        continue
    line2 = re.sub(r"\(s\d-[a-z0-9-]+(, [a-z0-9-]+)*\)|\(gravity-[a-z-]+\)|\[[^\]]*\]\([^)]*\)", "", line)
    toks = [t.replace(",", "").rstrip(".") for t in re.findall(r"\d[\d,]*\.?\d*", line2)]
    toks = [t for t in toks if t not in ("1",)]
    miss = [t for t in toks if t not in shown]
    tot += len(toks); unc += len(miss)
    if miss:
        print(f"L{i}: {miss} | {line[:150]}")
print("tokens", tot, "not found among verified shown values", unc)
