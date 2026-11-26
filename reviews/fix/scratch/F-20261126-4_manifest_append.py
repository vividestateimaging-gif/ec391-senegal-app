"""F-20261126-4 scratch: append ONE row for data/clean/hs_names.csv to data/MANIFEST.csv without rewriting the file.

Run: .venv/bin/python reviews/fix/scratch/F-20261126-4_manifest_append.py           (inspect only)
     .venv/bin/python reviews/fix/scratch/F-20261126-4_manifest_append.py --append  (append the row)

Another agent (F-20261126-1) appends rows to the same manifest, so this script re-reads the file at run time, keeps
whatever line terminator the file's last line uses, and appends in binary append mode. It never rewrites the file and
it refuses to append twice.
"""
import csv
import hashlib
import io
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
MANIFEST = ROOT / "data" / "MANIFEST.csv"
CLEAN_FILE = ROOT / "data" / "clean" / "hs_names.csv"

raw = MANIFEST.read_bytes()
crlf = raw.count(b"\r\n")
lf_only = raw.count(b"\n") - crlf
last_term = b"\r\n" if raw.endswith(b"\r\n") else (b"\n" if raw.endswith(b"\n") else b"")
print(f"manifest: {len(raw)} bytes, {crlf} CRLF line ends, {lf_only} LF-only line ends, ends with {last_term!r}")
print("last line starts:", raw.rstrip(b"\r\n").rsplit(b"\n", 1)[-1][:120])
already = b"data/clean/hs_names.csv," in raw
print("hs_names row already present:", already)

n_rows = sum(1 for _ in open(CLEAN_FILE, encoding="utf-8")) - 1
sha = hashlib.sha256(CLEAN_FILE.read_bytes()).hexdigest()
notes = ("F-20261126-4 (rubric 3.3, grade report item 2(a)). Tidy HS 2002 code list for product names: code, level (2, 4, 6), "
         "parent, official name from the UN Comtrade HS 2002 classification reference (data/raw/comtrade/T1.2_comtrade_reference_H2.json, "
         "with the code prefix, indent marks and trailing period removed, name_raw keeps the published text), the CEPII BACI description "
         "for six-digit codes (data/raw/baci/product_codes_HS02_V202601.csv), and flags for which list carries the code. 98 chapters, "
         "1245 headings, 5227 subheadings (2 six-digit codes only in BACI, such as 271000, 4 only in UN Comtrade). Headings named this way "
         "in s3-top-exports and s3-top-imports, shortened mechanically by analysis/s3/common.py short_heading_name. Built by "
         f"analysis/s3/build_hs_names.py (a clean step kept in analysis/s3 because the fix task owns only that folder). sha256 {sha}")
row = ["data/clean/hs_names.csv",
       "derived from UN Comtrade HS 2002 classification reference and CEPII BACI HS02 product codes, both listed in this manifest",
       "analysis/s3/build_hs_names.py from data/raw/comtrade/T1.2_comtrade_reference_H2.json and data/raw/baci/product_codes_HS02_V202601.csv",
       "2026-11-26", str(n_rows), notes, "F-20261126-4"]
buf = io.StringIO()
csv.writer(buf, lineterminator="").writerow(row)
line = buf.getvalue()
print("row to append (first 200 chars):", line[:200])
print("row length:", len(line), "| rows value:", n_rows)

if "--append" in sys.argv:
    if already:
        sys.exit("refusing to append: a hs_names row is already in the manifest")
    term = last_term or b"\n"
    with open(MANIFEST, "ab") as fh:
        if not raw.endswith((b"\n",)):
            fh.write(term)  # the file did not end with a newline: finish the previous line first
        fh.write(line.encode("utf-8") + term)
    print("appended one row with terminator", term)
