"""Read-only test of analysis/s7/chrono_facts.py's method: apply locate() to every row of
data/clean/policy_case_facts.csv that quotes the BCEAO chronology with a full date, and compare the date read from
the PDF layout with the row's date. Rows the method cannot read (a quote without a day and month in front, or a
quote that is not in the file as written) are listed as skipped, with the reason, not counted as passes.
Plus two entries on PDF page 86 that are not in the clean file, read in the 1999 and 2000 rows, to show the band
logic puts an entry above a border in the earlier year.

Usage (from the repo root, -I because it reads a downloaded PDF):
    .venv/bin/python -I reviews/fix/scratch/F-20261207-2/test_chrono_method.py
"""
from __future__ import annotations

import pathlib
import re
import sys

S7 = pathlib.Path(__file__).resolve().parents[4] / "analysis" / "s7"
sys.path.insert(0, str(S7))
import chrono_facts as cf  # noqa: E402
import common as c  # noqa: E402

rows = c.load("policy_case_facts.csv", dtype=str)
chrono = rows[rows["source_file"].fillna("").str.contains("Chronologie")]
first = chrono.iloc[0]
reader, texts, _ = cf.open_checked(first["source_file"], first["source_url"], first["retrieved"])
ok = bad = skipped = 0
for _, r in chrono.iterrows():
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(r["date_or_period"])) or not isinstance(r["quote"], str):
        print(f"skip {r['fact_id']}: date {r['date_or_period']!r} is not a full date or no quote")
        skipped += 1
        continue
    try:
        got = cf.locate(reader, texts, r["quote"])
    except ValueError as exc:
        print(f"skip {r['fact_id']}: {exc}")
        skipped += 1
        continue
    same = got["date"] == r["date_or_period"]
    ok += same
    bad += not same
    print(f"{'PASS' if same else 'FAIL'} {r['fact_id']}: PDF gives {got['date']} (page {got['pdf_page']}, row "
          f"{got['row']['top']} to {got['row']['bottom']}), clean row {r['date_or_period']}")

# Two entries on page 86 that the clean file does not quote, one each side of the 1999/2000 border.
for quote, want in (("Coup d'Etat militaire en Côte d'Ivoire.", 1999),
                    ("Mise en service du site intranet au siège de la BCEAO.", 2000)):
    try:
        got = cf.locate(reader, texts, quote)
        print(f"{'PASS' if got['year'] == want else 'FAIL'} page-86 control {quote[:40]!r}: year {got['year']}, "
              f"expected {want}, entry {got['entry'][:30]!r}")
    except ValueError as exc:
        print(f"skip page-86 control {quote[:40]!r}: {exc}")
print(f"\n{ok} passed, {bad} failed, {skipped} skipped, of {len(chrono)} chronology rows")
