"""F-20261129-8: sha256 of every section 6 output, saved under a label, and a comparison of two labels.

Outputs hashed: charts/s6-*.json, analysis/s6/facts/*.json, analysis/s6/takeaways.md, content/s6.md and
data/clean/fdi_flows_stocks.csv.
Run from the repo root:
  .venv/bin/python reviews/fix/scratch/F-20261129-8/hash_outputs.py save <label>
  .venv/bin/python reviews/fix/scratch/F-20261129-8/hash_outputs.py compare <label_a> <label_b>
"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
OUT = pathlib.Path(__file__).resolve().parent / "hashes"


def files():
    fs = sorted(ROOT.glob("charts/s6-*.json")) + sorted(ROOT.glob("analysis/s6/facts/*.json"))
    fs += [ROOT / "analysis/s6/takeaways.md", ROOT / "content/s6.md", ROOT / "data/clean/fdi_flows_stocks.csv"]
    return fs


def save(label):
    OUT.mkdir(exist_ok=True)
    h = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files() if p.exists()}
    (OUT / f"{label}.json").write_text(json.dumps(h, indent=1) + "\n", encoding="utf-8")
    print(f"saved {len(h)} hashes as {label}")


def compare(a, b):
    ha = json.loads((OUT / f"{a}.json").read_text(encoding="utf-8"))
    hb = json.loads((OUT / f"{b}.json").read_text(encoding="utf-8"))
    changed = sorted(k for k in set(ha) & set(hb) if ha[k] != hb[k])
    only_a = sorted(set(ha) - set(hb))
    only_b = sorted(set(hb) - set(ha))
    same = len(set(ha) & set(hb)) - len(changed)
    print(f"{a} vs {b}: {same} identical, {len(changed)} changed, {len(only_a)} only in {a}, {len(only_b)} only in {b}")
    for k in changed:
        print("  changed:", k)
    for k in only_a:
        print(f"  only in {a}:", k)
    for k in only_b:
        print(f"  only in {b}:", k)


if __name__ == "__main__":
    if sys.argv[1] == "save":
        save(sys.argv[2])
    else:
        compare(sys.argv[2], sys.argv[3])
