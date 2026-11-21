"""F-20261118-6 (Gate 2, D16): the two data fixes. Safe to re-run: a second run changes nothing.

Run from the repo root:
    .venv/bin/python -I scripts/F-20261118-6/apply_d16.py

(a) Appends one row per data/clean/gvc_* file to data/MANIFEST.csv and writes the same rows to
    data/manifest/F-20261118-6.csv. Row counts, coverage and sha256 are computed from the files at
    run time. Each row names its raw manifest rows (by their file path) and its cleaner script.
    Nothing is written if the manifest is not uniformly CRLF, if a csv.writer round trip does not
    reproduce it byte for byte, if a raw file named here has no manifest row, or if a clean file's
    row count differs from T1.3's report (that would mean the file changed). The new bytes are
    appended after the old ones, so no existing row and no line ending changes.
(b) Relabels the unit of the six crude_2709_tonnes rows in data/clean/t18_case_study_quick_metrics.csv
    from "thousand tonnes" to "tonnes". The values are Comtrade netWgt (kg) / 1,000, so tonnes
    (check_d16.py compares them with the raw JSON and with ANSD). Only the unit field of those six
    lines changes, so the file keeps its LF line endings and every value.
"""
import csv
import datetime
import hashlib
import io
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
MANIFEST = ROOT / "data" / "MANIFEST.csv"
PART = ROOT / "data" / "manifest" / "F-20261118-6.csv"
T18 = CLEAN / "t18_case_study_quick_metrics.csv"
TASK = "F-20261118-6"
BUILT = "2026-11-07"  # T1.3 built all six files in Wave 1 (one commit, ccdb59d), the day of the raw downloads
HEADER = ["file", "source", "url", "retrieved", "rows", "notes", "task"]
EXPECTED_ROWS = {  # reviews/wave1/T1.3.md. A different count means the file changed since: stop.
    "gvc_country_year.csv": 7692, "gvc_sector.csv": 20790, "gvc_tiva_forward_by_foreign_industry.csv": 17696,
    "gvc_export_crosscheck.csv": 514, "gvc_wb_country_year.csv": 10813, "gvc_wb_sector.csv": 41620}

BUILD = "scripts/t13_gvc/build_gvc.py"
WITS = "scripts/t13_gvc/wits_gvc_trade_aggregate.py"
TIVA = "OECD TiVA 2025 edition"
EORA = "UNCTAD-Eora GVC database (2018 update rev0323)"
R = {  # raw files exactly as in the file column of data/MANIFEST.csv (task T1.3, retrieved 2026-11-07)
    "lv_tot": "data/raw/oecd_tiva/tiva2025_mainlv_total_allareas.csv",
    "sh_tot": "data/raw/oecd_tiva/tiva2025_mainsh_total_allareas.csv",
    "lv_ind": "data/raw/oecd_tiva/tiva2025_mainlv_industry_ssa.csv",
    "sh_ind": "data/raw/oecd_tiva/tiva2025_mainsh_industry_ssa.csv",
    "struct": "data/raw/oecd_tiva/TiVA_2025_structure_coverage.xlsx",
    "eora": "data/raw/unctad_eora_gvc/Database_GVC_2018update_rev0323.csv",
    "eora_sec": "data/raw/unctad_eora_gvc/share_of_FVA_by_sector.csv",
    "eora_page": "data/raw/unctad_eora_gvc/unctadgvc_page_2026-11-07.html",
    "wits_zip": "data/raw/wits_gvc/gvc_trade.zip",
    "wits_ctry": "data/raw/wits_gvc/gvc-countries.csv",
    "wits_sec": "data/raw/wits_gvc/gvc-sectors.csv",
    "wdi": "data/raw/worldbank/t13_wdi_NE.EXP.GNFS.CD_1990-2024.json",
}
RAW_ROWS = "Raw rows (task T1.3, retrieved 2026-11-07): "


def stop(msg):
    print("STOP, nothing written:", msg)
    sys.exit(1)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def to_bytes(records, term="\r\n"):
    buf = io.StringIO(newline="")
    csv.writer(buf, lineterminator=term).writerows(records)
    return buf.getvalue().encode("utf-8")


def coverage(df, key):
    out = {}
    for k, g in df.groupby(key):
        y0, y1 = int(g["year"].min()), int(g["year"].max())
        out[k] = {"rows": len(g), "n": g["iso3"].nunique(), "iso": sorted(g["iso3"].unique()),
                  "years": str(y0) if y0 == y1 else "%d-%d" % (y0, y1)}
    return out


def cov(d, noun="economies"):
    return "%s rows, %d %s, %s" % (format(d["rows"], ","), d["n"], noun, d["years"])


def ratio_range(df, source, iso3):
    s = df[(df["source"] == source) & (df["iso3"] == iso3)]["ratio_to_wdi_pct"].dropna()
    return "%s %.0f to %.0f%%" % (iso3, s.min(), s.max())


def build_rows(today):
    head = "T1.3 clean file, built %s in Wave 1. Row added %s by %s (Gate 2, D16). " % (BUILT, today, TASK)
    rows = []

    # ---- four files written by build_gvc.py
    name = "gvc_country_year.csv"
    df = pd.read_csv(CLEAN / name, low_memory=False)
    c = coverage(df, "source")
    n_excl = df.loc[df["quality_flag"].fillna("") != "", "iso3"].nunique()
    notes = (head + "One row per source x economy x year: gross exports, FVA, DVA and DVX in USD million, and backward, "
             "forward and participation shares in percent of gross exports. Two sources, named in the source column. "
             "%s: %s, the main value-chain source for SEN and CIV (DECISIONS.md G1.2). %s: %s, for GHA, MLI and the "
             "1990s with a warning. Its 2016-2017 rows are provisional and 2018 is a nowcast (data_status column), and "
             "the %d economies the source excludes are blank (quality_flag). " % (TIVA, cov(c[TIVA]), EORA, cov(c[EORA]), n_excl)
             + RAW_ROWS + "%s and %s (TiVA), %s (Eora indicators), %s (Eora country codes), %s (exclusion list and year "
             "status), %s (wb_region column). " % (R["lv_tot"], R["sh_tot"], R["eora"], R["eora_sec"], R["eora_page"], R["wits_ctry"])
             + "Cleaner: %s. Re-run: .venv/bin/python %s (it also writes gvc_sector, gvc_tiva_forward_by_foreign_industry "
             "and gvc_export_crosscheck). sha256 %s" % (BUILD, BUILD, sha256(CLEAN / name)))
    rows.append((name, "derived by %s from the OECD TiVA 2025 and UNCTAD-Eora raw files listed in this manifest" % BUILD,
                 len(df), notes))

    name = "gvc_sector.csv"
    df = pd.read_csv(CLEAN / name, low_memory=False)
    c = coverage(df, "source")
    notes = (head + "One row per source x economy x year x sector. %s: %s (%s), 50 base industries plus aggregates and "
             "the total, with gross exports, FVA and DVA in USD million, the FVA share and each industry's share of "
             "exports. Main source for SEN and CIV (DECISIONS.md G1.2). %s: %s on the common Eora26 sectors, FVA share "
             "only and no export values, to be used with a warning. The year 2015 is from the file header (the source "
             "web page says 2017). " % (TIVA, cov(c[TIVA]), " ".join(c[TIVA]["iso"]), EORA, cov(c[EORA]))
             + RAW_ROWS + "%s and %s (TiVA by industry), %s (the 50 base industries), %s (Eora sector shares), %s "
             "(exclusion list), %s (Eora26 sector numbers). " % (R["lv_ind"], R["sh_ind"], R["struct"], R["eora_sec"],
                                                                R["eora_page"], R["wits_sec"])
             + "Cleaner: %s. Re-run: .venv/bin/python %s. sha256 %s" % (BUILD, BUILD, sha256(CLEAN / name)))
    rows.append((name, "derived by %s from the OECD TiVA 2025 and UNCTAD-Eora raw files listed in this manifest" % BUILD,
                 len(df), notes))

    name = "gvc_tiva_forward_by_foreign_industry.csv"
    df = pd.read_csv(CLEAN / name, low_memory=False)
    c = coverage(df, "source")
    if set(c) != {TIVA}:
        stop("%s holds sources other than TiVA: %s" % (name, sorted(c)))
    notes = (head + "%s only: %s (%s). TiVA's forward measure (FEXGR_DVA, this economy's value added inside other "
             "countries' exports) split by the industry of the foreign exports that carry it, not by the home industry. "
             "dvx_share_of_total_exports is the published share of total gross exports, and dvx (USD million) is derived "
             "as that share x total gross exports. Main source for SEN and CIV (DECISIONS.md G1.2). "
             % (TIVA, cov(c[TIVA]), " ".join(c[TIVA]["iso"]))
             + RAW_ROWS + "%s (FEXGR_DVA by foreign industry), %s (total gross exports), %s (the 50 base industries). "
             % (R["sh_ind"], R["lv_tot"], R["struct"])
             + "Cleaner: %s. Re-run: .venv/bin/python %s. sha256 %s" % (BUILD, BUILD, sha256(CLEAN / name)))
    rows.append((name, "derived by %s from the OECD TiVA 2025 raw files listed in this manifest" % BUILD, len(df), notes))

    name = "gvc_export_crosscheck.csv"
    df = pd.read_csv(CLEAN / name, low_memory=False)
    c = coverage(df, "source")
    if set(c) != {TIVA, EORA}:
        stop("%s sources changed: %s" % (name, sorted(c)))
    notes = (head + "TiVA and Eora gross exports next to WDI exports of goods and services (NE.EXP.GNFS.CD, "
             "converted to USD million), with the ratio in percent. %s: %s (%s). %s: %s (%s). No World Bank WITS rows. "
             "Ratio to WDI: TiVA %s. Eora %s, %s, %s. This is one reason TiVA is the main source for SEN and CIV "
             "(DECISIONS.md G1.2). " % (TIVA, cov(c[TIVA]), " ".join(c[TIVA]["iso"]), EORA, cov(c[EORA]),
                                        " ".join(c[EORA]["iso"]), ratio_range(df, TIVA, "SEN"),
                                        ratio_range(df, EORA, "SEN"), ratio_range(df, EORA, "GHA"),
                                        ratio_range(df, EORA, "MLI"))
             + RAW_ROWS + "%s (TiVA gross exports), %s (Eora gross exports), %s (Eora country codes), %s (WDI exports). "
             % (R["lv_tot"], R["eora"], R["eora_sec"], R["wdi"])
             + "Cleaner: %s, built from the same TiVA and Eora rows as gvc_country_year.csv. Re-run: .venv/bin/python %s. "
             "sha256 %s" % (BUILD, BUILD, sha256(CLEAN / name)))
    rows.append((name, "derived by %s from the OECD TiVA 2025, UNCTAD-Eora and World Bank WDI raw files listed in this "
                       "manifest" % BUILD, len(df), notes))

    # ---- two files written by wits_gvc_trade_aggregate.py (needs the git-ignored gvc_trade.zip)
    rerun = ("Cleaner: %s. The 2.8 GB zip is git-ignored and not on the Mac, so a re-run needs a fresh download from "
             "the zip's manifest URL (its sha256 is in that row), then .venv/bin/python %s" % (WITS, WITS))
    name = "gvc_wb_country_year.csv"
    df = pd.read_csv(CLEAN / name, low_memory=False)
    if set(df["source"].unique()) != {"World Bank GVC (WITS)"}:
        stop("%s source column changed" % name)
    c = coverage(df, "wb_source_table")
    wld = all("WLD" in v["iso"] for v in c.values())
    order = [t for t in ("eora", "tiva", "adb", "wiodo", "wiodn", "wiodlr") if t in c] + sorted(set(c) - {"eora", "tiva", "adb", "wiodo", "wiodn", "wiodlr"})
    tables = ", ".join("%s %s" % (t, cov(c[t], "codes")) for t in order)
    notes = (head + "World Bank GVC trade indicators (Borin and Mancini method, WDR 2020) summed over importers and "
             "sectors to one row per exporter x year x input-output table%s: gross exports, GVC-related trade, pure "
             "backward, pure forward and two-sided trade in USD million, shares in percent of gross exports, and "
             "forwardness from -1 to 1. Source column: World Bank GVC (WITS). Tables (wb_source_table): %s. "
             "The tiva rows rest on the OECD TiVA tables and the eora rows on the Eora26 tables, so eora rows carry the "
             "same warning as UNCTAD-Eora (DECISIONS.md G1.2), and economies on the Eora exclusion list are flagged in "
             "quality_flag. " % (", plus world rows (iso3 WLD) in every table" if wld else "", tables)
             + RAW_ROWS + "%s (gvc_trade.csv and gvc_trade_WORLD.csv inside), %s (names and regions). "
             % (R["wits_zip"], R["wits_ctry"])
             + rerun + " (it also writes gvc_wb_sector). sha256 %s" % sha256(CLEAN / name))
    rows.append((name, "derived by %s from the World Bank GVC database (WITS) raw files listed in this manifest" % WITS,
                 len(df), notes))

    name = "gvc_wb_sector.csv"
    df = pd.read_csv(CLEAN / name, low_memory=False)
    if set(df["source"].unique()) != {"World Bank GVC (WITS)"}:
        stop("%s source column changed" % name)
    c = coverage(df, "wb_source_table")
    if set(c) != {"eora", "tiva"}:
        stop("%s tables changed: %s" % (name, sorted(c)))
    notes = (head + "The same World Bank measures by exporting sector for Sub-Saharan exporters, with sector names and "
             "groups and each sector's share of the exporter's gross exports. Source column: World Bank GVC (WITS). "
             "Tables (wb_source_table): eora %s on the 26 Eora sectors, tiva %s (%s) on the 50 TiVA industries. Eora rows "
             "carry the UNCTAD-Eora warning (DECISIONS.md G1.2) and economies on the Eora exclusion list are flagged in "
             "quality_flag. " % (cov(c["eora"], "exporters"), cov(c["tiva"], "exporters"), " ".join(c["tiva"]["iso"]))
             + RAW_ROWS + "%s (gvc_trade.csv inside), %s (names and the Sub-Saharan Africa list), %s (sector names and "
             "groups). " % (R["wits_zip"], R["wits_ctry"], R["wits_sec"])
             + rerun + ". sha256 %s" % sha256(CLEAN / name))
    rows.append((name, "derived by %s from the World Bank GVC database (WITS) raw files listed in this manifest" % WITS,
                 len(df), notes))

    for name, _, n, _ in rows:
        if n != EXPECTED_ROWS[name]:
            stop("%s has %d rows, T1.3 reported %d" % (name, n, EXPECTED_ROWS[name]))
    return [["data/clean/" + name, source, "(local)", BUILT, str(n), notes, TASK] for name, source, n, notes in rows]


def part_a(today):
    print("(a) manifest rows for the six gvc_* clean files")
    raw = MANIFEST.read_bytes()  # read fresh, right before the edit
    crlf = raw.count(b"\r\n")
    if raw.startswith(b"\xef\xbb\xbf") or raw.count(b"\n") != crlf or raw.count(b"\r") != crlf or not raw.endswith(b"\r\n"):
        stop("data/MANIFEST.csv is not uniformly CRLF with a final CRLF")
    recs = list(csv.reader(io.StringIO(raw.decode("utf-8"), newline="")))
    if recs[0] != HEADER:
        stop("unexpected manifest header %s" % recs[0])
    if to_bytes(recs) != raw:
        stop("csv.writer does not reproduce the manifest byte for byte")
    files = {r[0] for r in recs[1:]}
    have = sorted(f for f in files if f.startswith("data/clean/gvc_"))
    if have:
        want = sorted("data/clean/" + n for n in EXPECTED_ROWS)
        if have == want and PART.exists():
            print("  already applied: all six rows are in the manifest and the part file exists. Nothing to do.")
            return
        stop("partial state: gvc rows in manifest %s, part file exists %s" % (have, PART.exists()))
    if PART.exists():
        stop("%s exists but the manifest has no gvc rows" % PART.relative_to(ROOT))
    missing = [p for p in R.values() if p not in files]
    if missing:
        stop("raw files named in the notes have no manifest row: %s" % missing)

    new = build_rows(today)
    new_bytes = to_bytes(new)
    with open(MANIFEST, "ab") as f:  # append only: the old bytes stay as they are
        f.write(new_bytes)
    with open(PART, "xb") as f:      # new file, CRLF like data/manifest/D-ANSD.csv
        f.write(to_bytes([HEADER] + new))

    after = MANIFEST.read_bytes()
    assert after.startswith(raw) and after[len(raw):] == new_bytes, "manifest check after append failed"
    recs2 = list(csv.reader(io.StringIO(after.decode("utf-8"), newline="")))
    assert recs2[:len(recs)] == recs and recs2[len(recs):] == new and to_bytes(recs2) == after
    assert list(csv.reader(io.StringIO(PART.read_bytes().decode("utf-8"), newline="")))[1:] == new
    print("  appended %d rows (%d bytes) to data/MANIFEST.csv: %d -> %d records incl. header"
          % (len(new), len(new_bytes), len(recs), len(recs2)))
    print("  wrote %s with the same %d rows plus the header" % (PART.relative_to(ROOT), len(new)))
    for r in new:
        print("   ", r[0], "rows", r[4])


def part_b():
    print("(b) t18 crude_2709_tonnes unit label")
    before = T18.read_bytes()
    lines = before.splitlines(keepends=True)
    out, changed, done = [], 0, 0
    for ln in lines:
        if ln.startswith(b"crude_2709_tonnes,"):
            f = next(csv.reader([ln.decode("utf-8")]))
            if f[3] == "thousand tonnes":
                new = ln.replace(b",thousand tonnes,", b",tonnes,", 1)
                g = next(csv.reader([new.decode("utf-8")]))
                assert g[:3] == f[:3] and g[4:] == f[4:] and g[3] == "tonnes", ln
                out.append(new)
                changed += 1
                continue
            if f[3] == "tonnes":
                done += 1
        out.append(ln)
    if changed + done != 6:
        stop("expected 6 crude_2709_tonnes rows, found %d to change and %d done" % (changed, done))
    if not changed:
        print("  already applied: the six rows say tonnes. Nothing to do.")
        return
    T18.write_bytes(b"".join(out))
    a = list(csv.reader(io.StringIO(before.decode("utf-8"), newline="")))
    b = list(csv.reader(io.StringIO(T18.read_bytes().decode("utf-8"), newline="")))
    diffs = [(i, j) for i, (ra, rb) in enumerate(zip(a, b)) for j, (x, y) in enumerate(zip(ra, rb)) if x != y]
    assert len(a) == len(b) and len(diffs) == 6 and all(j == 3 for _, j in diffs), diffs
    assert T18.read_bytes().count(b"\r") == 0, "t18 should stay LF"
    print("  relabelled %d rows from 'thousand tonnes' to 'tonnes' (unit column only, %d rows in file, values unchanged)"
          % (changed, len(b) - 1))


if __name__ == "__main__":
    part_a(datetime.date.today().isoformat())
    part_b()
