#!/usr/bin/env python3
"""T1.2 step 1: stream CEPII BACI HS02 V202601 one year at a time and write small per-year aggregates.

Never loads more than one CSV block (about 32 MB of text) into memory at once.
BACI columns: t year, i exporter, j importer, k HS6 product (HS 2002), v value in thousand USD, q quantity in tonnes.

Usage:
  python3 -I baci_extract_years.py ZIP OUTDIR [YEAR | YEAR-YEAR ...]

Per year it writes into OUTDIR (a year is skipped if its stats file already exists, so the job can resume):
  exp_hs4_<y>.parquet  exporter i x HS4 -> v_kusd (sum of v), n_lines (HS6 x partner lines)
  bilat_<y>.parquet    exporter i x importer j -> v_kusd, n_lines
  sen_<y>.parquet      every raw BACI row where Senegal is exporter or importer (t,i,j,k,v,q)
  stats_<y>.json       row count, totals and checks, written last as the done marker
"""
import json
import os
import sys
import time
import zipfile

import pandas as pd
import pyarrow as pa
import pyarrow.csv as pacsv
import pyarrow.parquet as pq

VERSION = "V202601"
REVISION = "HS02"


def parse_years(tokens):
    years = []
    for tok in tokens:
        if "-" in tok:
            a, b = tok.split("-")
            years.extend(range(int(a), int(b) + 1))
        else:
            years.append(int(tok))
    return sorted(set(years))


def senegal_code(zf):
    name = f"country_codes_{VERSION}.csv"
    with zf.open(name) as fh:
        cc = pd.read_csv(fh, dtype=str, keep_default_na=False)
    hit = cc[cc["country_iso3"] == "SEN"]
    if len(hit) != 1:
        raise SystemExit(f"Could not find a unique SEN row in {name}: {hit}")
    return int(hit["country_code"].iloc[0])


def write_parquet(df, path):
    tmp = path + ".tmp"
    pq.write_table(pa.Table.from_pandas(df, preserve_index=False), tmp, compression="zstd")
    os.replace(tmp, path)


def process_year(zf, year, outdir, sen):
    name = f"BACI_{REVISION}_Y{year}_{VERSION}.csv"
    info = zf.getinfo(name)
    t0 = time.time()
    ro = pacsv.ReadOptions(block_size=32 << 20, use_threads=True)
    co = pacsv.ConvertOptions(
        column_types={"t": pa.int16(), "i": pa.int32(), "j": pa.int32(),
                      "k": pa.int32(), "v": pa.float64(), "q": pa.float64()},
        null_values=[""], strings_can_be_null=False, include_columns=["t", "i", "j", "k", "v", "q"])
    hs4_parts, bil_parts, sen_parts = [], [], []
    st = dict(year=year, member=name, member_crc=f"{info.CRC:08x}", member_bytes_uncompressed=info.file_size,
              member_bytes_compressed=info.compress_size, rows=0, v_total_kusd=0.0, v_missing=0,
              v_nonpositive=0, q_missing=0, t_values=set(), k_min=None, k_max=None)
    with zf.open(name) as fh:  # zipfile checks the CRC when the member has been read to the end
        reader = pacsv.open_csv(fh, read_options=ro, convert_options=co)
        for batch in reader:
            df = batch.to_pandas()
            st["rows"] += len(df)
            st["v_missing"] += int(df["v"].isna().sum())
            st["v_nonpositive"] += int((df["v"] <= 0).sum())
            st["v_total_kusd"] += float(df["v"].sum())
            st["q_missing"] += int(df["q"].isna().sum())
            st["t_values"].update(int(x) for x in df["t"].unique())
            kmin, kmax = int(df["k"].min()), int(df["k"].max())
            st["k_min"] = kmin if st["k_min"] is None else min(st["k_min"], kmin)
            st["k_max"] = kmax if st["k_max"] is None else max(st["k_max"], kmax)
            df["hs4"] = (df["k"] // 100).astype("int32")
            hs4_parts.append(df.groupby(["i", "hs4"], sort=False)["v"].agg(v_kusd="sum", n_lines="size").reset_index())
            bil_parts.append(df.groupby(["i", "j"], sort=False)["v"].agg(v_kusd="sum", n_lines="size").reset_index())
            sen_parts.append(df.loc[(df["i"] == sen) | (df["j"] == sen), ["t", "i", "j", "k", "v", "q"]].copy())
            del df
    hs4 = pd.concat(hs4_parts).groupby(["i", "hs4"], as_index=False)[["v_kusd", "n_lines"]].sum()
    bil = pd.concat(bil_parts).groupby(["i", "j"], as_index=False)[["v_kusd", "n_lines"]].sum()
    senr = pd.concat(sen_parts, ignore_index=True)
    # Internal consistency: every aggregate must add back to the raw total.
    for label, frame in (("exp_hs4", hs4), ("bilat", bil)):
        tot = float(frame["v_kusd"].sum())
        if abs(tot - st["v_total_kusd"]) > 1e-6 * max(1.0, st["v_total_kusd"]):
            raise SystemExit(f"{year}: {label} total {tot} != raw total {st['v_total_kusd']}")
        if int(frame["n_lines"].sum()) != st["rows"]:
            raise SystemExit(f"{year}: {label} line count mismatch")
    if st["t_values"] != {year}:
        raise SystemExit(f"{year}: unexpected t values {st['t_values']}")
    write_parquet(hs4, os.path.join(outdir, f"exp_hs4_{year}.parquet"))
    write_parquet(bil, os.path.join(outdir, f"bilat_{year}.parquet"))
    write_parquet(senr, os.path.join(outdir, f"sen_{year}.parquet"))
    st["t_values"] = sorted(st["t_values"])
    st.update(sen_code=sen, n_exporters=int(bil["i"].nunique()), n_importers=int(bil["j"].nunique()),
              sen_rows=int(len(senr)),
              sen_export_kusd=float(senr.loc[senr["i"] == sen, "v"].sum()),
              sen_import_kusd=float(senr.loc[senr["j"] == sen, "v"].sum()),
              seconds=round(time.time() - t0, 1))
    tmp = os.path.join(outdir, f"stats_{year}.json.tmp")
    with open(tmp, "w") as f:
        json.dump(st, f, indent=1)
    os.replace(tmp, os.path.join(outdir, f"stats_{year}.json"))
    return st


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    zpath, outdir = sys.argv[1], sys.argv[2]
    years = parse_years(sys.argv[3:]) if len(sys.argv) > 3 else list(range(2002, 2025))
    os.makedirs(outdir, exist_ok=True)
    with zipfile.ZipFile(zpath) as zf:
        sen = senegal_code(zf)
        for y in years:
            if os.path.exists(os.path.join(outdir, f"stats_{y}.json")):
                print(f"{y}: already done, skipping", flush=True)
                continue
            st = process_year(zf, y, outdir, sen)
            print(f"{y}: rows={st['rows']:,} total={st['v_total_kusd']/1e6:,.1f} bn USD "
                  f"SEN X={st['sen_export_kusd']/1e3:,.1f} M USD M={st['sen_import_kusd']/1e3:,.1f} M USD "
                  f"q_missing={st['q_missing']:,} secs={st['seconds']}", flush=True)


if __name__ == "__main__":
    main()
