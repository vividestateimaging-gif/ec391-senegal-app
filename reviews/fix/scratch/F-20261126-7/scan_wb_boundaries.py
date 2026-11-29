"""F-20261126-7 scratch scan: the two World Bank GVC clean files are stored at 4 decimals and their raw
zip is not on the Mac, so they cannot be re-derived here. This lists the values that section 5 displays
whose stored digits sit exactly on a display rounding boundary (a 4-decimal value ending in 50 shown at
2 decimals, or in 500 shown at 1 decimal, or in 5000 shown at 0 decimals). Only those could move if
re-derived from raw. Read-only.

Run: .venv/bin/python reviews/fix/scratch/F-20261126-7/scan_wb_boundaries.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[4]
CLEAN = ROOT / "data" / "clean"


def tail(s: str) -> str:
    return s.split(".")[1] if "." in s else ""


def on_boundary(s: str, shown_decimals: int) -> bool:
    t = tail(s)
    if len(t) != 4:
        return False
    rest = t[shown_decimals:]
    return rest == "5" + "0" * (len(rest) - 1)


def main() -> None:
    hits = []
    cy = pd.read_csv(CLEAN / "gvc_wb_country_year.csv", dtype=str, keep_default_na=False)
    # s5-forwardness-country: SEN and CIV forwardness on both tables, shown at 2 decimals
    d = cy[cy["iso3"].isin(["SEN", "CIV"]) & cy["wb_source_table"].isin(["tiva", "eora"])]
    for _, row in d.iterrows():
        if on_boundary(row["forwardness"], 2):
            hits.append(("gvc_wb_country_year forwardness (2 dp)", row["iso3"], row["year"], row["wb_source_table"], row["forwardness"]))
    # s5-sources-disagree and s5-wb-sectors-table whole-economy row: SEN shares shown at 1 decimal, levels at 0
    d = cy[(cy["iso3"] == "SEN") & cy["wb_source_table"].isin(["tiva", "eora"]) & cy["year"].isin(["2015", "2022"])]
    for _, row in d.iterrows():
        for col in ["gvc_share", "pure_backward_share", "pure_forward_share", "two_sided_share"]:
            if on_boundary(row[col], 1):
                hits.append((f"gvc_wb_country_year {col} (1 dp)", row["iso3"], row["year"], row["wb_source_table"], row[col]))
        for col in ["gross_exports", "gvc"]:
            if on_boundary(row[col], 0):
                hits.append((f"gvc_wb_country_year {col} (0 dp)", row["iso3"], row["year"], row["wb_source_table"], row[col]))
    # rank of SEN forwardness among 80 economies in 2022 rests on every economy's value, but a tie would need
    # another economy within 0.00005 of SEN's value, so only exact equality matters. Listed for completeness.
    d = cy[(cy["wb_source_table"] == "tiva") & (cy["year"] == "2022")]
    sen = d[d["iso3"] == "SEN"]["forwardness"].iloc[0]
    same = d[(d["forwardness"] == sen) & (d["iso3"] != "SEN")]
    print(f"economies with exactly SEN's 2022 OECD-table forwardness ({sen}): {len(same)}")

    sec = pd.read_csv(CLEAN / "gvc_wb_sector.csv", dtype=str, keep_default_na=False)
    d = sec[(sec["iso3"] == "SEN") & (sec["wb_source_table"] == "tiva") & (sec["year"] == "2022")]
    for _, row in d.iterrows():
        if on_boundary(row["forwardness"], 2):
            hits.append(("gvc_wb_sector forwardness (2 dp)", row["sect_name"], row["year"], row["wb_source_table"], row["forwardness"]))
        for col in ["gvc_share", "pure_backward_share", "pure_forward_share", "two_sided_share", "sector_share_of_exports"]:
            if on_boundary(row[col], 1):
                hits.append((f"gvc_wb_sector {col} (1 dp)", row["sect_name"], row["year"], row["wb_source_table"], row[col]))
        for col in ["gvc", "gross_exports"]:
            if on_boundary(row[col], 0):
                hits.append((f"gvc_wb_sector {col} (0 dp)", row["sect_name"], row["year"], row["wb_source_table"], row[col]))
    print(f"displayed World Bank values whose stored 4-decimal digits sit exactly on a display rounding boundary: {len(hits)}")
    for h in hits:
        print("  ", h)


if __name__ == "__main__":
    main()
