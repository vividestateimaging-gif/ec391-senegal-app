"""F-20261126-7 scratch check: re-derive every export-coverage ratio from the raw files at full
precision and compare with (a) a chart file s5-export-coverage.json, (b) the coverage stats in
analysis/s5/results/sources.json, (c) the cover() and gap-check numbers, and (d) the clean file.

Independent of scripts/t13_gvc/build_gvc.py and analysis/s5/common.py (reads raw with pandas and json).

Run: .venv/bin/python reviews/fix/scratch/F-20261126-7/compare_raw.py <chart.json> <sources.json> <clean crosscheck.csv>
"""
import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[4]
RAW = ROOT / "data" / "raw"
FOUR = ["SEN", "CIV", "GHA", "MLI"]
TIVA = "OECD TiVA 2025 edition"
EORA = "UNCTAD-Eora GVC database (2018 update rev0323)"


def r(x, nd):
    """Same rounding as analysis/s5/common.py _round."""
    v = float(round(float(x), nd))
    return 0.0 if v == 0 else v


def raw_ratios():
    # WDI exports, current US$ -> USD million
    j = json.loads((RAW / "worldbank" / "t13_wdi_NE.EXP.GNFS.CD_1990-2024.json").read_text())
    wdi = {(d["countryiso3code"], int(d["date"])): d["value"] / 1e6 for d in j[1] if d["value"] is not None}
    # TiVA gross exports EXGR, USD million (UNIT_MULT 6)
    lv = pd.read_csv(RAW / "oecd_tiva" / "tiva2025_mainlv_total_allareas.csv")
    lv = lv[(lv["MEASURE"] == "EXGR") & lv["REF_AREA"].isin(FOUR)]
    assert set(lv["UNIT_MULT"]) == {6}
    tiva = {(a, int(y)): float(v) for a, y, v in zip(lv["REF_AREA"], lv["TIME_PERIOD"], lv["OBS_VALUE"])}
    # Eora VA_exp (= gross exports), thousand USD -> USD million. Country names -> codes via the sector file.
    s = pd.read_csv(RAW / "unctad_eora_gvc" / "share_of_FVA_by_sector.csv", header=None, skiprows=1).iloc[:, :2]
    n2c = dict(s.drop_duplicates().values)
    m = pd.read_csv(RAW / "unctad_eora_gvc" / "Database_GVC_2018update_rev0323.csv", index_col=0)
    eora = {}
    for name, row in m.iterrows():
        code = n2c.get(name)
        if code not in FOUR:
            continue
        for col, val in row.items():
            if str(col).startswith("VA_exp"):
                eora[(code, int(str(col)[-4:]))] = float(val) / 1000.0
    out = {}
    for (c, y), gx in tiva.items():
        if (c, y) in wdi:
            out[(TIVA, c, y)] = (gx, wdi[(c, y)], gx / wdi[(c, y)] * 100.0)
    for (c, y), gx in eora.items():
        if (c, y) in wdi:
            out[(EORA, c, y)] = (gx, wdi[(c, y)], gx / wdi[(c, y)] * 100.0)
    return out


def main(chart_path, sources_path, clean_path):
    raw = raw_ratios()
    print(f"raw ratios derived: {len(raw)} (source, iso3, year) cells")
    for key in [(EORA, "SEN", 2001), (TIVA, "CIV", 2002), (EORA, "CIV", 1992), (EORA, "MLI", 1994)]:
        print(f"  raw {key}: ratio {raw[key][2]:.4f} -> shown at 1 decimal {r(raw[key][2], 1)}")

    # (a) chart points
    chart = json.loads(Path(chart_path).read_text())
    bad = 0
    n = 0
    for s in chart["data"]["series"]:
        src = TIVA if "TiVA" in s["name"] else EORA
        for x, y in zip(s["x"], s["y"]):
            n += 1
            exp = r(raw[(src, s["iso3"], int(x))][2], 1)
            if exp != y:
                bad += 1
                print(f"  MISMATCH chart {s['name']} {x}: shown {y}, raw {raw[(src, s['iso3'], int(x))][2]:.4f} -> {exp}")
    print(f"(a) {chart_path}: {n} points, {bad} differ from round(raw, 1)")

    # (b) stats in sources.json
    res = json.loads(Path(sources_path).read_text())
    cov = res["coverage"]
    bad_b = 0
    for src, label in [(TIVA, "tiva"), (EORA, "eora")]:
        for c in FOUR:
            vals = {y: v[2] for (s_, c_, y), v in raw.items() if s_ == src and c_ == c}
            if label == "eora":
                vals = {y: v for y, v in vals.items() if y <= 2015}
            if not vals:
                continue
            ys = sorted(vals)
            got = cov.get(f"{c}_{label}")
            exp = {"min": r(min(vals.values()), 1), "max": r(max(vals.values()), 1),
                   "mean": r(sum(vals.values()) / len(vals), 1), "last_year": ys[-1], "last": r(vals[ys[-1]], 1)}
            ok = got == exp
            bad_b += 0 if ok else 1
            print(f"  {'ok  ' if ok else 'DIFF'} {c}_{label}: results {got} vs raw {exp}")
    print(f"(b) coverage stats: {bad_b} differ")

    # (c) cover() in s5-sources-disagree and the gap check (Eora exports / WDI, WDI level) for 2015 and 2022
    dis = res["disagree"]
    checks = [
        ("tiva_overlap cover", dis["tiva_overlap"]["cover"], r(raw[(TIVA, "SEN", 2015)][2], 1)),
        ("eora_overlap cover", dis["eora_overlap"]["cover"], r(raw[(EORA, "SEN", 2015)][2], 1)),
    ]
    gold = res["gold_check"]
    for c in FOUR:
        checks.append((f"gap {c} eora_pct_wdi", gold[c]["eora_pct_wdi"], r(raw[(EORA, c, 2015)][2], 1)))
        checks.append((f"gap {c} wdi_exports r1", gold[c]["wdi_exports"], r(raw[(EORA, c, 2015)][1], 1)))
        checks.append((f"gap {c} wdi_exports r0 (table)", r(gold[c]["wdi_exports"], 0), r(raw[(EORA, c, 2015)][1], 0)))
    bad_c = 0
    for label, got, exp in checks:
        ok = got == exp
        bad_c += 0 if ok else 1
        print(f"  {'ok  ' if ok else 'DIFF'} {label}: results {got} vs raw {exp}")
    print(f"(c) sources-disagree and gap-check numbers: {bad_c} differ")

    # (d) clean file: does rounding the stored value once give the same as rounding raw once? all rows, 1 and 2 decimals
    cc = pd.read_csv(clean_path, keep_default_na=False, na_values=[""])
    bad_d1 = bad_d2 = 0
    n_d = 0
    for _, row in cc.iterrows():
        key = (row["source"], row["iso3"], int(row["year"]))
        if key not in raw or pd.isna(row["ratio_to_wdi_pct"]):
            continue
        n_d += 1
        if r(row["ratio_to_wdi_pct"], 1) != r(raw[key][2], 1):
            bad_d1 += 1
            print(f"  clean-vs-raw at 1 decimal: {key} stored {row['ratio_to_wdi_pct']} raw {raw[key][2]:.6f}")
        if r(row["ratio_to_wdi_pct"], 2) != r(raw[key][2], 2):
            bad_d2 += 1
            print(f"  clean-vs-raw at 2 decimals (not displayed anywhere in s5): {key} stored {row['ratio_to_wdi_pct']} raw {raw[key][2]:.6f}")
    print(f"(d) {clean_path}: {n_d} four-peer rows with a ratio, {bad_d1} differ from raw at 1 decimal, {bad_d2} at 2 decimals")
    return 1 if (bad or bad_b or bad_c or bad_d1) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2], sys.argv[3]))
