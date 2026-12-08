"""Hash every output this task can touch, or compare two hash listings (F-20261207-5).

Usage (from the repo root):
  .venv/bin/python reviews/fix/scratch/F-20261207-5/hash_outputs.py write <name>
      writes reviews/fix/scratch/F-20261207-5/hashes_<name>.txt
  .venv/bin/python reviews/fix/scratch/F-20261207-5/hash_outputs.py compare <name_a> <name_b>
      prints the files whose hash differs (or that exist in only one listing), then a count

Files hashed: charts of sections 1, 2, 5, 6 and gravity, the six pages, the five takeaways.md, the facts and
results folders of those sections, the gravity results files, and the six clean files built by
scripts/t16_profile_data.py.
"""

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
GLOBS = [
    "charts/s1-*.json", "charts/s2-*.json", "charts/s5-*.json", "charts/s6-*.json", "charts/gravity-*.json",
    "content/s1.md", "content/s2.md", "content/s5.md", "content/s6.md", "content/gravity.md", "content/home.md",
    "analysis/s1/takeaways.md", "analysis/s2/takeaways.md", "analysis/s5/takeaways.md", "analysis/s6/takeaways.md",
    "analysis/gravity/takeaways.md",
    "analysis/s1/facts/*.json", "analysis/s2/facts/*.json", "analysis/s5/results/*", "analysis/s6/facts/*.json",
    "analysis/gravity/results.json", "analysis/gravity/results.md", "analysis/gravity/gravity_panel.csv",
    "analysis/gravity/dummies.json",
    "data/clean/t16_*.csv",
]


def listing() -> dict:
    out = {}
    for g in GLOBS:
        for p in sorted(ROOT.glob(g)):
            if p.is_file():
                out[str(p.relative_to(ROOT))] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def read(name: str) -> dict:
    out = {}
    for line in (HERE / f"hashes_{name}.txt").read_text(encoding="utf-8").splitlines():
        h, path = line.split("  ", 1)
        out[path] = h
    return out


def main(argv) -> int:
    if len(argv) == 2 and argv[0] == "write":
        hashes = listing()
        path = HERE / f"hashes_{argv[1]}.txt"
        path.write_text("".join(f"{h}  {p}\n" for p, h in sorted(hashes.items())), encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)} ({len(hashes)} files)")
        return 0
    if len(argv) == 3 and argv[0] == "compare":
        a, b = read(argv[1]), read(argv[2])
        diff = sorted(p for p in set(a) | set(b) if a.get(p) != b.get(p))
        for p in diff:
            state = "only in " + argv[1] if p not in b else "only in " + argv[2] if p not in a else "differs"
            print(f"{state}: {p}")
        print(f"{len(diff)} of {len(set(a) | set(b))} files differ between {argv[1]} and {argv[2]}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
