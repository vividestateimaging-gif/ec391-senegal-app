"""Hash every output the s7, s3 and gravity builds write, so two runs can be compared byte for byte.

Covers charts/s3-*, s7-*, gravity-*, analysis/s7/facts/*.json, analysis/s7/takeaways.md, analysis/s3/facts.json,
analysis/s3/takeaways.md, analysis/s3/page_draft.md and analysis/gravity/{results.json, results.md, gravity_panel.csv}.

Usage (from the repo root):
    .venv/bin/python reviews/fix/scratch/F-20261129-1/hash_outputs.py <label>
    .venv/bin/python reviews/fix/scratch/F-20261129-1/hash_outputs.py <label_a> <label_b>   (compare two saved runs)
Writes outputs_<label>.json next to this script.
"""
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
PREFIXES = ("s3-", "s7-", "gravity-")
EXTRA = ["analysis/s7/takeaways.md", "analysis/s3/facts.json", "analysis/s3/takeaways.md", "analysis/s3/page_draft.md",
         "analysis/gravity/results.json", "analysis/gravity/results.md", "analysis/gravity/gravity_panel.csv"]


def files() -> list[Path]:
    out = sorted(p for p in (REPO / "charts").glob("*.json") if p.name.startswith(PREFIXES))
    out += sorted((REPO / "analysis/s7/facts").glob("*.json"))
    out += [REPO / e for e in EXTRA]
    return out


def save(label: str) -> None:
    hashes = {str(p.relative_to(REPO)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files()}
    (HERE / f"outputs_{label}.json").write_text(json.dumps(hashes, indent=1, sort_keys=True))
    print(f"{label}: hashed {len(hashes)} files")


def compare(a: str, b: str) -> None:
    ha = json.loads((HERE / f"outputs_{a}.json").read_text())
    hb = json.loads((HERE / f"outputs_{b}.json").read_text())
    changed = sorted(k for k in ha.keys() & hb.keys() if ha[k] != hb[k])
    only_a, only_b = sorted(ha.keys() - hb.keys()), sorted(hb.keys() - ha.keys())
    print(f"{a} vs {b}: {len(ha)} and {len(hb)} files, {len(changed)} differ, only in {a}: {only_a}, only in {b}: {only_b}")
    for k in changed:
        print("  differs:", k)


if __name__ == "__main__":
    if len(sys.argv) == 2:
        save(sys.argv[1])
    else:
        compare(sys.argv[1], sys.argv[2])
