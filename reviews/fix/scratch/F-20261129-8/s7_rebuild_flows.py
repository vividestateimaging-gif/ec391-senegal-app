"""F-20261129-8 step 3: rebuild data/clean/fdi_flows_stocks.csv with the UNCTAD FDI cleaner, and nothing else.

scripts/t14_fdi/clean_fdi.py main() rebuilds five clean files and rewrites data/manifest/T1.4.csv, which this task may
not touch. This runner imports the cleaner and calls only build_flows_stocks().

  preview <label>  write the file to reviews/fix/scratch/F-20261129-8/out_<label>/ instead (the cleaner's CLEAN folder
                   is pointed there), then compare it with data/clean/fdi_flows_stocks.csv: bytes, rows, and which
                   rows differ, as sets of rows (the sort order moves rows whose row_type changes).
  write            write data/clean/fdi_flows_stocks.csv itself and print its rows, bytes and sha256 for the
                   MANIFEST row.

Reads the downloaded UNCTADstat CSV, so run isolated from the repo root:
  .venv/bin/python -I reviews/fix/scratch/F-20261129-8/s7_rebuild_flows.py preview before
"""
from __future__ import annotations

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts", "t14_fdi"))
import clean_fdi  # noqa: E402

import pandas as pd  # noqa: E402

LIVE = os.path.join(ROOT, "data", "clean", "fdi_flows_stocks.csv")


def sha(path: str) -> str:
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def compare(new: str, old: str) -> None:
    same_bytes = open(new, "rb").read() == open(old, "rb").read()
    a = pd.read_csv(old, dtype=str, keep_default_na=False)
    b = pd.read_csv(new, dtype=str, keep_default_na=False)
    print(f"bytes identical: {same_bytes}. rows old {len(a)}, new {len(b)}. columns equal: {list(a.columns) == list(b.columns)}")
    ka = a.apply(tuple, axis=1)
    kb = b.apply(tuple, axis=1)
    only_old = a[~ka.isin(set(kb))]
    only_new = b[~kb.isin(set(ka))]
    print(f"rows only in old: {len(only_old)}, only in new: {len(only_new)}")
    for name, d in (("old", only_old), ("new", only_new)):
        if len(d):
            print(f"  {name}: by unctad_code, iso3, row_type, measure, unit:")
            print(d.groupby(["unctad_code", "iso3", "row_type", "measure", "unit"]).size().to_string())
    if len(only_old) == len(only_new) and len(only_old):
        cols = [c for c in a.columns if c not in ("iso3", "row_type")]
        same_rest = sorted(map(tuple, only_old[cols].values.tolist())) == sorted(map(tuple, only_new[cols].values.tolist()))
        print(f"  changed rows differ only in iso3 and row_type (every other column identical): {same_rest}")


def main() -> None:
    mode = sys.argv[1]
    if mode == "preview":
        out = os.path.join(HERE, f"out_{sys.argv[2]}")
        os.makedirs(out, exist_ok=True)
        clean_fdi.CLEAN = out
        path, _ = clean_fdi.build_flows_stocks()
        print(f"wrote {os.path.relpath(path, ROOT)}")
        compare(path, LIVE)
    elif mode == "write":
        path, df = clean_fdi.build_flows_stocks()
        print(f"wrote {os.path.relpath(path, ROOT)}: rows {len(df)}, bytes {os.path.getsize(path)}, sha256 {sha(path)}")
    else:
        sys.exit("mode is preview <label> or write")


if __name__ == "__main__":
    main()
