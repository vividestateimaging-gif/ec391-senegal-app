"""Update the one data/MANIFEST.csv row of data/clean/t16_timeline_events.csv after the E12 rebuild (F-20261207-5).

Usage (from the repo root): .venv/bin/python reviews/fix/scratch/F-20261207-5/update_manifest_row.py [--dry-run]

Changes only that row: the old sha256 becomes the file's current sha256, one rebuild sentence goes in before
" sha256 ", and F-20261207-5 is added to the task column. Every other byte of the manifest is kept (CRLF line ends
included). Stops if the row is not found exactly once, if the rows count is not the file's row count, or if more
than one line would change. Safe to run twice: a second run finds the new sha256 already in place and stops.
"""

import csv
import hashlib
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
MANIFEST = ROOT / "data" / "MANIFEST.csv"
TARGET = "data/clean/t16_timeline_events.csv"
TASK = "F-20261207-5"
NOTE = ("Rebuilt 2026-12-08 by F-20261207-5 (Cayden's decision 3 of Dec 1, DF3, which reverses G3.1): BCEAO's March "
        "2026 monetary policy report (data/raw/bceao/T1.6/bceao_rpm_2026_03.pdf) is again an E12 source, next to "
        "BCEAO's 2024 balance of payments report, ANSD's May 2026 bulletin and the World Bank CPF FY20-24. The script "
        "checks its quote and its pinpoint (paragraph 112, PDF page 44), and E12's source_names column carries the "
        "pinpoint. E12's retrieved column stays 2026-11-09. Only the E12 row changed, the other five T1.6 clean files "
        "are byte-identical.")


def main(argv) -> int:
    dry = "--dry-run" in argv
    raw = MANIFEST.read_bytes()
    text = raw.decode("utf-8")
    lines = text.split("\r\n")
    hits = [i for i, line in enumerate(lines) if line.startswith(TARGET + ",")]
    if len(hits) != 1:
        sys.exit(f"expected one manifest row for {TARGET}, found {len(hits)}")
    i = hits[0]
    old = lines[i]
    row = next(csv.reader(io.StringIO(old)))
    new_sha = hashlib.sha256((ROOT / TARGET).read_bytes()).hexdigest()
    m = re.search(r"sha256 ([0-9a-f]{64})", row[5])
    if not m:
        sys.exit("no sha256 in the row's notes")
    if m.group(1) == new_sha:
        sys.exit("the row already carries the current sha256, nothing to do")
    n_rows = sum(1 for _ in csv.reader(io.StringIO((ROOT / TARGET).read_text(encoding="utf-8")))) - 1
    if str(n_rows) != row[4]:
        sys.exit(f"rows column says {row[4]} but the file has {n_rows} rows")
    if '"' in NOTE:
        sys.exit("the note must not contain a double quote")
    old_notes = row[5]
    new_notes = old_notes.replace(f" sha256 {m.group(1)}", f" {NOTE} sha256 {new_sha}")
    if new_notes == old_notes or old.count(old_notes) != 1 or old.count(row[6]) != 1 or not old.endswith("," + row[6]):
        sys.exit("could not place the note and the new sha256 exactly once")
    new = old.replace(old_notes, new_notes)
    new = new[: -len(row[6])] + row[6] + ";" + TASK
    if TASK in row[6]:
        sys.exit("task column already lists this task")
    check = next(csv.reader(io.StringIO(new)))
    if check[:5] != row[:5] or check[5] != new_notes or check[6] != row[6] + ";" + TASK or len(check) != 7:
        sys.exit("the rewritten row does not parse back as intended")
    lines[i] = new
    out = "\r\n".join(lines)
    changed = [k for k, (a, b) in enumerate(zip(text.split("\r\n"), out.split("\r\n"))) if a != b]
    if changed != [i] or len(out.split("\r\n")) != len(lines):
        sys.exit(f"more than one line would change: {changed}")
    print(f"row {i + 1}: sha256 {m.group(1)[:12]}... -> {new_sha[:12]}..., task column {row[6]} -> {check[6]}")
    if dry:
        print("dry run, nothing written")
        return 0
    if MANIFEST.read_bytes() != raw:
        sys.exit("MANIFEST.csv changed while this script ran, run it again")
    MANIFEST.write_bytes(out.encode("utf-8"))
    print(f"wrote {MANIFEST.relative_to(ROOT)} (one line changed)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
