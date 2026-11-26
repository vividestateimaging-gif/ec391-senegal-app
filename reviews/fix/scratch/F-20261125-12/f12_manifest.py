"""F-20261125-12: update the data/MANIFEST.csv rows of data/clean/fdi_by_source.csv and data/clean/fdi_by_sector.csv
(retrieved, rows, notes with sha256, task) and mirror them to data/manifest/F-20261125-12.csv.
Every other line of the MANIFEST stays byte-identical, CRLF line endings kept.
Run from the repo root: .venv/bin/python -I reviews/fix/scratch/F-20261125-12/f12_manifest.py
"""
import csv
import hashlib
import io
import os

import pandas as pd

ROOT = os.getcwd()
MAN = os.path.join(ROOT, "data", "MANIFEST.csv")
PART = os.path.join(ROOT, "data", "manifest", "F-20261125-12.csv")
TODAY = "2026-11-25"
TASK = "T1.4;F-20261125-12"
SRC_FILE, SEC_FILE = "data/clean/fdi_by_source.csv", "data/clean/fdi_by_sector.csv"


def sha(rel):
    with open(os.path.join(ROOT, rel), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def load(rel):
    return pd.read_csv(os.path.join(ROOT, rel), keep_default_na=False, na_values=[""], low_memory=False)


# ---------------------------------------------------------------- facts for the notes, all read from the files
src = load(SRC_FILE)
dip = src[src["source"].str.startswith("IMF DIP")]
n_zero = int((src["flag"] == "reported zero").sum())
n_tiny = int(((dip["value"] == 0) & (dip["flag"] != "reported zero")).sum())
n_peers = dip["iso3"].nunique() - 1
size_mb = os.path.getsize(os.path.join(ROOT, SRC_FILE)) / 1e6
sec = load(SEC_FILE)
debt = float(sec.loc[sec["measure"] == "fdi_inflow_debt_instruments", "value"].iloc[0])
assert n_zero == 49761 and n_tiny == 16 and n_peers == 14, (n_zero, n_tiny, n_peers)

notes_src = (
    "FDI positions and flows by partner economy: IMF Direct Investment Positions (formerly CDIS), official and "
    f"derived, for Senegal and {n_peers} West African peers, OECD reporters' data with Senegal as counterpart, and "
    "UNCTAD bilateral FDI statistics for 2001 to 2012. Values the IMF publishes as 0.0 are kept with the flag "
    f"'reported zero' ({n_zero:,} rows, added {TODAY}), so a missing IMF partner row means the IMF has no value for "
    "that partner, not a hidden zero. OECD and UNCTAD rows still leave zeros out. "
    f"{n_tiny} peer rows show 0 only because the IMF value is under half a US dollar, and they carry no flag. "
    "Built by scripts/t14_fdi/clean_fdi.py from data/raw/imf/imf_dip_SEN_all_indicators.csv, "
    "data/raw/imf/imf_dip_peers_totals.csv, data/raw/imf/imf_dip_codelist_country.json, "
    "data/raw/oecd_fdi/oecd_fdi_by_counterpart_SEN.csv and data/raw/unctad_bilateral/webdiaeia2014d3_SEN.xls. "
    f"{size_mb:.1f} MB. sha256 {sha(SRC_FILE)}")
notes_sec = (
    "2024 FDI debt inflows (intercompany loans) into Senegal for the six sectors BCEAO names in the text of its 2024 "
    "balance of payments report (PDF p.44), plus the 2024 and 2023 net FDI totals and the 2024 total of FDI debt "
    "inflows, in billions of CFA francs. The six values are not net FDI by sector, although the text calls them net "
    f"flows: BCEAO's chart 22 (PDF p.45) splits the {debt:,.1f} billion of 2024 FDI debt inflows into eight sectors "
    f"that include these six. Relabeled {TODAY}, with columns, measure names and values unchanged. For sector shares "
    "use data/clean/fdi_sector_flows.csv, which has all eight sectors and their total. Built by "
    "scripts/t14_fdi/clean_fdi.py from data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf. "
    f"sha256 {sha(SEC_FILE)}")
for t in (notes_src, notes_sec):
    assert ";" not in t and "—" not in t and "–" not in t, t
    assert "T1." not in t and "F-2026" not in t and "G1." not in t, t

# ---------------------------------------------------------------- edit the two lines, keep everything else
raw = open(MAN, "rb").read()
lines = raw.split(b"\r\n")
assert lines[-1] == b"" and all(b"\n" not in ln and b"\r" not in ln for ln in lines), "MANIFEST is not all CRLF"
header = next(csv.reader([lines[0].decode("utf-8")]))
assert header == ["file", "source", "url", "retrieved", "rows", "notes", "task"], header
new_rows = {}
for rel, n_rows, notes in ((SRC_FILE, len(src), notes_src), (SEC_FILE, len(sec), notes_sec)):
    hits = [i for i, ln in enumerate(lines) if ln.startswith(rel.encode() + b",")]
    assert len(hits) == 1, (rel, hits)
    old = next(csv.reader([lines[hits[0]].decode("utf-8")]))
    row = [rel, old[1], old[2], TODAY, str(n_rows), notes, TASK]  # source and url kept as they are
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\r\n").writerow(row)
    new_rows[hits[0]] = (row, buf.getvalue()[:-2].encode("utf-8"))
    print(f"line {hits[0] + 1} {rel}: rows {old[4]} -> {n_rows}, retrieved {old[3]} -> {TODAY}, task {old[6]} -> {TASK}")
out = [new_rows[i][1] if i in new_rows else ln for i, ln in enumerate(lines)]
with open(MAN, "wb") as f:
    f.write(b"\r\n".join(out))

# ---------------------------------------------------------------- checks on the written file
after = open(MAN, "rb").read().split(b"\r\n")
assert len(after) == len(lines), "line count changed"
changed = [i for i in range(len(lines)) if lines[i] != after[i]]
assert sorted(changed) == sorted(new_rows), changed
m = pd.read_csv(MAN, dtype=str, keep_default_na=False)
assert list(m.columns) == header and len(m) == len(lines) - 2, (list(m.columns), len(m))
for rel in (SRC_FILE, SEC_FILE):
    r = m[m["file"] == rel].iloc[0]
    assert ";" not in r["source"] + r["notes"] and "—" not in r["source"] + r["notes"]
    assert sha(rel) in r["notes"]
print(f"MANIFEST.csv: {len(m)} rows, 7 columns, CRLF kept, only lines {[i + 1 for i in changed]} changed")

# ---------------------------------------------------------------- per-task mirror
with open(PART, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\r\n")
    w.writerow(header)
    for i in sorted(new_rows):
        w.writerow(new_rows[i][0])
p = pd.read_csv(PART, dtype=str, keep_default_na=False)
assert len(p) == 2 and p.equals(m[m["file"].isin([SRC_FILE, SEC_FILE])].reset_index(drop=True))
print(f"{os.path.relpath(PART, ROOT)}: 2 rows, identical to the MANIFEST rows")
