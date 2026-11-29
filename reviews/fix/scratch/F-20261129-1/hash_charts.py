"""Hash and snapshot every charts/s3-*, s7-* and gravity-* file.

Usage (from the repo root):
    .venv/bin/python reviews/fix/scratch/F-20261129-1/hash_charts.py before
    .venv/bin/python reviews/fix/scratch/F-20261129-1/hash_charts.py after

Writes <label>_hashes.json (sha256 per file) and <label>_snapshot.json (the parsed
chart JSON per file) next to this script, so compare_charts.py can diff field by field.
"""
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
PREFIXES = ("s3-", "s7-", "gravity-")


def main() -> None:
    label = sys.argv[1] if len(sys.argv) > 1 else "before"
    charts = sorted(
        p for p in (REPO / "charts").glob("*.json") if p.name.startswith(PREFIXES)
    )
    hashes = {}
    snapshot = {}
    for p in charts:
        raw = p.read_bytes()
        hashes[p.name] = hashlib.sha256(raw).hexdigest()
        snapshot[p.name] = json.loads(raw)
    (HERE / f"{label}_hashes.json").write_text(json.dumps(hashes, indent=1, sort_keys=True))
    (HERE / f"{label}_snapshot.json").write_text(
        json.dumps(snapshot, indent=1, sort_keys=True, ensure_ascii=False)
    )
    print(f"{label}: hashed {len(hashes)} chart files")
    counts = {pre: sum(1 for n in hashes if n.startswith(pre)) for pre in PREFIXES}
    print(counts)


if __name__ == "__main__":
    main()
