"""Build reviews/verify-report.md from the r3_out/results_*.csv files. Re-run after each section."""
import os, glob, datetime
import pandas as pd

ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
OUT = os.path.join(ROOT, "reviews/wave5/scratch/r3_out")
REPORT = os.path.join(ROOT, "reviews/verify-report.md")
HEAD = os.path.join(ROOT, "reviews/wave5/scratch/r3_report_head.md")

SECTIONS = [("s1", "Section 1 (country, history, human development)"), ("s1_docs", "Section 1 document facts"),
            ("s2", "Section 2 (macro, business climate, governance)"), ("s3", "Section 3 (openness and trade patterns)"),
            ("s4", "Section 4 (comparative advantage)"), ("s5", "Section 5 (value chains)"), ("s6", "Section 6 (FDI)"),
            ("s7", "Section 7 (trade policy)"), ("gravity", "Gravity"), ("s9", "Section 9 (case study)"),
            ("home", "Home page (cross-reference to section results)"), ("headline", "Headline numbers vs original public sites"),
            ("baci_clean", "BACI raw -> data/clean check")]

frames = []
for key, label in SECTIONS:
    p = os.path.join(OUT, f"results_{key}.csv")
    if os.path.exists(p):
        d = pd.read_csv(p, dtype=str, keep_default_na=False)
        d["block"] = label
        frames.append(d)
df = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
df["points"] = pd.to_numeric(df["points"], errors="coerce").fillna(1).astype(int)

def cat(s):
    s = str(s)
    if s == "match":
        return "match"
    if s in ("MISMATCH",):
        return "mismatch"
    if s in ("UNTRACEABLE", "NOT FOUND", "pending"):
        return "untraceable"
    if s in ("not re-derived",):
        return "not re-derived"
    return "info"
df["cat"] = df["status"].map(cat)
BACI_LABEL = "BACI raw -> data/clean check"
HEAD_LABEL = "Headline numbers vs original public sites"
HOME_LABEL = "Home page (cross-reference to section results)"
nums = df[(df.cat != "info") & (~df.block.isin([BACI_LABEL, HEAD_LABEL, HOME_LABEL]))]
hl = df[(df.block == HEAD_LABEL) & (df.cat != "info")]
cnt = nums.cat.value_counts().to_dict()
pts = int(nums.points.sum())

cit = pd.read_csv(os.path.join(OUT, "citations.csv"), dtype=str, keep_default_na=False)
cit_ok = int(cit.status.str.startswith("OK").sum())
# home block: every home-tagged row from the section blocks (cross-reference, not added to the totals)
home = df[df["where"].str.contains("home", case=False) & ~df.block.isin(["BACI raw -> data/clean check", "Headline numbers vs original public sites"])].copy()
home["block"] = "Home page (cross-reference to section results)"
df = pd.concat([df, home], ignore_index=True)

done = [label for key, label in SECTIONS if os.path.exists(os.path.join(OUT, f"results_{key}.csv"))]
todo = [label for key, label in SECTIONS if not os.path.exists(os.path.join(OUT, f"results_{key}.csv")) and key not in ("home",)]

def esc(x, n=160):
    x = str(x).replace("|", "/").replace("\n", " ")
    return x if len(x) <= n else x[: n - 3] + "..."

L = []
L.append("# T5.1 Number verification report (round 3)")
L.append("")
L.append(f"Checked by: independent number checker (T5.1, round 3). Last built: {datetime.date.today().isoformat()}. Site judged: local build `app/dist/` (its `data/charts` and `data/content` are identical to `charts/` and `content/`, checked file by file). The live URL was not judged (it is older than the build).")
L.append("")
bb = df[(df.block == BACI_LABEL) & (df.cat != "info")]
L.append(f"**Summary: {len(nums)} numbers checked ({pts:,} data points, a whole chart series counts as one number), {cnt.get('match', 0)} match, {cnt.get('mismatch', 0)} mismatch, {cnt.get('untraceable', 0)} untraceable, {cnt.get('not re-derived', 0)} not re-derived.** Citations: {cit_ok} of {len(cit)} chart source entries match a `data/MANIFEST.csv` row by exact URL and retrieved date. Separately, the BACI raw-to-clean check compared {int(bb.points.sum()):,} values in {len(bb)} tables ({int((bb.cat == 'match').sum())} tables equal). Headline numbers re-checked against the live original sites on {datetime.date.today().isoformat()}: {int((hl.cat == 'match').sum())} of {len(hl)} match ({int((hl.cat == 'not re-derived').sum())} could not be read live).")
L.append("")
if todo:
    L.append("**Not yet checked in this build of the report:** " + "; ".join(todo) + ". These sections are still being worked on and will be added when done.")
    L.append("")
if os.path.exists(HEAD):
    L.append(open(HEAD, encoding="utf-8").read().rstrip())
    L.append("")
bad = df[df.cat.isin(["mismatch", "untraceable", "not re-derived"])]
L.append("## Mismatches, untraceable and not re-derived numbers (from the results tables)")
L.append("")
if len(bad) == 0:
    L.append("None in the sections checked so far.")
else:
    L.append("| Block | Where | Item | Shown | Re-derived | Raw file | Status | Note |")
    L.append("|---|---|---|---|---|---|---|---|")
    for _, r in bad.iterrows():
        L.append(f"| {esc(r.block, 40)} | {esc(r['where'], 60)} | {esc(r['item'], 90)} | {esc(r['shown'], 40)} | {esc(r['derived'], 40)} | {esc(r['raw_file'], 70)} | {r['status']} | {esc(r['note'], 300)} |")
L.append("")
L.append("## Counts by block")
L.append("")
L.append("| Block | Numbers | Data points | Match | Mismatch | Untraceable | Not re-derived | Info rows |")
L.append("|---|---|---|---|---|---|---|---|")
for key, label in SECTIONS:
    d = df[df.block == label]
    if len(d) == 0:
        L.append(f"| {label} | not yet checked | | | | | | |")
        continue
    n = d[d.cat != "info"]
    c = n.cat.value_counts().to_dict()
    L.append(f"| {label} | {len(n)} | {int(n.points.sum()):,} | {c.get('match', 0)} | {c.get('mismatch', 0)} | {c.get('untraceable', 0)} | {c.get('not re-derived', 0)} | {int((d.cat == 'info').sum())} |")
L.append("")
L.append("## Citation check (chart sources vs data/MANIFEST.csv)")
L.append("")
bad_c = cit[~cit.status.str.startswith("OK")]
note_c = cit[cit.status.str.startswith("OK") & (cit.status != "OK")]
L.append(f"{len(cit)} source entries in {cit.chart.nunique()} chart files. {cit_ok} match a manifest row by exact URL with the same retrieved date. " + ("None fail." if len(bad_c) == 0 else f"{len(bad_c)} do not:"))
for _, r in bad_c.iterrows():
    L.append(f"- {r.chart}: {esc(r.source_name, 100)} | {r.url} | {r.retrieved} | {r.status} {r.match_how}")
if len(note_c):
    L.append(f"{len(note_c)} of the matching entries cite a manifest file that is git-ignored and not on the Mac (re-downloaded for this check, SHA-256 equal to the manifest):")
    for _, r in note_c.iterrows():
        L.append(f"- {r.chart}: {r.url} | {r.retrieved}")
L.append("")
L.append("## Full table")
L.append("")
L.append("One row per number. A row that says `series n=K` checks every point of one chart series (K points). Ranks are written `rank of N`. Raw paths are relative to the repo. The same rows are in `reviews/wave5/scratch/r3_out/results_<block>.csv`, and the scripts that produced them are `reviews/wave5/scratch/r3_<block>.py` (BACI: `r3_baci_agg.py`, `r3_baci_vs_clean.py`).")
L.append("")
for key, label in SECTIONS:
    d = df[df.block == label]
    if len(d) == 0:
        continue
    L.append(f"### {label}")
    L.append("")
    L.append("| Where | Item | Shown | Re-derived | Raw file | Match | Note |")
    L.append("|---|---|---|---|---|---|---|")
    for _, r in d.iterrows():
        L.append(f"| {esc(r['where'], 70)} | {esc(r['item'], 90)} | {esc(r['shown'], 40)} | {esc(r['derived'], 40)} | {esc(r['raw_file'], 80)} | {r['status']} | {esc(r['note'], 220)} |")
    L.append("")
open(REPORT, "w", encoding="utf-8").write("\n".join(L) + "\n")
print("wrote", REPORT, "rows", len(df), "numbers", len(nums), cnt, "points", pts, "todo", todo)
