"""Emulate scripts/t15_policy/build_blocs_facts.py's quote check without poppler.

The builder reads PDFs with pdftotext, which is not installed on this Mac, so the builder itself cannot run here.
This script loads the builder as a module, swaps its text_of() for one that reads PDFs with pypdf or pdfplumber
(HTML, xlsx and txt sources are read exactly as the builder reads them), then calls the builder's own blocs() and
facts() row lists and checks every quote with the builder's rule (collapse whitespace, then substring match).
It writes nothing to data/clean (main() is never called) and prints, per quote, whether each extractor finds it.

Usage (from the repo root):
    .venv/bin/python -I reviews/fix/scratch/F-20261129-1/emulate_builder.py .
"""
import importlib.util
import logging
import re
import sys
from pathlib import Path

import pdfplumber
from pypdf import PdfReader

logging.disable(logging.WARNING)  # pypdf and pdfminer font warnings

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
spec = importlib.util.spec_from_file_location("bbf", ROOT / "scripts/t15_policy/build_blocs_facts.py")
bbf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bbf)
ORIG_TEXT_OF = bbf.text_of

_cache = {}


def pdf_text(rel: str, how: str) -> str:
    key = (rel, how)
    if key not in _cache:
        p = bbf.RAW / rel
        if how == "pypdf":
            t = "\n".join((pg.extract_text() or "") for pg in PdfReader(str(p)).pages)
        else:
            with pdfplumber.open(str(p)) as doc:
                t = "\n".join((pg.extract_text() or "") for pg in doc.pages)
        _cache[key] = re.sub(r"\s+", " ", t)
    return _cache[key]


def rows_of(fn):
    """Call the builder's row function with verify() disabled, so every row comes back unverified."""
    saved = bbf.verify
    bbf.verify = lambda rows: rows
    try:
        return fn()
    finally:
        bbf.verify = saved


def main() -> None:
    bbf.AFCFTA_STAGE.update(bbf.afcfta_stages())
    results = []
    for table, fn in (("policy_blocs", bbf.blocs), ("policy_case_facts", bbf.facts)):
        for r in rows_of(fn):
            q = re.sub(r"\s+", " ", r["quote"])
            rel = r["source_file"]
            if rel.endswith(".pdf"):
                hits = {how: q in pdf_text(rel, how) for how in ("pypdf", "pdfplumber")}
            else:
                hits = {"builder reader": q in ORIG_TEXT_OF(rel)}
            label = r.get("fact_id") or f"{r['iso3']} {r['bloc']}"
            results.append((table, label, rel, q, hits))
    pdf_rows = [x for x in results if x[2].endswith(".pdf")]
    other = [x for x in results if not x[2].endswith(".pdf")]
    print(f"{len(results)} quoted rows: {len(pdf_rows)} from PDFs, {len(other)} from HTML, xlsx or txt")
    miss_other = [x for x in other if not all(x[4].values())]
    print(f"non-PDF quotes not found by the builder's own reader: {len(miss_other)}")
    for x in miss_other:
        print("   ", x[0], x[1], x[2], x[3][:90])
    seen = set()
    print("\nPDF quotes (deduplicated by file and quote):")
    for table, label, rel, q, hits in pdf_rows:
        if (rel, q) in seen:
            continue
        seen.add((rel, q))
        flag = "ok  " if all(hits.values()) else ("PART" if any(hits.values()) else "MISS")
        print(f"  {flag} pypdf={hits['pypdf']!s:5} pdfplumber={hits['pdfplumber']!s:5} {Path(rel).name[:38]:38} "
              f"{label[:34]:34} {q[:80]}")


if __name__ == "__main__":
    main()
