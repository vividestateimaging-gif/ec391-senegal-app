"""T1.3 GVC data: build clean GVC files from OECD TiVA 2025 and UNCTAD-Eora.

Run from the repo root:
    python3 scripts/t13_gvc/build_gvc.py

Reads only files in data/raw/ (see data/manifest/T1.3.csv for URLs and dates).
Writes:
    data/clean/gvc_country_year.csv                    one row per source x economy x year
    data/clean/gvc_sector.csv                          one row per source x economy x year x sector
    data/clean/gvc_tiva_forward_by_foreign_industry.csv TiVA forward measure split by the
                                                       FOREIGN exporting industry
    data/clean/gvc_export_crosscheck.csv               source gross exports vs WDI exports
The World Bank (WITS) GVC files are built by wits_gvc_trade_aggregate.py.

Units: values in current USD million. Shares in percent (0 to 100).
Every float column in the four files is written with 4 decimals, so a value shown
with 1 or 2 decimals on the site is rounded once, from the clean value, at the display step.
"""
from pathlib import Path
import json
import numpy as np
import openpyxl
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
CLEAN = ROOT / "data" / "clean"

TIVA_SRC = "OECD TiVA 2025 edition"
EORA_SRC = "UNCTAD-Eora GVC database (2018 update rev0323)"
VAL_UNIT = "USD million (current)"
SHARE_UNIT = "percent of gross exports"

# Countries the UNCTAD-Eora page says to exclude for data quality (saved page:
# data/raw/unctad_eora_gvc/unctadgvc_page_2026-11-07.html). Their values are 0 placeholders.
EORA_EXCLUDED = ["Belarus", "Benin", "Burkina Faso", "Congo", "Eritrea", "Ethiopia", "Guinea",
                 "Guyana", "Libya", "Moldova", "Serbia", "Sudan", "Yemen", "Zimbabwe", "Former USSR"]
# Eora codes that differ from ISO 3166 alpha-3
EORA_TO_ISO = {"SUD": "SDN", "SDS": "SSD"}
# Not economies: dropped from the clean files
EORA_DROP = ["Rest of World", "Former USSR"]

TIVA_SSA = ["SEN", "CIV", "NGA", "CMR", "COD", "AGO", "STP", "ZAF"]


def wits_regions():
    """World Bank region by code, from the WITS GVC country list (CR line endings)."""
    raw = (RAW / "wits_gvc" / "gvc-countries.csv").read_bytes().decode("utf-8-sig")
    lines = [l for l in raw.replace("\r\n", "\n").replace("\r", "\n").split("\n") if l.strip()]
    from io import StringIO
    df = pd.read_csv(StringIO("\n".join(lines)))
    df = df.loc[:, ~df.columns.str.startswith("Unnamed")]
    return dict(zip(df["country_code"], df["Region"]))


def eora_status(year):
    if year <= 2015:
        return "Eora MRIO estimate"
    if year <= 2017:
        return "provisional beta result (source page)"
    return "nowcast based on IMF WEO (source page)"


# ---------------------------------------------------------------- UNCTAD-Eora
def eora_name_to_code():
    s = pd.read_csv(RAW / "unctad_eora_gvc" / "share_of_FVA_by_sector.csv", header=None, skiprows=1).iloc[:, :5]
    s.columns = ["country", "eora_code", "kind", "sector", "value"]
    return dict(s[["country", "eora_code"]].drop_duplicates().values)


def build_eora_country(regions):
    m = pd.read_csv(RAW / "unctad_eora_gvc" / "Database_GVC_2018update_rev0323.csv", index_col=0)
    m = m.loc[:, ~m.columns.str.startswith("Unnamed")].copy()
    long = m.reset_index().melt(id_vars=m.index.name or "index", var_name="var", value_name="val")
    long.columns = ["country", "var", "val"]
    long["measure"] = long["var"].str.extract(r"^([A-Za-z_]+)\d{4}$")[0]
    long["year"] = long["var"].str.extract(r"(\d{4})$")[0].astype(int)
    w = long.pivot_table(index=["country", "year"], columns="measure", values="val").reset_index()
    w = w[~w["country"].isin(EORA_DROP)].copy()

    n2c = eora_name_to_code()
    w["eora_code"] = w["country"].map(n2c)
    assert w["eora_code"].notna().all(), w.loc[w["eora_code"].isna(), "country"].unique()
    w["iso3"] = w["eora_code"].replace(EORA_TO_ISO)
    w["wb_region"] = w["eora_code"].map(regions)

    # source units are thousand USD: convert to USD million
    for c in ["DVA", "DVX", "FVA", "GVC", "VA_exp"]:
        w[c] = w[c] / 1000.0

    out = pd.DataFrame({
        "iso3": w["iso3"], "year": w["year"],
        "gross_exports": w["VA_exp"], "fva": w["FVA"], "dva": w["DVA"], "dvx": w["DVX"],
    })
    gx = out["gross_exports"].where(out["gross_exports"] > 0)
    out["backward_share"] = out["fva"] / gx * 100
    out["forward_share"] = out["dvx"] / gx * 100
    out["participation"] = w["GVC"].values / gx * 100
    out["source"] = EORA_SRC
    out["country"] = w["country"].values
    out["wb_region"] = w["wb_region"].values
    out["data_status"] = out["year"].map(eora_status)
    out["quality_flag"] = ""
    excl = w["country"].isin(EORA_EXCLUDED).values
    out.loc[excl, "quality_flag"] = "excluded by source for data quality: values are 0 placeholders, set blank"
    out.loc[excl, ["gross_exports", "fva", "dva", "dvx", "backward_share", "forward_share", "participation"]] = np.nan
    out["notes"] = "gross_exports = VA_exp = DVA + FVA (source definition). participation = GVC / VA_exp = (FVA + DVX) / gross exports"

    # identity checks
    chk = (w["GVC"] - (w["FVA"] + w["DVX"])).abs() / w["GVC"].abs().replace(0, np.nan)
    print(f"[eora] max relative gap GVC vs FVA+DVX: {chk.max():.2e}")
    chk2 = (w["VA_exp"] - (w["DVA"] + w["FVA"])).abs() / w["VA_exp"].abs().replace(0, np.nan)
    print(f"[eora] max relative gap VA_exp vs DVA+FVA: {chk2.max():.2e}")
    print(f"[eora] economies: {out['iso3'].nunique()} ({int(excl.sum() / 29)} flagged excluded), years {out.year.min()}-{out.year.max()}")
    return out


def build_eora_sector():
    s = pd.read_csv(RAW / "unctad_eora_gvc" / "share_of_FVA_by_sector.csv", header=None, skiprows=1).iloc[:, :5]
    s.columns = ["country", "eora_code", "kind", "sector", "value"]
    std26 = list(s.loc[s["eora_code"] == "SEN", "sector"])  # Eora26 classification, in file order
    sets = s.groupby("eora_code")["sector"].apply(lambda x: list(x) == std26)
    keep = sets[sets].index
    s = s[s["eora_code"].isin(keep) & ~s["eora_code"].isin(["ROW", "USR"])].copy()

    # sector numbers from the World Bank WITS GVC sector list (same Eora26 order)
    sec = pd.read_csv(RAW / "wits_gvc" / "gvc-sectors.csv", encoding="utf-8-sig")
    sec = sec[sec["source"] == "eora"].copy()
    sec["name"] = sec["sect_name"].str.replace(r"^\d+-", "", regex=True)
    name2num = dict(zip(sec["name"], sec["sect"]))
    s["sector_num"] = s["sector"].map(name2num)
    assert s["sector_num"].notna().all(), s.loc[s["sector_num"].isna(), "sector"].unique()

    out = pd.DataFrame({
        "source": EORA_SRC,
        "iso3": s["eora_code"].replace(EORA_TO_ISO).values,
        "country": s["country"].values,
        "year": 2015,
        "sector_code": ["EORA26_%02d" % n for n in s["sector_num"]],
        "sector_name": s["sector"].values,
        "sector_level": "base (Eora26)",
        "gross_exports": np.nan, "fva": np.nan, "dva": np.nan,
        "backward_share": s["value"].values * 100,
        "sector_share_of_exports": np.nan,
        "value_unit": VAL_UNIT,
    })
    flag = np.where((out["backward_share"] < 0) | (out["backward_share"] > 100), "implausible value outside 0-100", "")
    out["quality_flag"] = flag
    excl_codes = [c for n, c in eora_name_to_code().items() if n in EORA_EXCLUDED]
    out.loc[out["sector_name"] == "Re-export & Re-import", "quality_flag"] = \
        "re-exports: near 100 percent foreign by construction, not a real industry"
    excl = out["iso3"].isin([EORA_TO_ISO.get(c, c) for c in excl_codes])
    out.loc[excl, "quality_flag"] = "country excluded by source for data quality: value set blank"
    out.loc[excl, "backward_share"] = np.nan
    out["notes"] = "year from file header (web page says 2017). FVA share only, no export values"
    print(f"[eora-sector] countries with the common Eora26 classification: {out['iso3'].nunique()}")
    return out


# ---------------------------------------------------------------- OECD TiVA
def read_tiva(name):
    d = pd.read_csv(RAW / "oecd_tiva" / name)
    return d[["MEASURE", "REF_AREA", "Reference area", "ACTIVITY", "Economic activity", "COUNTERPART_AREA",
              "UNIT_MEASURE", "TIME_PERIOD", "OBS_VALUE", "UNIT_MULT"]]


def tiva_base_activities():
    wb = openpyxl.load_workbook(RAW / "oecd_tiva" / "TiVA_2025_structure_coverage.xlsx", read_only=True, data_only=True)
    ws = wb["Activities-Branches"]
    base = []
    # first table on the sheet: item number in column B, Data Explorer code in column C, items 1 to 50
    for row in ws.iter_rows(min_row=1, values_only=True):
        if isinstance(row[1], int) and row[1] == len(base) + 1 and row[2]:
            base.append(str(row[2]).strip())
        if len(base) == 50:
            break
    assert len(base) == 50, base
    return base


def build_tiva_country(regions):
    lv = read_tiva("tiva2025_mainlv_total_allareas.csv")
    sh = read_tiva("tiva2025_mainsh_total_allareas.csv")
    assert set(lv["UNIT_MULT"]) == {6}, "levels expected in millions"
    assert set(sh["UNIT_MULT"]) == {0}
    lvw = lv.pivot_table(index=["REF_AREA", "TIME_PERIOD"], columns="MEASURE", values="OBS_VALUE")
    shw = sh.pivot_table(index=["REF_AREA", "TIME_PERIOD"], columns="MEASURE", values="OBS_VALUE")
    names = dict(lv[["REF_AREA", "Reference area"]].drop_duplicates().values)
    df = lvw.join(shw, rsuffix="_SH").reset_index()
    # economies only: 3-letter codes that are not region/aggregate codes
    aggs = {"OECD", "APEC", "EU15", "EU28", "EA19", "G20", "NAFTA", "WXD", "WXOECD", "ASEAN", "S2", "S2_S8",
            "A5_A7", "E", "F", "W", "W_O", "EU27_2020", "EU28XEU15"}
    df = df[~df["REF_AREA"].isin(aggs)].copy()
    out = pd.DataFrame({
        "iso3": df["REF_AREA"], "year": df["TIME_PERIOD"].astype(int),
        "gross_exports": df["EXGR"], "fva": df["EXGR_FVA"], "dva": df["EXGR_DVA"],
    })
    out["backward_share"] = df["EXGR_FVA_SH"]          # published, percent of gross exports
    out["forward_share"] = df["FEXGR_DVA"]             # published, percent of total gross exports
    out["dvx"] = out["forward_share"] / 100 * out["gross_exports"]   # derived: no level published
    out["participation"] = out["backward_share"] + out["forward_share"]
    out["source"] = TIVA_SRC
    out["country"] = df["REF_AREA"].map(names).values
    out["wb_region"] = df["REF_AREA"].map(regions).values
    out["data_status"] = "OECD TiVA 2025 published value"
    out["quality_flag"] = ""
    out["notes"] = ("backward_share = EXGR_FVA share and forward_share = FEXGR_DVA share, both as published. "
                    "dvx is derived as forward_share x gross_exports because TiVA publishes no DVX level.")
    # checks
    gap = (out["fva"] / out["gross_exports"] * 100 - out["backward_share"]).abs()
    print(f"[tiva] max gap |FVA/EXGR*100 - published FVA share|: {gap.max():.3f} pp")
    gap2 = ((out["fva"] + out["dva"]) / out["gross_exports"] * 100 - 100).abs()
    print(f"[tiva] max gap |(FVA+DVA)/EXGR - 100%|: {gap2.max():.3f} pp")
    print(f"[tiva] economies: {out['iso3'].nunique()}, years {out.year.min()}-{out.year.max()}")
    return out


def build_tiva_sector(base):
    lv = read_tiva("tiva2025_mainlv_industry_ssa.csv")
    sh = read_tiva("tiva2025_mainsh_industry_ssa.csv")
    lv = lv[lv["REF_AREA"].isin(TIVA_SSA)]
    sh = sh[sh["REF_AREA"].isin(TIVA_SSA)]
    names = dict(lv[["REF_AREA", "Reference area"]].drop_duplicates().values)
    act_names = dict(lv[["ACTIVITY", "Economic activity"]].drop_duplicates().values)
    idx = ["REF_AREA", "ACTIVITY", "TIME_PERIOD"]
    lvw = lv.pivot_table(index=idx, columns="MEASURE", values="OBS_VALUE")
    bw = sh[sh["MEASURE"] == "EXGR_FVA"].set_index(idx)["OBS_VALUE"].rename("FVA_SH")
    df = lvw.join(bw).reset_index()
    tot = df[df["ACTIVITY"] == "_T"].set_index(["REF_AREA", "TIME_PERIOD"])["EXGR"].rename("EXGR_T")
    df = df.join(tot, on=["REF_AREA", "TIME_PERIOD"])

    # check base industries add up to the total
    b = df[df["ACTIVITY"].isin(base)].groupby(["REF_AREA", "TIME_PERIOD"])["EXGR"].sum()
    gap = ((b - tot) / tot).abs()
    print(f"[tiva-sector] max relative gap sum(50 base industries) vs total EXGR: {gap.max():.2e}")

    out = pd.DataFrame({
        "source": TIVA_SRC,
        "iso3": df["REF_AREA"].values,
        "country": df["REF_AREA"].map(names).values,
        "year": df["TIME_PERIOD"].astype(int).values,
        "sector_code": df["ACTIVITY"].values,
        "sector_name": df["ACTIVITY"].map(act_names).values,
        "sector_level": np.where(df["ACTIVITY"].isin(base), "base (TiVA 50 industries)",
                                 np.where(df["ACTIVITY"] == "_T", "total", "aggregate of base industries")),
        "gross_exports": df["EXGR"].values, "fva": df["EXGR_FVA"].values, "dva": df["EXGR_DVA"].values,
        "backward_share": df["FVA_SH"].values,
        "sector_share_of_exports": (df["EXGR"] / df["EXGR_T"] * 100).values,
        "value_unit": VAL_UNIT,
    })
    out["quality_flag"] = np.where(out["gross_exports"] <= 0, "no exports in this industry", "")
    out["notes"] = ""
    return out


def build_tiva_forward_foreign(base):
    sh = read_tiva("tiva2025_mainsh_industry_ssa.csv")
    lv = read_tiva("tiva2025_mainlv_total_allareas.csv")
    sh = sh[(sh["MEASURE"] == "FEXGR_DVA") & sh["REF_AREA"].isin(TIVA_SSA)].copy()
    assert set(sh["UNIT_MEASURE"]) == {"PT_EXGR_T"}
    tot = lv[(lv["MEASURE"] == "EXGR")].set_index(["REF_AREA", "TIME_PERIOD"])["OBS_VALUE"].rename("EXGR_T")
    sh = sh.join(tot, on=["REF_AREA", "TIME_PERIOD"])
    out = pd.DataFrame({
        "iso3": sh["REF_AREA"].values,
        "country": sh["Reference area"].values,
        "year": sh["TIME_PERIOD"].astype(int).values,
        "foreign_export_industry_code": sh["ACTIVITY"].values,
        "foreign_export_industry_name": sh["Economic activity"].values,
        "industry_level": np.where(sh["ACTIVITY"].isin(base), "base (TiVA 50 industries)",
                                   np.where(sh["ACTIVITY"] == "_T", "total", "aggregate of base industries")),
        "dvx_share_of_total_exports": sh["OBS_VALUE"].values,
        "dvx": (sh["OBS_VALUE"] / 100 * sh["EXGR_T"]).values,
        "source": TIVA_SRC,
    })
    # Meaning (see report): FEXGR_DVA = this country's domestic value added inside OTHER countries' gross exports,
    # split by the industry of those foreign exports (TiVA dimension 'Exp ind'). Share = percent of this country's
    # TOTAL gross exports, as published. dvx (USD million) derived = share x total gross exports.
    t = out[out["foreign_export_industry_code"] == "_T"].set_index(["iso3", "year"])["dvx_share_of_total_exports"]
    s = out[out["industry_level"].str.startswith("base")].groupby(["iso3", "year"])["dvx_share_of_total_exports"].sum()
    print(f"[tiva-forward] max gap sum(base industries) vs total share: {(s - t).abs().max():.3f} pp")
    return out


# ---------------------------------------------------------------- WDI cross-check
def build_crosscheck(cy):
    j = json.loads((RAW / "worldbank" / "t13_wdi_NE.EXP.GNFS.CD_1990-2024.json").read_text())
    w = pd.DataFrame([{"iso3": r["countryiso3code"], "year": int(r["date"]), "wdi_exports": r["value"]} for r in j[1]])
    w["wdi_exports"] = w["wdi_exports"] / 1e6
    x = cy[cy["iso3"].isin(w["iso3"].unique())][["iso3", "year", "source", "gross_exports"]]
    x = x.merge(w, on=["iso3", "year"], how="left")
    x["ratio_to_wdi_pct"] = x["gross_exports"] / x["wdi_exports"] * 100
    x["wdi_series"] = "NE.EXP.GNFS.CD Exports of goods and services (current US$), converted to USD million"
    return x.sort_values(["iso3", "source", "year"])


def main():
    regions = wits_regions()
    base = tiva_base_activities()
    cy = pd.concat([build_tiva_country(regions), build_eora_country(regions)], ignore_index=True)
    cols = ["iso3", "year", "gross_exports", "fva", "dva", "dvx", "backward_share", "forward_share",
            "participation", "source", "country", "wb_region", "data_status", "quality_flag", "notes"]
    cy = cy[cols].sort_values(["source", "iso3", "year"]).reset_index(drop=True)
    cy.insert(cy.columns.get_loc("source") + 1, "value_unit", VAL_UNIT)
    cy.insert(cy.columns.get_loc("value_unit") + 1, "share_unit", SHARE_UNIT)
    cy.to_csv(CLEAN / "gvc_country_year.csv", index=False, float_format="%.4f")
    print(f"wrote gvc_country_year.csv: {len(cy)} rows")

    sec = pd.concat([build_tiva_sector(base), build_eora_sector()], ignore_index=True)
    sec = sec.sort_values(["source", "iso3", "year", "sector_code"]).reset_index(drop=True)
    sec.to_csv(CLEAN / "gvc_sector.csv", index=False, float_format="%.4f")
    print(f"wrote gvc_sector.csv: {len(sec)} rows")

    fw = build_tiva_forward_foreign(base).sort_values(["iso3", "year", "foreign_export_industry_code"])
    fw.to_csv(CLEAN / "gvc_tiva_forward_by_foreign_industry.csv", index=False, float_format="%.4f")
    print(f"wrote gvc_tiva_forward_by_foreign_industry.csv: {len(fw)} rows")

    xc = build_crosscheck(cy)
    # Four decimals, like the three files above, so the analysis rounds once at the display step.
    # The Wave 1 setting of two decimals made the analysis round twice: Senegal's 2001 Eora ratio
    # of 68.354 was stored as 68.35 and shown as 68.3 (changed 2026-11-28).
    xc.to_csv(CLEAN / "gvc_export_crosscheck.csv", index=False, float_format="%.4f")
    print(f"wrote gvc_export_crosscheck.csv: {len(xc)} rows")


if __name__ == "__main__":
    main()
