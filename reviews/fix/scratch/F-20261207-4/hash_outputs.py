"""Snapshot or compare SHA-256 hashes of every file analysis/s3/run_all.py writes.

Usage:
  .venv/bin/python reviews/fix/scratch/F-20261207-4/hash_outputs.py snapshot <name>
      writes reviews/fix/scratch/F-20261207-4/hashes-<name>.txt
  .venv/bin/python reviews/fix/scratch/F-20261207-4/hash_outputs.py compare <name-a> <name-b>
      prints the files whose hashes differ, exit 1 if any differ
Standard library only.
"""

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent


def outputs():
    files = sorted((ROOT / "charts").glob("s3-*.json"))
    files += sorted((ROOT / "analysis" / "s3" / "facts").glob("*.json"))
    for name in ("facts.json", "takeaways.md", "page_draft.md"):
        files.append(ROOT / "analysis" / "s3" / name)
    return files


def snapshot(name):
    lines = []
    for f in outputs():
        digest = hashlib.sha256(f.read_bytes()).hexdigest()
        lines.append("%s  %s" % (digest, f.relative_to(ROOT)))
    out = HERE / ("hashes-%s.txt" % name)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote", out.relative_to(ROOT), "with", len(lines), "files")


def load(name):
    out = HERE / ("hashes-%s.txt" % name)
    result = {}
    for line in out.read_text(encoding="utf-8").splitlines():
        digest, rel = line.split("  ", 1)
        result[rel] = digest
    return result


def compare(a, b):
    ha, hb = load(a), load(b)
    differ = sorted(set(k for k in set(ha) | set(hb) if ha.get(k) != hb.get(k)))
    for k in differ:
        print("differs:", k)
    print("%d files compared, %d differ" % (len(set(ha) | set(hb)), len(differ)))
    return 1 if differ else 0


if __name__ == "__main__":
    if sys.argv[1] == "snapshot":
        snapshot(sys.argv[2])
    elif sys.argv[1] == "compare":
        sys.exit(compare(sys.argv[2], sys.argv[3]))
