"""F-20261125-12: what changed in the two rebuilt clean files and the T1.4 manifest part, against git HEAD.
Run from the repo root: .venv/bin/python -I reviews/fix/scratch/F-20261125-12/f12_verify.py
"""
import io
import os
import subprocess

import pandas as pd

ROOT = os.getcwd()
pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_colwidth", 400)
FAIL = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + (f" ({info})" if info else ""))
    if not ok:
        FAIL.append(name)


def head(path):
    return subprocess.run(["git", "show", f"HEAD:{path}"], cwd=ROOT, capture_output=True, check=True).stdout


def read(b):
    return pd.read_csv(io.BytesIO(b), keep_default_na=False, na_values=[""], low_memory=False)


# ---------------------------------------------------------------- fdi_by_source.csv
old_b = head("data/clean/fdi_by_source.csv")
new_b = open(os.path.join(ROOT, "data", "clean", "fdi_by_source.csv"), "rb").read()
old_l, new_l = old_b.split(b"\n"), new_b.split(b"\n")
check("by_source: header unchanged", old_l[0] == new_l[0], old_l[0].decode())
# every old line appears in the new file, in the same order
it = iter(new_l)
missing = [ln for ln in old_l if not any(ln == x for x in it)]
check("by_source: every old line kept, in order (old file is a subsequence of the new one)", not missing,
      f"{len(missing)} old lines not found")
old, new = read(old_b), read(new_b)
check("by_source: same columns", list(old.columns) == list(new.columns), str(list(new.columns)))
key = ["iso3", "counterpart_iso3", "counterpart", "counterpart_type", "year", "measure", "source", "data_type",
       "reported_by"]
m = new.merge(old.assign(_old=1), on=list(new.columns), how="left")
added = m[m["_old"].isna()].drop(columns="_old")
check("by_source: rows added = 49,761", len(added) == 49761, str(len(added)))
check("by_source: every added row is IMF DIP, value 0.0, flag 'reported zero'",
      added["source"].str.startswith("IMF DIP").all() and (added["value"] == 0).all()
      and (added["flag"] == "reported zero").all())
check("by_source: no old row carries the new flag", not (old["flag"] == "reported zero").any())
check("by_source: no duplicate keys", not new.duplicated(key).any(), str(int(new.duplicated(key).sum())))
# two -0.0 lines are Wave 1 rows (tiny negative raw values), so compare with HEAD instead of expecting none
check("by_source: no new -0.0 written (same -0.0 lines as HEAD)", new_b.count(b",-0.0,") == old_b.count(b",-0.0,"),
      f"HEAD {old_b.count(b',-0.0,')}, now {new_b.count(b',-0.0,')}")
z = new[new["flag"] == "reported zero"]
check("by_source: flag counts", True, str(new["flag"].value_counts(dropna=False).to_dict()))
print("\nreported-zero rows by report (economy, data type) and year:")
t = z.assign(dt=z["data_type"].str.split(" ").str[0]).groupby(["iso3", "dt", "year"]).size().unstack("year", fill_value=0)
print(t.to_string())
print("\nSenegal, reported-zero rows by data type, measure and year:")
zs = z[z["iso3"] == "SEN"]
print(zs.assign(dt=zs["data_type"].str.split(" ").str[0]).groupby(["dt", "measure", "year"]).size()
      .unstack("year", fill_value=0).to_string())

# the zeros the brief names, as the clean file now has them
print("\nzeros named in the brief:")
for dt, cp, y in (("official", "AUS", 2011), ("official", "AUS", 2012), ("official", "NLD", 2012), ("derived", "IDN", 2024)):
    r = new[(new["iso3"] == "SEN") & new["data_type"].str.startswith(dt) & (new["measure"] == "inward_position")
            & (new["counterpart_iso3"] == cp) & (new["year"] == y)]
    check(f"SEN {dt} inward_position {cp} {y} is a reported zero", len(r) == 1 and r["value"].iloc[0] == 0
          and r["flag"].iloc[0] == "reported zero", r[["value", "flag", "reported_by"]].to_dict("records"))

# readers that must not change: s7 investment.py and s6/s7 check_numbers read official 2022, derived 2024
for dt, meas, y in (("official", "inward_position", 2022), ("official", "outward_position", 2022),
                    ("derived", "inward_position", 2024)):
    r = new[(new["iso3"] == "SEN") & new["source"].str.startswith("IMF DIP") & new["data_type"].str.startswith(dt)
            & (new["measure"] == meas) & (new["year"] == y)]
    print(f"info SEN {dt} {meas} {y}: {len(r)} rows, of which reported zero {int((r['flag'] == 'reported zero').sum())}")
od = new[(new["iso3"] == "SEN") & new["source"].str.startswith("IMF DIP") & new["data_type"].str.startswith("official")
         & (new["measure"] == "outward_position") & (new["year"] == 2022)]
check("SEN official outward 2022 still has no France row (s6 'only France is new' check)",
      "FRA" not in set(od["counterpart_iso3"].dropna()))
oi = new[(new["iso3"] == "SEN") & new["source"].str.startswith("IMF DIP") & new["data_type"].str.startswith("official")
         & (new["measure"] == "inward_position") & (new["year"] == 2022) & (new["counterpart_type"] == "economy")]
top10_old = old[(old["iso3"] == "SEN") & old["source"].str.startswith("IMF DIP") & old["data_type"].str.startswith("official")
                & (old["measure"] == "inward_position") & (old["year"] == 2022) & (old["counterpart_type"] == "economy")]
check("SEN official inward 2022 top 10 unchanged (s7 BIT table)",
      list(oi.nlargest(10, "value")["counterpart_iso3"]) == list(top10_old.nlargest(10, "value")["counterpart_iso3"]))

# what section 6 will see when it is rebuilt (for the next task)
big = ["GBR", "AUS", "FRA", "NLD", "MUS", "USA", "CHN", "IDN", "CAN", "ESP", "BEL", "CHE", "MAR", "ZAF", "IND", "TUR"]
print("\nreported zeros for large partners, SEN inward_position (official and derived), by year:")
zb = new[(new["iso3"] == "SEN") & (new["measure"] == "inward_position") & (new["flag"] == "reported zero")
         & new["counterpart_iso3"].isin(big)]
print(zb.groupby([zb["data_type"].str.split(" ").str[0], "counterpart_iso3"])["year"].apply(list).to_string())
zo = new[(new["iso3"] == "SEN") & (new["measure"] == "outward_position") & (new["flag"] == "reported zero")
         & new["source"].str.startswith("IMF DIP")]
print("\nSEN outward_position reported zeros by data type and year:",
      zo.groupby([zo["data_type"].str.split(" ").str[0], "year"]).size().to_dict())

# ---------------------------------------------------------------- fdi_by_sector.csv
os_ = read(head("data/clean/fdi_by_sector.csv"))
ns = read(open(os.path.join(ROOT, "data", "clean", "fdi_by_sector.csv"), "rb").read())
check("by_sector: same columns", list(os_.columns) == list(ns.columns), str(list(ns.columns)))
same = [c for c in ns.columns if c != "note"]
check("by_sector: every column but note identical, row by row", os_[same].equals(ns[same]))
check("by_sector: notes changed on all 9 rows", (os_["note"] != ns["note"]).all())
six = ns[ns["measure"] == "net_fdi_inflow_by_sector"]
check("by_sector: six sector notes say 2024 FDI debt inflows, not net FDI, and point to fdi_sector_flows.csv",
      len(six) == 6 and six["note"].str.startswith("2024 FDI debt inflows (intercompany loans)").all()
      and six["note"].str.contains("not net FDI").all() and six["note"].str.contains("data/clean/fdi_sector_flows.csv").all())
txt = " ".join(ns["note"])
check("by_sector: no semicolon or em dash in notes", ";" not in txt and "—" not in txt and "–" not in txt)
print("\nnew notes:")
for r in ns.itertuples():
    print(f"  {r.year} {r.measure} {r.sector} {r.value}: {r.note}")
# against the eight-sector file built by another task (read only)
fl = pd.read_csv(os.path.join(ROOT, "data", "clean", "fdi_sector_flows.csv"), keep_default_na=False, na_values=[""])
fs = fl[fl["indicator"] == "fdi_inflow_debt_instruments_by_sector"].set_index("sector_en")["value"]
ft = float(fl.loc[fl["indicator"] == "fdi_inflow_debt_instruments_total", "value"].iloc[0])
debt = float(ns.loc[ns["measure"] == "fdi_inflow_debt_instruments", "value"].iloc[0])
check("by_sector: the six values equal the same six in fdi_sector_flows.csv",
      all(abs(fs[s] - v) < 1e-9 for s, v in zip(six["sector"], six["value"])), str(fs.to_dict()))
check("fdi_sector_flows.csv: eight sectors add up to the debt total in fdi_by_sector.csv",
      len(fs) == 8 and abs(fs.sum() - debt) < 0.05 and abs(ft - debt) < 1e-9, f"{fs.sum():.1f} vs {debt}")

# ---------------------------------------------------------------- data/manifest/T1.4.csv (written by the cleaner)
mo = read(head("data/manifest/T1.4.csv")).astype(str)
mn = read(open(os.path.join(ROOT, "data", "manifest", "T1.4.csv"), "rb").read()).astype(str)
check("T1.4.csv: same files in the same order", list(mo["file"]) == list(mn["file"]))
print("\nT1.4.csv cells that changed:")
for i in range(len(mn)):
    for c in mn.columns:
        if mo.at[i, c] != mn.at[i, c]:
            print(f"  {mn.at[i, 'file']} [{c}]: {mo.at[i, c]!r} -> {mn.at[i, c]!r}")

# ---------------------------------------------------------------- data/MANIFEST.csv rows of the two files
import hashlib  # noqa: E402

man = pd.read_csv(os.path.join(ROOT, "data", "MANIFEST.csv"), dtype=str, keep_default_na=False)
man_old = read(head("data/MANIFEST.csv")).astype(str)
check("MANIFEST: same 659 rows and 7 columns as HEAD", len(man) == len(man_old) == 659 and list(man.columns) == list(man_old.columns))
for rel, n in (("data/clean/fdi_by_source.csv", len(new)), ("data/clean/fdi_by_sector.csv", len(ns))):
    r = man[man["file"] == rel].iloc[0]
    h = hashlib.sha256(open(os.path.join(ROOT, rel), "rb").read()).hexdigest()
    st = r["source"] + " " + r["notes"]
    check(f"MANIFEST {rel}: rows {r['rows']}, retrieved {r['retrieved']}, sha256 in notes matches the file",
          r["rows"] == str(n) and r["retrieved"] == "2026-11-25" and f"sha256 {h}" in r["notes"])
    check(f"MANIFEST {rel}: no semicolon, em dash or en dash in source or notes",
          ";" not in st and "—" not in st and "–" not in st)
    check(f"MANIFEST {rel}: no internal ids in notes (the Methods page shows them)",
          not any(x in r["notes"] for x in ("T1.", "F-2026", "G1.", "T5.")))
    check(f"MANIFEST {rel}: notes name the script, so the Methods page 'Made by' finds it",
          "scripts/t14_fdi/clean_fdi.py" in r["notes"])
# byte comparison line by line (a pandas comparison would need dtype=str on both sides)
mb_new = open(os.path.join(ROOT, "data", "MANIFEST.csv"), "rb").read().split(b"\r\n")
mb_old = head("data/MANIFEST.csv").split(b"\r\n")
diff = [i + 1 for i in range(max(len(mb_new), len(mb_old)))
        if i >= len(mb_new) or i >= len(mb_old) or mb_new[i] != mb_old[i]]
check("MANIFEST: byte-identical to HEAD except lines 257 and 258, CRLF on every line",
      diff == [257, 258] and len(mb_new) == len(mb_old) and all(b"\n" not in x for x in mb_new), f"lines differing: {diff}")

print(f"\n{len(FAIL)} failed: {FAIL}")
