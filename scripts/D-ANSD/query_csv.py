"""D-ANSD helper: print selected columns of CSV rows that match simple filters.

Usage:
    .venv/bin/python -I scripts/D-ANSD/query_csv.py <csv> <col1,col2,...> [col=value | col~substring | col! (non-empty)] ...
"""
import sys

import pandas as pd

pd.set_option("display.width", 250)
pd.set_option("display.max_colwidth", 200)
pd.set_option("display.max_rows", 500)


def main(path, cols, *filters):
    d = pd.read_csv(path, dtype=str, keep_default_na=False)
    for f in filters:
        if f.endswith("!"):
            d = d[d[f[:-1]] != ""]
        elif "~" in f:
            c, v = f.split("~", 1)
            d = d[d[c].str.contains(v, regex=False)]
        else:
            c, v = f.split("=", 1)
            d = d[d[c] == v]
    print(d[cols.split(",")].to_string(index=False))


if __name__ == "__main__":
    main(*sys.argv[1:])
