"""F-20261125-9: reword the semicolons and em dashes in the source and notes text of data/MANIFEST.csv.

Usage: .venv/bin/python reviews/fix/scratch/F-20261125-9/apply_edit.py

Edits data/MANIFEST.csv in place by exact substring replacement on the expected lines only, so every other byte
(CRLF line endings, quoting, URLs, file names, checksums, row counts, task ids) stays as it was. Stops without
writing if the file is not the one backed up (MANIFEST.before.csv), if an old text is missing or also found on other
lines, or if a changed line would parse differently anywhere outside its source or notes cell.
Writes changes.json (line, file, column, old cell, new cell) next to this script.
"""
import csv
import io
import json
import sys
from pathlib import Path

ROOT = Path("/Users/caydenkhullar/Projects/ec391-senegal-app")
HERE = ROOT / "reviews/fix/scratch/F-20261125-9"
MANIFEST = ROOT / "data/MANIFEST.csv"
BACKUP = HERE / "MANIFEST.before.csv"
COLS = ["file", "source", "url", "retrieved", "rows", "notes", "task"]

# (column, old text, new text, file prefix every hit must have, expected line numbers)
RULES = [
    # MIME type in words: the media type and its version parameter stay readable. The exact header string is
    # still in scripts/t14_fdi/pull_fdi.py line 37 (IMF_CSV).
    ("notes", "Accept header: application/vnd.sdmx.data+csv;version=2.0.0.",
     "Accept header: application/vnd.sdmx.data+csv with version=2.0.0 (SDMX-CSV 2.0.0).",
     "data/raw/imf/", [226, 227, 229, 230]),
    # Two statements, so a full stop. "WDI last updated YYYY-MM-DD" is kept word for word (s1 parses that phrase).
    ("notes", "All economies and aggregates; WDI last updated",
     "All economies and aggregates. WDI last updated",
     "data/raw/wdi_tariffs/", list(range(278, 300))),
    ("notes", "Full RTA list export; sheets AllRTAs and RTA Changes.",
     "Full RTA list export with sheets AllRTAs and RTA Changes.",
     "data/raw/wto_rta/", [307]),
    # Field already quoted (it has commas), so the new comma needs no quoting change.
    ("source", "(US government, official; not on approved list)",
     "(US government, official, not on approved list)",
     "data/raw/us_gov_agoa/", list(range(372, 381))),
    # Two publishers. Parentheses keep "via FAOLEX" with the Journal officiel only. No comma, so the field stays
    # unquoted as before.
    ("source", "Journal officiel du Senegal via FAOLEX; AfCFTA Council of Ministers",
     "Journal officiel du Senegal (via FAOLEX) and AfCFTA Council of Ministers",
     "data/raw/sez_official/", list(range(398, 404))),
    # Paper title: the cover prints an em dash between title and subtitle, the IMF eLibrary a spaced hyphen.
    # A colon is the usual title-subtitle separator in a reference. Every word stays the same.
    ("source", "Low-Income Countries—The Role of Structural Transformation",
     "Low-Income Countries: The Role of Structural Transformation",
     "data/raw/imf/datamapper/", [543, 544]),
]


def parse(line: str) -> list[str]:
    recs = list(csv.reader(io.StringIO(line, newline="")))
    if len(recs) != 1:
        raise ValueError(f"line does not parse to one record: {line[:80]!r}")
    return recs[0]


def stop(msg: str) -> None:
    print(f"STOP, nothing written: {msg}")
    sys.exit(1)


def main() -> None:
    raw = MANIFEST.read_bytes()
    if raw != BACKUP.read_bytes():
        stop("data/MANIFEST.csv differs from MANIFEST.before.csv (changed since the backup, or already edited)")
    text = raw.decode("utf-8")
    lines = text.split("\r\n")
    if lines[-1] != "" or any("\r" in l or "\n" in l for l in lines):
        stop("unexpected line endings")
    changes = []
    for col, old, new, prefix, expected in RULES:
        ci = COLS.index(col)
        found = [i + 1 for i, l in enumerate(lines) if old in l]
        if found != expected:
            stop(f"{old!r} found on lines {found}, expected {expected}")
        for n in found:
            line = lines[n - 1]
            f_old = parse(line)
            if len(f_old) != len(COLS) or not f_old[0].startswith(prefix):
                stop(f"line {n}: {len(f_old)} fields, file {f_old[0]!r} (expected prefix {prefix})")
            if line.count(old) != 1 or f_old[ci].count(old) != 1:
                stop(f"line {n}: old text not exactly once in the {col} cell")
            new_line = line.replace(old, new)
            f_new = parse(new_line)
            if len(f_new) != len(COLS):
                stop(f"line {n}: {len(f_new)} fields after the edit")
            for j, name in enumerate(COLS):
                want = f_old[j].replace(old, new) if j == ci else f_old[j]
                if f_new[j] != want:
                    stop(f"line {n}: column {name} would change unexpectedly")
            lines[n - 1] = new_line
            changes.append({"line": n, "file": f_old[0], "column": col, "old": f_old[ci], "new": f_new[ci]})
    MANIFEST.write_bytes("\r\n".join(lines).encode("utf-8"))
    (HERE / "changes.json").write_text(json.dumps(changes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"edited {len(changes)} cells on {len({c['line'] for c in changes})} lines of data/MANIFEST.csv")
    for col, old, new, prefix, expected in RULES:
        print(f"  {col:<6} lines {expected[0]}-{expected[-1]} ({len(expected)}): {old!r} -> {new!r}")


if __name__ == "__main__":
    main()
