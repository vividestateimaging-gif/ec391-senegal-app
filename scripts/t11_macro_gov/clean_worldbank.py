#!/usr/bin/env python3
"""T1.1: build tidy long-format CSVs from the World Bank raw files.

Run:  python3 -I scripts/t11_macro_gov/clean_worldbank.py
Reads data/raw/{wdi,wgi,lpi,doing_business,wdi_archive}/ and writes to data/clean/:
  regions.csv, macro_gdp.csv, macro_poverty.csv, macro_trade.csv, macro_fdi.csv,
  macro_resources.csv, macro_social.csv, macro_prices.csv, macro_longrun.csv,
  gov_wgi.csv, gov_lpi.csv, gov_bready.csv, gov_doing_business.csv
Long format columns: iso3, country, year, indicator_code, indicator_name, value, unit, source
"""
import csv
import glob
import json
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import indicators as ind  # noqa: E402

REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
RAW = os.path.join(REPO, "data", "raw")
CLEAN = os.path.join(REPO, "data", "clean")
COLS = ["iso3", "country", "year", "indicator_code", "indicator_name", "value", "unit", "source"]
WDI_START = 2000
LONGRUN_START = 1960

# Codes used by non-World-Bank entities that some indices cover (kept, flagged in regions.csv)
EXTRA_NAMES = {"TWN": "Taiwan, China", "AIA": "Anguilla", "ANT": "Netherlands Antilles (former)",
               "COK": "Cook Islands", "GUF": "French Guiana", "JEY": "Jersey", "MTQ": "Martinique",
               "NIU": "Niue", "REU": "Reunion", "MSR": "Montserrat"}
ISO2_EXTRA = {"TW": "TWN"}
# Cities that Doing Business scored separately inside 11 large economies
DB_CITIES = {"Chittagong", "Dhaka", "Rio de Janeiro", "Sao Paulo", "Beijing", "Shanghai", "Jakarta",
             "Surabaya", "Delhi", "Mumbai", "Osaka", "Tokyo", "Mexico City", "Monterrey", "Kano",
             "Lagos", "Karachi", "Lahore", "Moscow", "St. Petersburg", "Los Angeles", "New York"}


def load_meta():
    d = json.load(open(os.path.join(RAW, "wdi", "country_metadata.json"), encoding="utf-8"))
    meta = {}
    for r in d[1]:
        meta[r["id"]] = {
            "iso3": r["id"], "iso2": r["iso2Code"], "country": r["name"].strip(),
            "region_code": r["region"]["id"], "region": r["region"]["value"].strip(),
            "income_code": r["incomeLevel"]["id"], "income_group": r["incomeLevel"]["value"].strip(),
            "lending_type": r["lendingType"]["value"].strip(), "capital_city": r["capitalCity"].strip(),
            "capital_lat": r["latitude"], "capital_lon": r["longitude"],
            "is_aggregate": int(r["region"]["id"] == "NA"),
        }
    return meta


META = load_meta()
ECON = {k for k, v in META.items() if not v["is_aggregate"]}
KEEP = ECON | set(ind.KEEP_AGGREGATES)
ISO2 = {v["iso2"]: k for k, v in META.items()}
ISO2.update(ISO2_EXTRA)


def name_of(iso3, fallback):
    if iso3 in META:
        return META[iso3]["country"]
    return EXTRA_NAMES.get(iso3, fallback)


def find_csv(folder, code):
    files = glob.glob(os.path.join(RAW, folder, code, "API_*.csv"))
    assert len(files) == 1, (folder, code, files)
    return files[0]


def read_wb_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    return rows[0][1], rows[2][1], rows[4], [r for r in rows[5:] if r]


def wb_csv_long(folder, code, unit, start, keep, source_label, allow_extra=False):
    path = find_csv(folder, code)
    data_source, updated, header, body = read_wb_csv(path)
    out = []
    for r in body:
        iso3, cname, iname = r[1], r[0], r[2]
        if iso3 not in keep and not (allow_extra and iso3 not in META):
            continue
        for y, v in zip(header[4:], r[4:]):
            if not y or v == "" or int(y) < start:
                continue
            out.append([iso3, name_of(iso3, cname), int(y), code, iname, float(v), unit,
                        f"{source_label} (updated {updated})"])
    return out


def write(name, rows, sort=True):
    df = pd.DataFrame(rows, columns=COLS)
    if sort:
        df = df.sort_values(["indicator_code", "iso3", "year"]).reset_index(drop=True)
    dup = df.duplicated(["iso3", "year", "indicator_code"]).sum()
    assert dup == 0, f"{name}: {dup} duplicate keys"
    path = os.path.join(CLEAN, name)
    df.to_csv(path, index=False)
    print(f"wrote data/clean/{name}: {len(df):,} rows, {df.iso3.nunique()} codes, "
          f"{df.indicator_code.nunique()} indicators, years {df.year.min()}-{df.year.max()}")
    return df


def regions():
    rows = [dict(v) for v in sorted(META.values(), key=lambda v: (v["is_aggregate"], v["iso3"]))]
    cols = ["iso3", "iso2", "country", "region_code", "region", "income_code", "income_group",
            "lending_type", "capital_city", "capital_lat", "capital_lon", "is_aggregate", "note"]
    for v in rows:
        v["note"] = "World Bank aggregate, not an economy" if v["is_aggregate"] else ""
        if v["is_aggregate"]:  # the API uses "NA" as a placeholder, which pandas reads as missing
            v["region_code"] = ""
            v["income_code"] = ""
        if v["iso2"] == "NA":
            v["note"] = "ISO2 code NA is Namibia. Read this file with keep_default_na=False"
    extra = [{"iso3": k, "iso2": "", "country": n, "region_code": "", "region": "", "income_code": "",
              "income_group": "", "lending_type": "", "capital_city": "", "capital_lat": "",
              "capital_lon": "", "is_aggregate": 0,
              "note": "Not a World Bank economy. Appears only in some index coverage (WGI, LPI, Doing Business or PWT). No WB region."}
             for k, n in sorted(EXTRA_NAMES.items())]
    df = pd.DataFrame(rows + extra)[cols]
    df.to_csv(os.path.join(CLEAN, "regions.csv"), index=False)
    print(f"wrote data/clean/regions.csv: {len(df)} rows "
          f"({len(ECON)} WB economies, {sum(v['is_aggregate'] for v in META.values())} aggregates, "
          f"{len(extra)} non-WB entities); Sub-Saharan Africa economies: "
          f"{sum(1 for v in META.values() if v['region_code'] == 'SSF')}")


def wdi_themes():
    by_theme = {}
    for code, theme, unit in ind.WDI_SERIES:
        if theme == "gov_bready":
            rows = wb_csv_long("wdi", code, unit, 0, KEEP,
                               "World Bank B-READY 2025, via WDI API source 2")
        else:
            rows = wb_csv_long("wdi", code, unit, WDI_START, KEEP,
                               "World Bank WDI, API source 2")
        by_theme.setdefault(theme, []).extend(rows)
    # Archived $2.15 a day (2017 PPP) poverty line, from the WDI archive (source 57)
    v = ind.ARCHIVE_POVERTY_VERSION
    d = json.load(open(os.path.join(RAW, "wdi_archive", f"SI.POV.DDAY_v{v}_all.json"), encoding="utf-8"))
    upd = d.get("lastupdated", "")
    n_arch = 0
    for r in d["source"]["data"]:
        if r["value"] is None:
            continue
        var = {x["concept"]: x for x in r["variable"]}
        iso3 = var["Country"]["id"]
        year = int(var["Time"]["value"])
        if iso3 not in KEEP or year < WDI_START:
            continue
        assert var["Version"]["id"] == v and var["Series"]["id"] == "SI.POV.DDAY"
        by_theme["macro_poverty"].append([
            iso3, name_of(iso3, var["Country"]["value"]), year, f"SI.POV.DDAY_ARCHIVE_{v}",
            "Poverty headcount ratio at $2.15 a day (2017 PPP) (% of population), WDI archive version "
            "2025 Apr (the line WDI used Sep 2022 to May 2025)",
            float(r["value"]), "% of population (line: $2.15 a day, 2017 PPP)",
            f"World Bank WDI archive, API source 57, version {v} (updated {upd})"])
        n_arch += 1
    print(f"archived $2.15 poverty rows kept: {n_arch}")
    for theme, rows in sorted(by_theme.items()):
        write(f"{theme}.csv", rows)


def longrun():
    peers = json.load(open(os.path.join(REPO, "config", "peers.json"), encoding="utf-8"))
    keep = set(peers["countries"]) | set(ind.KEEP_AGGREGATES)
    units = {c: u for c, _t, u in ind.WDI_SERIES}
    rows = []
    for code in ind.LONGRUN_SERIES:
        rows += wb_csv_long("wdi", code, units[code], LONGRUN_START, keep,
                            "World Bank WDI, API source 2")
    write("macro_longrun.csv", rows)


def wgi():
    main_rows, unc_rows = [], []
    for code, _theme, unit in ind.WGI_SERIES:
        rows = wb_csv_long("wgi", code, unit, 1996, ECON, "World Bank WGI 2026, API source 3",
                           allow_extra=True)
        if code.endswith((".EST", ".SC")):
            main_rows += rows
        else:
            unc_rows += rows
    write("gov_wgi.csv", main_rows)
    write("gov_wgi_uncertainty.csv", unc_rows)


def lpi():
    rows = []
    for code, _theme, unit in ind.LPI_SERIES:
        jpath = os.path.join(RAW, "lpi", f"{code}_source66.json")
        if os.path.exists(jpath):
            d = json.load(open(jpath, encoding="utf-8"))
            upd = d[0].get("lastupdated", "")
            for r in d[1]:
                if r["value"] is None:
                    continue
                iso3 = r["countryiso3code"] or ISO2.get(r["country"]["id"], "")
                assert iso3, r
                if iso3 in META and iso3 not in ECON:
                    continue
                rows.append([iso3, name_of(iso3, r["country"]["value"]), int(r["date"]), code,
                             r["indicator"]["value"], float(r["value"]), unit,
                             f"World Bank LPI, API source 66 (updated {upd})"])
        else:
            rows += wb_csv_long("lpi", code, unit, 0, ECON, "World Bank LPI, API source 66",
                                allow_extra=True)
    write("gov_lpi.csv", rows)


def doing_business():
    rows = []
    dropped = set()
    for code, _theme, unit in ind.DB_SERIES:
        d = json.load(open(os.path.join(RAW, "doing_business", f"{code}.json"), encoding="utf-8"))
        upd = d[0].get("lastupdated", "")
        recs = [r for r in d[1] if r["value"] is not None]
        for r in recs:
            r["_iso3"] = r["countryiso3code"] or ISO2.get(r["country"]["id"], "")
        # Doing Business also scored 2 cities in 11 large economies (e.g. Lagos and Kano for Nigeria).
        # Those records share the national ISO3 code. Keep only the national record.
        # (Matching on names does not work: many national names changed since 2021, e.g. Cote d'Ivoire.)
        for r in recs:
            iso3 = r["_iso3"]
            if iso3 not in ECON and iso3 not in EXTRA_NAMES:
                continue
            if r["country"]["value"].strip() in DB_CITIES:
                dropped.add((iso3, r["country"]["value"].strip()))
                continue
            y = int(r["date"])
            rows.append([iso3, name_of(iso3, r["country"]["value"]), y, code, r["indicator"]["value"],
                         float(r["value"]), unit,
                         f"World Bank Doing Business, API source 1 (updated {upd}). Year = data year, "
                         f"edition = year + 1 (2019 = DB2020)"])
    print("Doing Business subnational (city) records dropped:", sorted(dropped))
    df = write("gov_doing_business.csv", rows)
    n_rank = df[(df.indicator_code == "IC.BUS.EASE.XQ") & (df.year == 2019)].shape[0]
    assert n_rank == 190, f"expected 190 ranked economies in DB2020, got {n_rank}"


def main():
    regions()
    wdi_themes()
    longrun()
    wgi()
    lpi()
    doing_business()


if __name__ == "__main__":
    main()
