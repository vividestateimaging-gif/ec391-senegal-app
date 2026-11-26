"""F-20261125-9: check the edited data/MANIFEST.csv against the backup.

Usage: .venv/bin/python reviews/fix/scratch/F-20261125-9/verify_edit.py
Prints PASS/FAIL per check and exits 1 on any failure. Writes verify.json next to this script.

Checks:
 1. Line endings, BOM and final newline are as in the backup (all CRLF).
 2. Same number of records, 7 fields each, same header.
 3. file, url, retrieved, rows and task are identical on every row (row order too).
 4. Only the lines listed in changes.json differ, and on them only the source or notes cell.
 5. Checksums, row counts, byte counts and dates inside every changed cell are unchanged.
 6. No semicolon or em dash left in the source or notes column of any row.
 7. Simulated data dictionary text (logic of app/src/pages/methods/DataDictionary.tsx and manifest.ts):
    0 semicolons and 0 em dashes in the text a reader sees (code elements counted apart, as the page check does).
"""
import csv
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path("/Users/caydenkhullar/Projects/ec391-senegal-app")
HERE = ROOT / "reviews/fix/scratch/F-20261125-9"
NEW = ROOT / "data/MANIFEST.csv"
OLD = HERE / "MANIFEST.before.csv"
COLS = ["file", "source", "url", "retrieved", "rows", "notes", "task"]
# Checksums, counts, dates and every number of 3 or more characters (single digits such as "2.0.0" are not counts).
TOKENS = re.compile(r"sha256[ =][0-9a-f]+|rows=\d+|bytes=\d+|\b[0-9a-f]{16,}\b|\d{4}-\d{2}-\d{2}|\b\d[\d,]{2,}\b")
fails = 0
report = {}


def check(name: str, ok: bool, detail: str = "") -> None:
    global fails
    print(f"{'PASS' if ok else 'FAIL'}  {name}{'' if ok or not detail else '  | ' + detail}")
    report[name] = {"ok": ok, "detail": detail}
    fails += 0 if ok else 1


def endings(raw: bytes) -> dict:
    crlf = raw.count(b"\r\n")
    return {"bom": raw.startswith(b"\xef\xbb\xbf"), "crlf": crlf, "bare_lf": raw.count(b"\n") - crlf,
            "bare_cr": raw.count(b"\r") - crlf, "ends_crlf": raw.endswith(b"\r\n")}


def records(raw: bytes) -> list:
    return list(csv.reader(io.StringIO(raw.decode("utf-8"), newline="")))


old_raw, new_raw = OLD.read_bytes(), NEW.read_bytes()
e_old, e_new = endings(old_raw), endings(new_raw)
check("1. line endings, BOM and final newline as in the backup", e_old == e_new and e_new["bare_lf"] == 0
      and e_new["bare_cr"] == 0 and e_new["ends_crlf"] and not e_new["bom"], f"before {e_old} after {e_new}")

r_old, r_new = records(old_raw), records(new_raw)
check("2. same record count, 7 fields each, same header",
      len(r_old) == len(r_new) and all(len(r) == 7 for r in r_new) and r_old[0] == r_new[0] == COLS,
      f"before {len(r_old)} after {len(r_new)}, field counts {Counter(len(r) for r in r_new)}")

fixed = ["file", "url", "retrieved", "rows", "task"]
diff_fixed = [(i + 1, c) for i, (a, b) in enumerate(zip(r_old, r_new)) for c in fixed if a[COLS.index(c)] != b[COLS.index(c)]]
check("3. file, url, retrieved, rows and task identical on every row, same order", not diff_fixed, str(diff_fixed[:5]))

changes = json.loads((HERE / "changes.json").read_text(encoding="utf-8"))
expected_lines = sorted({c["line"] for c in changes})
old_lines, new_lines = old_raw.split(b"\r\n"), new_raw.split(b"\r\n")
diff_lines = [i + 1 for i, (a, b) in enumerate(zip(old_lines, new_lines)) if a != b]
diff_cells = sorted({(i + 1, c) for i, (a, b) in enumerate(zip(r_old, r_new)) for c in ("source", "notes")
                     if a[COLS.index(c)] != b[COLS.index(c)]})
want_cells = sorted({(c["line"], c["column"]) for c in changes})
check("4. only the planned lines differ, and only in their source or notes cell",
      len(old_lines) == len(new_lines) and diff_lines == expected_lines and diff_cells == want_cells,
      f"{len(diff_lines)} lines differ, planned {len(expected_lines)}")

tok_bad = []
for line, col in want_cells:
    a, b = r_old[line - 1][COLS.index(col)], r_new[line - 1][COLS.index(col)]
    ta, tb = TOKENS.findall(a), TOKENS.findall(b)
    if ta != tb:
        tok_bad.append((line, col, ta, tb))
check("5. checksums, row and byte counts and dates inside changed cells unchanged", not tok_bad, str(tok_bad[:3]))

punct = {c: {"semicolon": sum(r[COLS.index(c)].count(";") for r in r_new[1:]),
             "em dash": sum(r[COLS.index(c)].count("—") for r in r_new[1:]),
             "en dash (info)": sum(r[COLS.index(c)].count("–") for r in r_new[1:])} for c in COLS}
report["punctuation by column after"] = punct
print("      after, by column:", json.dumps(punct))
check("6. no semicolon or em dash in the source or notes column",
      all(punct[c]["semicolon"] == 0 and punct[c]["em dash"] == 0 for c in ("source", "notes")))

# 7. What the dictionary shows. Web rows: Source cell, group summary names, link text, Rows, Notes.
# Code rows: "What it holds" (notes or source) as text, "Made by" inside <code>.
WEB = re.compile(r"^https?://", re.I)
SCRIPT_PATH = re.compile(r"\b(?:scripts|analysis)/[\w./-]+\.py\b")


def short_url(url: str) -> str:
    u = urlsplit(url)
    host = u.hostname or ""
    if host.startswith("www."):
        host = host[4:]
    parts = [p for p in u.path.split("/") if p]
    last = unquote(parts[-1]) if parts else ""
    text = f"{host}/…/{last}" if last else host
    return text[:57] + "…" if len(text) > 60 else text


seen_text, seen_code = Counter(), Counter()
for r in r_new[1:]:
    d = dict(zip(COLS, (x.strip() for x in r)))
    source = d["source"] or "Source not given"
    if WEB.match(d["url"]):
        texts = [source, short_url(d["url"]), d["rows"], d["notes"]]
        codes = [d["file"]]
    else:
        texts = [d["notes"] or source, d["rows"]]
        made = d["url"] if d["url"] and d["url"] != "(local)" else (
            (SCRIPT_PATH.search(source) or SCRIPT_PATH.search(d["notes"]) or [None])[0] or source)
        codes = [d["file"], made]
    for t in texts:
        seen_text["semicolon"] += t.count(";")
        seen_text["em dash"] += t.count("—")
    for t in codes:
        seen_code["semicolon"] += t.count(";")
        seen_code["em dash"] += t.count("—")
report["simulated page text"] = dict(seen_text)
report["simulated page code elements"] = dict(seen_code)
print(f"      simulated dictionary text: {dict(seen_text)}  code elements: {dict(seen_code)}")
check("7. simulated dictionary text has 0 semicolons and 0 em dashes",
      seen_text["semicolon"] == 0 and seen_text["em dash"] == 0)

(HERE / "verify.json").write_text(json.dumps(report, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"\n{fails} check(s) failed" if fails else "\nall checks passed")
sys.exit(1 if fails else 0)
