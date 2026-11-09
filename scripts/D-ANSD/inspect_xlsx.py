"""D-ANSD helper: show sheets, sizes and the first rows of an xlsx file.

Usage:
    .venv/bin/python -I scripts/D-ANSD/inspect_xlsx.py <xlsx> [nrows] [filter]
"""
import sys

import openpyxl


def main():
    path = sys.argv[1]
    nrows = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    filt = sys.argv[3].lower() if len(sys.argv) > 3 else ""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    for ws in wb.worksheets:
        print("=== sheet", repr(ws.title), "max_row", ws.max_row, "max_col", ws.max_column)
        for i, row in enumerate(ws.iter_rows(values_only=True), 1):
            cells = ["" if c is None else str(c) for c in row]
            line = " | ".join(cells[:16])
            if filt:
                if filt in line.lower():
                    print(i, line[:400])
            elif i <= nrows:
                print(i, line[:400])


if __name__ == "__main__":
    main()
