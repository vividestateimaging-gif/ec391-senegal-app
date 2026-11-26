"""Read-only: how UNCTAD's WIR 2026 annex tables 05 (net M&A value) and 07 (net M&A number) mark Senegal's cells, and
what the table's own footnotes say a dash means. Prints only.

Run from the repo root (raw file is downloaded data, so -I):
.venv/bin/python -I reviews/fix/scratch/F-20261125-18/peek_wir_ma.py data/raw/unctad_wir/wir26_tab05.xlsx data/raw/unctad_wir/wir26_tab07.xlsx
"""
import sys

import openpyxl


def main() -> None:
    for path in sys.argv[1:]:
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        ws = wb[wb.sheetnames[0]]
        rows = list(ws.iter_rows(values_only=True))
        print("=====", path, "sheet", wb.sheetnames[0], "rows", len(rows))
        header = None
        for i, r in enumerate(rows):
            cells = [x for x in r if x is not None]
            if any(isinstance(x, (int, float)) and 1990 <= x <= 2030 for x in cells) and header is None and len(cells) > 10:
                header = (i, r)
            if any(isinstance(x, str) and x.strip() == "Senegal" for x in r):
                print("header row", header[0] if header else None, [x for x in (header[1] if header else ())])
                print("Senegal row", i, list(r))
        # footnotes: text cells after the data, and any cell mentioning a dash or "zero"
        for i, r in enumerate(rows):
            for x in r:
                if isinstance(x, str) and any(w in x.lower() for w in ("dash", "zero", "negligible", "not available",
                                                                        "note", "source")):
                    print("text row", i, repr(x[:300]))


if __name__ == "__main__":
    main()
