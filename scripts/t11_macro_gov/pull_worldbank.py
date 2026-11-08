#!/usr/bin/env python3
"""T1.1: download World Bank series (WDI, WGI, LPI, Doing Business, WDI archive).

Run from anywhere with:  python3 -I scripts/t11_macro_gov/pull_worldbank.py --group wdi
Groups: meta, wdi, wgi, lpi, db, archive (default: all).

Raw files land in data/raw/<folder>/ untouched:
- CSV bulk downloads (api.worldbank.org/v2/en/indicator/<code>?downloadformat=csv&source=<id>)
  are saved as data/raw/<folder>/_zips/<code>.zip (git-ignored) and extracted, byte for byte,
  into data/raw/<folder>/<code>/.
- Every CSV download is cross-checked against the JSON API for SEN, CIV, GHA, MLI, SSF, WLD.
- Doing Business (source 1) and the WDI archive (source 57) are saved as JSON API responses,
  because the CSV route for those sources returns wrong numbers (see indicators.py).
Each folder gets a download_log.csv that write_manifest.py turns into data/manifest/T1.1.csv.
"""
import argparse
import csv
import datetime
import hashlib
import io
import json
import os
import shutil
import sys
import time
import zipfile

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import indicators as ind  # noqa: E402

REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
RAW = os.path.join(REPO, "data", "raw")
API = "https://api.worldbank.org/v2"
TODAY = datetime.date.today().isoformat()
CHECK_COUNTRIES = ["SEN", "CIV", "GHA", "MLI", "SSF", "WLD"]

SOURCE_NAMES = {
    2: "World Development Indicators",
    3: "Worldwide Governance Indicators",
    66: "Logistics Performance Index",
}

SESSION = requests.Session()
SESSION.headers["User-Agent"] = "EC391 Senegal country app data pull (Boston University class project)"

LOG_FIELDS = ["file", "url", "retrieved", "sha256", "bytes", "data_source", "last_updated",
              "rows", "check"]


def get(url):
    last = None
    for attempt in range(5):
        try:
            r = SESSION.get(url, timeout=180)
            if r.status_code == 200:
                return r
            last = f"HTTP {r.status_code}"
        except requests.RequestException as e:  # network hiccup, retry
            last = str(e)
        time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"download failed after retries: {url} ({last})")


def rel(path):
    return os.path.relpath(path, REPO)


class Log:
    def __init__(self, folder):
        self.path = os.path.join(RAW, folder, "download_log.csv")
        self.rows = {}
        if os.path.exists(self.path):
            with open(self.path, newline="", encoding="utf-8") as f:
                for r in csv.DictReader(f):
                    self.rows[r["file"]] = r

    def add(self, **kw):
        self.rows[kw["file"]] = {k: kw.get(k, "") for k in LOG_FIELDS}
        self.save()

    def save(self):
        with open(self.path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=LOG_FIELDS)
            w.writeheader()
            for k in sorted(self.rows):
                w.writerow(self.rows[k])


def read_wb_csv(path):
    """Return (data_source, last_updated, header, rows) for a World Bank API_*.csv file."""
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    data_source = rows[0][1]
    last_updated = rows[2][1]
    header = rows[4]
    body = [r for r in rows[5:] if r]
    return data_source, last_updated, header, body


def json_values(code, source_id, countries):
    url = (f"{API}/country/{';'.join(countries)}/indicator/{code}?source={source_id}"
           f"&format=json&per_page=5000")
    d = get(url).json()
    if not isinstance(d, list) or len(d) < 2 or d[1] is None:
        return {}
    assert d[0]["pages"] == 1, url
    return {(r["countryiso3code"], r["date"]): r["value"] for r in d[1] if r["value"] is not None}


def csv_series(code, source_id, folder, log):
    url = f"{API}/en/indicator/{code}?downloadformat=csv&source={source_id}"
    r = get(url)
    content = r.content
    zdir = os.path.join(RAW, folder, "_zips")
    os.makedirs(zdir, exist_ok=True)
    zpath = os.path.join(zdir, f"{code}.zip")
    with open(zpath, "wb") as f:
        f.write(content)
    out = os.path.join(RAW, folder, code)
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(out)
    with zipfile.ZipFile(io.BytesIO(content)) as z:
        names = z.namelist()
        for n in names:  # flat archive, refuse anything with a path
            if os.path.basename(n) != n:
                raise RuntimeError(f"unexpected path in zip {n}")
        z.extractall(out)
    data_csv = [n for n in names if n.startswith("API_")]
    assert len(data_csv) == 1, names
    data_path = os.path.join(out, data_csv[0])
    data_source, last_updated, header, body = read_wb_csv(data_path)
    expected = SOURCE_NAMES[source_id]
    check_countries = CHECK_COUNTRIES
    served_note = ""
    if data_source != expected:
        # The CSV route serves the WDI copy when a series also lives in WDI (LP.LPI.OVRL.XQ).
        # Accept that only if every value matches the requested source for all countries.
        if data_source == SOURCE_NAMES[2]:
            check_countries = ["all"]
            served_note = f"CSV served from WDI copy, checked against source {source_id} for all economies. "
        else:
            raise RuntimeError(f"{code}: CSV says data source '{data_source}', expected '{expected}'")
    if body[0][3] != code and not any(row[3] == code for row in body):
        raise RuntimeError(f"{code}: indicator code not found in CSV")

    # Cross-check the CSV against the JSON API for the focus countries and aggregates
    years = header[4:]
    csv_vals = {}
    for row in body:
        if check_countries == ["all"] or row[1] in check_countries:
            for y, v in zip(years, row[4:]):
                if y and v != "":
                    csv_vals[(row[1], y)] = float(v)
    if check_countries == ["all"]:
        url_all = f"{API}/country/all/indicator/{code}?source={source_id}&format=json&per_page=20000"
        d = get(url_all).json()
        assert d[0]["pages"] == 1, url_all
        js = {(r["countryiso3code"], r["date"]): r["value"] for r in d[1] if r["value"] is not None}
    else:
        js = json_values(code, source_id, check_countries)
    keys = set(csv_vals) | set(js)
    bad = []
    for k in sorted(keys):
        a, b = csv_vals.get(k), js.get(k)
        if a is None or b is None or abs(a - float(b)) > 1e-9 * max(1.0, abs(a)):
            bad.append(f"{k[0]}{k[1]}:csv={a},json={b}")
    check = served_note + f"json cross-check {len(keys)} values, {len(bad)} mismatches"
    if bad:
        check += " [" + "; ".join(bad[:5]) + "]"
    if served_note:
        # Keep the WDI copy as a record, but save the requested source as JSON and use that.
        both = [k for k in keys if k in csv_vals and k in js]
        n_round = sum(1 for k in both if 1e-9 < abs(csv_vals[k] - float(js[k])) <= 0.005 + 1e-9)
        n_big = sum(1 for k in both if abs(csv_vals[k] - float(js[k])) > 0.005 + 1e-9)
        n_2022 = sum(1 for k in csv_vals if k[1] == "2022")
        n_2023 = sum(1 for k in js if k[1] == "2023")
        n_blank = sum(1 for k in js if not k[0])
        check = (served_note + f"{len(both)} matching keys: {n_round} differ only by rounding to 2 decimals, "
                 f"{n_big} differ by more. The CSV labels the latest edition 2022 ({n_2022} values) where "
                 f"source {source_id} says 2023 ({n_2023} values). {n_blank} source records have a blank ISO3 "
                 f"code (mapped from ISO2 in the clean step). NOT USED in clean data, which uses "
                 f"{code}_source{source_id}.json")
        jpath = os.path.join(RAW, folder, f"{code}_source{source_id}.json")
        url_all = f"{API}/country/all/indicator/{code}?source={source_id}&format=json&per_page=20000"
        json_save(url_all, jpath, log, note=f"{SOURCE_NAMES[source_id]} (World Bank API source {source_id})")
        bad = []
    log.add(file=rel(data_path), url=url, retrieved=TODAY,
            sha256=hashlib.sha256(content).hexdigest(), bytes=len(content),
            data_source=data_source, last_updated=last_updated, rows=len(body), check=check)
    print(f"{code}: {data_source} updated {last_updated}, {len(body)} rows, {check[:400]}", flush=True)
    return bad


def json_save(url, path, log, note=""):
    r = get(url)
    d = r.json()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(r.content)
    if isinstance(d, list):
        meta = d[0]
        n = len(d[1] or [])
        assert meta.get("pages", 1) == 1, f"paging needed for {url}"
        last = meta.get("lastupdated", "")
    else:
        meta = {k: v for k, v in d.items() if k != "source"}
        n = len(d["source"]["data"])
        assert meta.get("pages", 1) == 1, f"paging needed for {url}"
        last = meta.get("lastupdated", "")
    log.add(file=rel(path), url=url, retrieved=TODAY, sha256=hashlib.sha256(r.content).hexdigest(),
            bytes=len(r.content), data_source=note, last_updated=last, rows=n, check="")
    print(f"saved {rel(path)}: {n} records, updated {last}", flush=True)


def group_meta():
    log = Log("wdi")
    json_save(f"{API}/country?format=json&per_page=400", os.path.join(RAW, "wdi", "country_metadata.json"),
              log, note="World Bank API country metadata (region, income, capital)")


def group_csv(series, source_id, folder):
    log = Log(folder)
    all_bad = {}
    for code, _theme, _unit in series:
        bad = csv_series(code, source_id, folder, log)
        if bad:
            all_bad[code] = bad
        time.sleep(0.3)
    if all_bad:
        print("CROSS-CHECK MISMATCHES:", json.dumps(all_bad, indent=1)[:3000])


def group_db():
    log = Log("doing_business")
    for code, _theme, _unit in ind.DB_SERIES:
        url = f"{API}/country/all/indicator/{code}?source={ind.DB_SOURCE_ID}&format=json&per_page=20000"
        json_save(url, os.path.join(RAW, "doing_business", f"{code}.json"), log,
                  note="Doing Business (World Bank API source 1)")


def group_archive():
    log = Log("wdi_archive")
    v = ind.ARCHIVE_POVERTY_VERSION
    url = (f"{API}/sources/{ind.ARCHIVE_SOURCE_ID}/country/all/series/SI.POV.DDAY/version/{v}"
           f"/time/all?format=json&per_page=30000")
    json_save(url, os.path.join(RAW, "wdi_archive", f"SI.POV.DDAY_v{v}_all.json"), log,
              note=f"WDI Database Archives (source 57), version {v}")
    # Evidence of which poverty line each archive version carries (the archive label is stale)
    for ver in ["202207", "202504", "202506", "202607"]:
        url = (f"{API}/sources/{ind.ARCHIVE_SOURCE_ID}/country/SEN;CIV;GHA;MLI/series/SI.POV.DDAY"
               f"/version/{ver}/time/all?format=json&per_page=2000")
        json_save(url, os.path.join(RAW, "wdi_archive", f"SI.POV.DDAY_v{ver}_focus4.json"), log,
                  note=f"WDI Database Archives (source 57), version {ver}, line check")


def group_footnotes():
    """WDI footnotes name the household survey behind each poverty estimate (needed to judge trends)."""
    log = Log("wdi")
    out = {}
    for iso in ind.FOCUS:
        d = json_values("SI.POV.DDAY", ind.WDI_SOURCE_ID, [iso])
        for (_c, y) in sorted(d):
            url = f"{API}/sources/{ind.WDI_SOURCE_ID}/footnote/{iso}~SI.POV.DDAY~YR{y}/metadata?format=json"
            r = get(url).json()
            try:
                note = r["source"][0]["concept"][0]["variable"][0]["metatype"][0]["value"]
            except (KeyError, IndexError, TypeError):
                note = ""
            out[f"{iso}~SI.POV.DDAY~YR{y}"] = {"url": url, "footnote": note}
    path = os.path.join(RAW, "wdi", "footnotes_SI.POV.DDAY_focus4.json")
    content = json.dumps(out, indent=1, ensure_ascii=False).encode("utf-8")
    with open(path, "wb") as f:
        f.write(content)
    log.add(file=rel(path), url=f"{API}/sources/2/footnote/<ISO3>~SI.POV.DDAY~YR<year>/metadata?format=json",
            retrieved=TODAY, sha256=hashlib.sha256(content).hexdigest(), bytes=len(content),
            data_source="WDI footnotes (one API call per country-year, collected into one JSON file)",
            last_updated="", rows=len(out), check="")
    for k, v in out.items():
        print(k, v["footnote"])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--group", default="all",
                   choices=["all", "meta", "wdi", "wgi", "lpi", "db", "archive", "footnotes"])
    a = p.parse_args()
    g = a.group
    if g in ("all", "meta"):
        group_meta()
    if g in ("all", "wdi"):
        group_csv(ind.WDI_SERIES, ind.WDI_SOURCE_ID, "wdi")
    if g in ("all", "wgi"):
        group_csv(ind.WGI_SERIES, ind.WGI_SOURCE_ID, "wgi")
    if g in ("all", "lpi"):
        group_csv(ind.LPI_SERIES, ind.LPI_SOURCE_ID, "lpi")
    if g in ("all", "db"):
        group_db()
    if g in ("all", "archive"):
        group_archive()
    if g in ("all", "footnotes"):
        group_footnotes()


if __name__ == "__main__":
    main()
