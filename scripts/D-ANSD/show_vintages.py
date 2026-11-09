"""D-ANSD helper: list every printed vintage of some series for a range of months.

Usage:
    .venv/bin/python -I scripts/D-ANSD/show_vintages.py data/clean/ansd_bmsce_vintages.csv <series,series> <measure> <from YYYY-MM> <to YYYY-MM>
"""
import sys

import pandas as pd

pd.set_option("display.width", 220)


def main(path, series, measure, a, b):
    v = pd.read_csv(path)
    v = v[(v.series.isin(series.split(","))) & (v.measure == measure) & (v.period_type == "month")
          & (v.period >= a) & (v.period <= b)]
    t = v.pivot_table(index=["period", "series"], columns="bulletin_period", values="value_std",
                      aggfunc="first")
    print(t.round(1).to_string())


if __name__ == "__main__":
    main(*sys.argv[1:6])
