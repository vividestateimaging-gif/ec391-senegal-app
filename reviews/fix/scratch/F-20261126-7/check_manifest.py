"""F-20261126-7 scratch: confirm data/MANIFEST.csv still parses, every row has 7 fields, and the
gvc_export_crosscheck.csv row carries the sha256 of the file on disk. Read-only.

Run: .venv/bin/python reviews/fix/scratch/F-20261126-7/check_manifest.py
"""
import csv
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def main() -> int:
    with (ROOT / "data" / "MANIFEST.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    header, body = rows[0], rows[1:]
    bad = [i + 2 for i, r in enumerate(body) if len(r) != len(header)]
    print(f"header fields: {len(header)} {header}")
    print(f"data rows: {len(body)}, rows with a wrong field count: {bad}")
    target = "data/clean/gvc_export_crosscheck.csv"
    hits = [r for r in body if r[0] == target]
    print(f"rows for {target}: {len(hits)}")
    ok = len(hits) == 1 and not bad
    if hits:
        r = dict(zip(header, hits[0]))
        sha = hashlib.sha256((ROOT / target).read_bytes()).hexdigest()
        in_note = sha in r["notes"]
        n_lines = sum(1 for _ in (ROOT / target).open(encoding="utf-8")) - 1
        print(f"  retrieved {r['retrieved']}, rows column {r['rows']}, file data rows {n_lines}, task {r['task']}")
        print(f"  sha256 on disk {sha}")
        print(f"  sha256 in notes: {'yes' if in_note else 'NO'}")
        ok = ok and in_note and str(n_lines) == r["rows"]
    print("manifest check:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
