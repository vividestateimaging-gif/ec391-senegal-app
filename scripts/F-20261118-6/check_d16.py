"""F-20261118-6 (Gate 2, D16): read-only checks for the two data fixes.

Run from anywhere:
    .venv/bin/python -I scripts/F-20261118-6/check_d16.py

Prints, and writes nothing:
  1. Data rows (header excluded), bytes and sha256 of the six data/clean/gvc_* files, counted
     two ways (csv module and pandas), plus each file's coverage by source for the manifest notes.
  2. The same count for four clean files already in the manifest, to confirm the convention
     (manifest "rows" = data rows, header excluded).
  3. Line endings, BOM and trailing newline of data/MANIFEST.csv and three part files, a
     byte-exact round trip of the manifest through csv.writer (proves an append with the same
     writer keeps the quoting style), and any data/clean/gvc_* rows already present.
  4. The t18 crude_2709_tonnes rows against the raw Comtrade JSON each row names (netWgt) and
     against ANSD's printed net weights (data/clean/ansd_bmsce_monthly.csv, tonnes).
"""
import csv
import hashlib
import io
import json
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
MANIFEST = ROOT / "data" / "MANIFEST.csv"
PARTS = [ROOT / "data" / "manifest" / n for n in ("D-ANSD.csv", "T2.9.csv", "T1.3.csv")]
OWN_PART = ROOT / "data" / "manifest" / "F-20261118-6.csv"  # written by apply_d16.py

GVC = ["gvc_country_year.csv", "gvc_sector.csv", "gvc_tiva_forward_by_foreign_industry.csv",
       "gvc_export_crosscheck.csv", "gvc_wb_country_year.csv", "gvc_wb_sector.csv"]
# rows as already written in data/MANIFEST.csv, to confirm what "rows" means there
KNOWN = {"ansd_bmsce_monthly.csv": 806, "s9_case_timeline.csv": 20,
         "t18_case_study_quick_metrics.csv": 239, "policy_bits.csv": 44}


def csv_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return sum(1 for _ in csv.reader(f)) - 1


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def endings(path):
    b = path.read_bytes()
    crlf = b.count(b"\r\n")
    return {"bytes": len(b), "crlf": crlf, "bare_lf": b.count(b"\n") - crlf, "bare_cr": b.count(b"\r") - crlf,
            "bom": b.startswith(b"\xef\xbb\xbf"), "ends_with_newline": b.endswith(b"\n"), "tail": b[-12:]}


def section(title):
    print("\n" + "=" * 100 + "\n" + title + "\n" + "=" * 100)


def gvc_files():
    section("1. The six data/clean/gvc_* files")
    for name in GVC:
        p = CLEAN / name
        n_csv = csv_rows(p)
        df = pd.read_csv(p, low_memory=False)
        print(f"\n{name}: rows csv={n_csv} pandas={len(df)} {'OK' if n_csv == len(df) else 'MISMATCH'}, "
              f"bytes={p.stat().st_size}, sha256={sha256(p)}")
        print("  columns:", ", ".join(df.columns))
        key = "wb_source_table" if "wb_source_table" in df.columns else "source"
        for k, g in df.groupby(key, dropna=False):
            iso = sorted(g["iso3"].dropna().unique())
            yrs = f"{int(g['year'].min())}-{int(g['year'].max())}"
            shown = " ".join(iso) if len(iso) <= 12 else f"{len(iso)} codes"
            extra = ""
            if key == "wb_source_table":
                extra = f" | source column: {sorted(g['source'].unique())}"
            print(f"  [{key}={k}] rows={len(g)} iso3={len(iso)} ({shown}) years={yrs}{extra}")
        if "data_status" in df.columns:
            print("  data_status:", dict(Counter(df["data_status"].fillna(""))))
        if "quality_flag" in df.columns:
            print("  quality_flag:", dict(Counter(df["quality_flag"].fillna(""))))


def known_rows():
    section("2. Convention check: manifest rows = data rows, header excluded")
    for name, listed in KNOWN.items():
        n = csv_rows(CLEAN / name)
        print(f"  {name}: counted {n}, manifest says {listed}: {'same' if n == listed else 'DIFFERENT'}")


def manifest():
    section("3. data/MANIFEST.csv and part files: line endings, quoting, existing gvc rows")
    for p in [MANIFEST] + PARTS:
        print(f"  {p.relative_to(ROOT)}: {endings(p)}")
    raw = MANIFEST.read_bytes()
    text = raw.decode("utf-8")
    recs = list(csv.reader(io.StringIO(text, newline="")))
    print(f"  records incl. header: {len(recs)}, header: {recs[0]}")
    print(f"  field counts: {dict(Counter(len(r) for r in recs))}")
    term = "\r\n" if raw.count(b"\r\n") and raw.count(b"\n") == raw.count(b"\r\n") else "\n"
    buf = io.StringIO(newline="")
    csv.writer(buf, lineterminator=term).writerows(recs)
    same = buf.getvalue().encode("utf-8") == raw
    print(f"  round trip with csv.writer(QUOTE_MINIMAL, lineterminator={term!r}) is byte-identical: {same}")
    gvc = [r for r in recs[1:] if r[0].startswith("data/clean/gvc_")]
    print(f"  data/clean/gvc_* rows already in the manifest: {len(gvc)}")
    for r in gvc:
        print("   ", r[0], r[-1])
    if OWN_PART.exists():
        print(f"  {OWN_PART.relative_to(ROOT)}: {endings(OWN_PART)}")
        part = list(csv.reader(io.StringIO(OWN_PART.read_bytes().decode("utf-8"), newline="")))
        print(f"  part file header ok: {part[0] == recs[0]}, its rows equal the manifest's gvc rows: {part[1:] == gvc}")
        print(f"  manifest gvc rows are the last {len(gvc)} records: {recs[-len(gvc):] == gvc if gvc else False}")
        for r in gvc:
            stated = int(r[4])
            print(f"    {r[0]}: rows column {stated}, counted {csv_rows(ROOT / r[0])}, "
                  f"sha256 in notes matches file: {sha256(ROOT / r[0]) in r[5]}")
    t18 = [r for r in recs[1:] if r[0] == "data/clean/t18_case_study_quick_metrics.csv"]
    for r in t18:
        print(f"  t18 manifest row mentions 'thousand tonnes': {'thousand tonnes' in ','.join(r)}")


def t18():
    section("4. t18 crude_2709_tonnes against the raw Comtrade files and ANSD")
    path = CLEAN / "t18_case_study_quick_metrics.csv"
    print(f"  t18 line endings: {endings(path)}")
    with open(path, newline="", encoding="utf-8") as f:
        qm = list(csv.DictReader(f))
    print("  units in t18 (rows per unit):", dict(Counter(r["unit"] for r in qm)))
    crude = [r for r in qm if r["metric"] == "crude_2709_tonnes"]
    a = pd.read_csv(CLEAN / "ansd_bmsce_monthly.csv")
    c = a[(a["series"] == "exports_crude_oil") & (a["measure"] == "net_weight")]
    print("  ANSD crude net weight unit_std:", sorted(c["unit_std"].unique()), "| printed unit:", sorted(c["unit"].unique()))
    ansd = c.groupby("year").agg(tonnes=("value_std", "sum"), months=("period", "nunique"))
    print(f"  {'year':>4} {'t18 value':>14} {'t18 unit':<16} {'raw netWgt':>16} {'qtyUnit':>7} "
          f"{'netWgt/1e3':>14} {'= t18?':>6} {'netWgt/1e6':>11} {'USD/kg':>7} {'ANSD t':>12} {'mo':>3} {'t18/ANSD':>9}")
    for r in crude:
        raw = json.loads((ROOT / r["source_file"]).read_text())
        recs = [d for d in raw["response"]["data"]
                if d["cmdCode"] == "2709" and d["flowCode"] == "X" and d["partnerCode"] == 0]
        assert len(recs) == 1, (r["source_file"], len(recs))
        d = recs[0]
        y, v, kg = int(r["year"]), float(r["value"]), float(d["netWgt"])
        match = round(kg / 1e3, 3) == round(v, 3)
        at = ansd["tonnes"].get(y)
        mo = ansd["months"].get(y)
        ratio = f"{v / at:9.4f}" if at else f"{'n/a':>9}"
        print(f"  {y:>4} {v:>14,.3f} {r['unit']:<16} {kg:>16,.0f} {d['qtyUnitCode']:>7} {kg / 1e3:>14,.3f} "
              f"{str(match):>6} {kg / 1e6:>11,.3f} {d['primaryValue'] / kg:>7.3f} "
              f"{(at if at else float('nan')):>12,.0f} {(mo if mo else 0):>3} {ratio}")
        print(f"        raw file {r['source_file']} | qtyUnitAbbr={d['qtyUnitAbbr']} | "
              f"query: {raw['url'].split('?')[1]}")


if __name__ == "__main__":
    gvc_files()
    known_rows()
    manifest()
    t18()
