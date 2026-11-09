"""D-ANSD helper: wide view of the main monthly series (billion FCFA or tonnes).

Usage:
    .venv/bin/python -I scripts/D-ANSD/show_series.py data/clean/ansd_bmsce_monthly.csv <measure> <from YYYY-MM>
"""
import sys

import pandas as pd

pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 200)


def main(path, measure, start):
    d = pd.read_csv(path)
    d = d[(d.measure == measure) & (d.period >= start)]
    w = d.pivot_table(index="period", columns="series", values="value_std", aggfunc="first")
    if measure == "value":
        w["crude_share_of_exports_pct"] = 100 * w.exports_crude_oil / w.exports_total
        w["crude_plus_lng_share_pct"] = 100 * (w.exports_crude_oil.fillna(0) + w.exports_lng.fillna(0)) / w.exports_total
        w["hs27_share_pct"] = 100 * w.exports_hs27_mineral_fuels / w.exports_total
    print(w.round(1).to_string())


if __name__ == "__main__":
    main(*sys.argv[1:4])
