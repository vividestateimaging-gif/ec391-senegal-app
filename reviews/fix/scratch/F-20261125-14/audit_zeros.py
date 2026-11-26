"""Read-only audit of data/clean/fdi_by_source.csv for the section 6 rebuild (IMF zeros kept with flag "reported zero").

Does not import analysis/s6. Prints what every section 6 reader of the file will now see.
Run: .venv/bin/python reviews/fix/scratch/F-20261125-14/audit_zeros.py
"""
from __future__ import annotations

import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
fb = pd.read_csv(ROOT / "data" / "clean" / "fdi_by_source.csv", keep_default_na=False, na_values=[""])
print("rows", len(fb), "columns", list(fb.columns))
print("flag values:", fb["flag"].value_counts(dropna=False).to_dict())

imf = fb[fb["source"].str.startswith("IMF DIP")]
zero = imf["value"] == 0
rz = imf["flag"] == "reported zero"
print("\n== IMF DIP: value == 0 vs flag 'reported zero'")
print("value == 0:", int(zero.sum()), " flag reported zero:", int(rz.sum()), " both:", int((zero & rz).sum()))
odd = imf[zero & ~rz]
print("value 0 without the flag:", len(odd), sorted(set(odd["iso3"])), "(SEN rows:", int((odd["iso3"] == "SEN").sum()), ")")
print("flag without value 0:", int((rz & ~zero).sum()))
print("non-IMF rows with the flag:", int(((fb["flag"] == "reported zero") & ~fb["source"].str.startswith("IMF DIP")).sum()))
print("non-IMF rows with value 0:", int(((fb["value"] == 0) & ~fb["source"].str.startswith("IMF DIP")).sum()))
print("zero rows by counterpart_type (IMF):", imf.loc[rz, "counterpart_type"].value_counts().to_dict())

sen = imf[imf["iso3"] == "SEN"].copy()
print("\n== SEN IMF DIP rows:", len(sen), " measures:", sorted(sen["measure"].unique()))
print("data_type values:", sorted(sen["data_type"].unique()))

# duplicates
key = ["iso3", "counterpart_iso3", "counterpart", "counterpart_type", "year", "measure", "source", "data_type"]
dup = sen[sen.duplicated(key + ["reported_by"], keep=False)]
print("duplicate keys (with reported_by):", len(dup))
dup2 = sen[sen.duplicated(key, keep=False)]
print("duplicate keys (without reported_by):", len(dup2))
eco = sen[(sen["counterpart_type"] == "economy") & sen["counterpart_iso3"].notna()]
dup3 = eco[eco.duplicated(["year", "measure", "data_type", "counterpart_iso3"], keep=False)]
print("duplicate economy rows per (year, measure, data_type, counterpart_iso3):", len(dup3))
if len(dup3):
    print(dup3[["year", "measure", "data_type", "counterpart_iso3", "counterpart", "value", "flag"]].head(20).to_string())

# NaN values and their flags
nan = sen[sen["value"].isna()]
print("NaN-valued SEN rows:", len(nan), " flags:", nan["flag"].value_counts(dropna=False).to_dict())

for dt in ("official", "derived"):
    for m in ("inward_position", "outward_position"):
        d = sen[sen["data_type"].str.startswith(dt) & (sen["measure"] == m)]
        z = d[d["flag"] == "reported zero"]
        print(f"\n== SEN {dt} {m}: years {sorted(int(y) for y in d['year'].unique())}")
        print("   zero rows by year:", z.groupby("year").size().to_dict())
        print("   zero rows by counterpart_type:", z["counterpart_type"].value_counts().to_dict())
        conf = d[d["flag"].fillna("").str.contains("confidential")]
        print("   confidential rows by year:", conf.groupby("year").size().to_dict())
        nz = d[(d["counterpart_type"] != "economy")]
        print("   non-economy zero rows:", len(nz[nz["flag"] == "reported zero"]),
              nz.loc[nz["flag"] == "reported zero", ["year", "counterpart", "counterpart_type"]].values.tolist()[:10])
        wt = d[d["counterpart_type"] == "world total"].groupby("year").size()
        print("   world total rows per year (all 1?):", sorted(set(wt.tolist())), " years with no world total:",
              sorted(set(int(y) for y in d["year"].unique()) - set(int(y) for y in wt.index)))
        only_zero = [int(y) for y, g in d.groupby("year") if (g["flag"] == "reported zero").all()]
        print("   years with only zero rows:", only_zero)


def view(d: pd.DataFrame, year: int) -> dict:
    y = d[(d["year"] == year) & (d["counterpart_type"] == "economy") & d["counterpart_iso3"].notna()]
    return {r.counterpart_iso3: (r.value, r.flag) for r in y.itertuples()}


def top(v: dict, n: int, positive_only: bool) -> list[str]:
    vals = {k: x for k, (x, fl) in v.items() if pd.notna(x) and (x != 0 if positive_only else True)}
    return sorted(vals, key=lambda k: -vals[k])[:n]


off = sen[sen["data_type"].str.startswith("official") & (sen["measure"] == "inward_position")]
der = sen[sen["data_type"].str.startswith("derived") & (sen["measure"] == "inward_position")]
off_years = sorted(int(y) for y in off["year"].unique())
o22, d24, d22 = view(off, 2022), view(der, 2024), view(der, 2022)
print("\n== s6-stock-source-trend (official inward, top 5 of 2022)")
t5_all, t5_pos = top(o22, 5, False), top(o22, 5, True)
print("top 5 with zeros allowed:", t5_all, " without zeros:", t5_pos, " same:", t5_all == t5_pos)
for k in t5_all:
    cells = []
    for yy in range(off_years[0], 2023):
        if yy not in off_years:
            cells.append(f"{yy}:no report")
            continue
        v = view(off, yy).get(k)
        cells.append(f"{yy}:" + ("gap" if v is None else ("ZERO" if v[1] == "reported zero" else
                                                           ("conf" if isinstance(v[1], str) and "confidential" in v[1] else f"{v[0]:.1f}"))))
    print(" ", k, " ".join(cells))
print("official 2019 zero rows:", off[(off["year"] == 2019) & (off["flag"] == "reported zero")][["counterpart_iso3", "counterpart"]].values.tolist())
ns = off[off["counterpart_type"] == "not specified (incl. confidential)"].set_index("year")["value"]
print("not specified by year:", {int(k): round(v, 1) for k, v in ns.items()})

print("\n== s6-stock-by-source (official 2022 top 8, derived 2024 top 8)")
o8a, o8p = top(o22, 8, False), top(o22, 8, True)
d8a, d8p = top(d24, 8, False), top(d24, 8, True)
print("official top 8 same with or without zeros:", o8a == o8p, o8a)
print("derived 2024 top 8 same with or without zeros:", d8a == d8p, d8a)
cats = list(dict.fromkeys(o8a + d8a))
for k in cats:
    ov, dv = o22.get(k), d24.get(k)
    print(f"  {k}: official {ov}  derived {dv}")
print("official 2022 zero rows (inward):", off[(off["year"] == 2022) & (off["flag"] == "reported zero")]["counterpart_iso3"].tolist())
print("derived 2024 zero rows (inward):", len(der[(der["year"] == 2024) & (der["flag"] == "reported zero")]))

print("\n== s6-stock-source-mirror (official 2022 top 8 plus derived 2022 top 8)")
d8_22a, d8_22p = top(d22, 8, False), top(d22, 8, True)
print("derived 2022 top 8 same with or without zeros:", d8_22a == d8_22p, d8_22a)
mir = list(dict.fromkeys(o8a + [k for k in d8_22a if k not in o8a]))
for k in mir:
    print(f"  {k}: official {o22.get(k)}  derived 2022 {d22.get(k)}")

print("\n== derived status by year for the big three (GBR, AUS, FRA)")
for k in ("GBR", "AUS", "FRA"):
    dk = der[der["counterpart_iso3"] == k]
    st = {}
    for r in dk.itertuples():
        st[int(r.year)] = ("conf" if isinstance(r.flag, str) and "confidential" in r.flag else
                           ("ZERO" if r.flag == "reported zero" else f"{r.value:.4f}"))
    print(" ", k, st)

print("\n== rise year (official, build-up start 2019 expected)")
for k in t5_all:
    print(f"  {k} 2019:", view(off, 2019).get(k))

print("\n== outward (s6-outward-destinations)")
offo = sen[sen["data_type"].str.startswith("official") & (sen["measure"] == "outward_position")]
dero = sen[sen["data_type"].str.startswith("derived") & (sen["measure"] == "outward_position")]
ol, dl = int(offo["year"].max()), int(dero["year"].max())
oo, do = view(offo, ol), view(dero, dl)
o8oa, o8op = top(oo, 8, False), top(oo, 8, True)
d8oa, d8op = top(do, 8, False), top(do, 8, True)
print(f"official {ol} top 8 same:", o8oa == o8op, o8oa)
print(f"derived {dl} top 8 same:", d8oa == d8op, d8oa)
print(f"official {ol} zero rows:", offo[(offo["year"] == ol) & (offo["flag"] == "reported zero")]["counterpart_iso3"].tolist())
print(f"derived {dl} zero rows:", dero[(dero["year"] == dl) & (dero["flag"] == "reported zero")]["counterpart_iso3"].tolist())
catso = list(dict.fromkeys(o8oa + d8oa))
for k in catso:
    print(f"  {k}: official {oo.get(k)}  derived {do.get(k)}")
print("derived top 3 not in official (zeros count as listed):", [k for k in d8oa[:3] if k not in oo])
print("derived top 3 not in official (zeros count as not listed):",
      [k for k in d8oa[:3] if k not in oo or oo[k][1] == "reported zero"])

print("\n== instruments.py: official world totals per year and measure")
w = sen[sen["data_type"].str.startswith("official") & (sen["counterpart_type"] == "world total")]
print(w.groupby(["measure"]).size().to_dict(), " zero world totals:", int((w["flag"] == "reported zero").sum()))
