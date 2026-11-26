"""F-20261125-9 scratch: hash chart files and clean data, save or compare.

Usage:
  .venv/bin/python reviews/fix/scratch/F-20261125-9/hash_outputs.py save <name>
  .venv/bin/python reviews/fix/scratch/F-20261125-9/hash_outputs.py compare <name>

Hashes (sha256) every file in charts/, data/clean/ and content/. "save" writes
hashes-<name>.json in this folder (refuses to overwrite). "compare" prints which
files changed, appeared or disappeared since that save, split into s6 (rebuilt
by another agent this round) and everything else. Writes nothing else.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path("/Users/caydenkhullar/Projects/ec391-senegal-app")
HERE = ROOT / "reviews/fix/scratch/F-20261125-9"
DIRS = ["charts", "data/clean", "content"]


def hashes() -> dict:
    out = {}
    for d in DIRS:
        for p in sorted((ROOT / d).rglob("*")):
            if p.is_file():
                out[str(p.relative_to(ROOT))] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def is_s6(path: str) -> bool:
    name = Path(path).name
    return name.startswith("s6-") or name == "s6.md"


def main() -> int:
    mode, name = sys.argv[1], sys.argv[2]
    target = HERE / f"hashes-{name}.json"
    now = hashes()
    if mode == "save":
        if target.exists():
            print(f"{target} exists, not overwritten")
            return 1
        target.write_text(json.dumps(now, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        n_charts = sum(1 for k in now if k.startswith("charts/"))
        print(f"saved {len(now)} hashes ({n_charts} in charts/) to {target}")
        return 0
    before = json.loads(target.read_text(encoding="utf-8"))
    changed = sorted(k for k in now if k in before and now[k] != before[k])
    added = sorted(k for k in now if k not in before)
    removed = sorted(k for k in before if k not in now)
    for label, keep in (("outside s6", lambda k: not is_s6(k)), ("s6 only", is_s6)):
        c = [k for k in changed if keep(k)]
        a = [k for k in added if keep(k)]
        r = [k for k in removed if keep(k)]
        total = sum(1 for k in before if keep(k))
        print(f"{label}: {total} files before, {len(c)} changed, {len(a)} added, {len(r)} removed")
        for k in c:
            print(f"   changed {k}")
        for k in a:
            print(f"   added   {k}")
        for k in r:
            print(f"   removed {k}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
