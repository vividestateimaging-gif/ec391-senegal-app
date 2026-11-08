"""T1.3: World Bank GVC trade indicators (WITS, WDR 2020 method) aggregated to exporter level.

Run from the repo root (takes a few minutes, streams a 6.9 GB CSV out of the zip):
    python3 scripts/t13_gvc/wits_gvc_trade_aggregate.py

Input:  data/raw/wits_gvc/gvc_trade.zip  (git-ignored, URL and checksum in data/manifest/T1.3.csv)
        data/raw/wits_gvc/gvc-countries.csv, gvc-sectors.csv
Output: data/clean/gvc_wb_country_year.csv   every exporter and the world, summed over importers and sectors
        data/clean/gvc_wb_sector.csv         Sub-Saharan African exporters, by exporting sector

The source file is bilateral: exporter x importer x sector x year x source input-output table.
All values are USD million. Measures follow Borin and Mancini (2019) and Borin, Mancini and
Taglioni (2025), as described in data/raw/wits_gvc/gvc-data-usage-guide.pdf:
  gvc        GVC-related trade: exports that cross more than one border
  gvcbp      pure backward GVC-related trade
  gvcfp      pure forward GVC-related trade
  gvcmix     two-sided GVC-related trade
  traditional_trade = gross trade - GVC-related trade (crosses one border only)
"""
from io import StringIO
from pathlib import Path
import sys
import time
import zipfile
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "wits_gvc"
CLEAN = ROOT / "data" / "clean"
VALS = ["gtrade", "gtrade_fin", "gtrade_int", "traditional_trade", "gvc", "gvcbp", "gvcfp", "gvcmix"]
SRC_LABEL = {
    "eora": "Eora26 (1990-2015)", "tiva": "OECD ICIO / TiVA 2025 tables (1995-2022)",
    "adb": "ADB MRIO 2025 (2000, 2007-2024)", "wiodo": "WIOD 2013 release (1995-2011)",
    "wiodn": "WIOD 2016 release (2000-2014)", "wiodlr": "WIOD Long Run (1965-2000)",
}


def countries():
    raw = (RAW / "gvc-countries.csv").read_bytes().decode("utf-8-sig")
    lines = [l for l in raw.replace("\r\n", "\n").replace("\r", "\n").split("\n") if l.strip()]
    df = pd.read_csv(StringIO("\n".join(lines)))
    return df.loc[:, ~df.columns.str.startswith("Unnamed")]


# Countries the UNCTAD-Eora page says to exclude for data quality (WITS codes). The World Bank still
# publishes Eora-based values for them, so they are flagged here (not blanked) when the table is eora.
EORA_EXCLUDED = {"BLR", "BEN", "BFA", "COG", "ERI", "ETH", "GIN", "GUY", "LBY", "MDA", "SRB", "SUD", "YEM", "ZWE", "USR"}
EORA_FLAG = "on UNCTAD-Eora exclusion list for data quality (same Eora tables): do not use without a caveat"


def flag(df):
    df["quality_flag"] = ""
    df.loc[(df["wb_source_table"] == "eora") & df["iso3"].isin(EORA_EXCLUDED), "quality_flag"] = EORA_FLAG
    return df


def add_shares(df):
    gx = df["gtrade"].where(df["gtrade"] > 0)
    df["gvc_share"] = df["gvc"] / gx * 100
    df["pure_backward_share"] = df["gvcbp"] / gx * 100
    df["pure_forward_share"] = df["gvcfp"] / gx * 100
    df["two_sided_share"] = df["gvcmix"] / gx * 100
    df["traditional_share"] = df["traditional_trade"] / gx * 100
    g = df["gvc"].where(df["gvc"] > 0)
    df["forwardness"] = (df["gvcfp"] - df["gvcbp"]) / g
    return df


def main(chunksize=3_000_000, max_chunks=0):
    """max_chunks > 0 is a quick test: reads only that many chunks and writes to /tmp-free scratch names."""
    global CLEAN
    if max_chunks:
        CLEAN = Path.home() / "scratch" / "T1.3" / "test_out"
        CLEAN.mkdir(parents=True, exist_ok=True)
    ctry = countries()
    region = dict(zip(ctry["country_code"], ctry["Region"]))
    name = dict(zip(ctry["country_code"], ctry["country_name"]))
    ssa = set(ctry.loc[ctry["Region"] == "Sub-Saharan Africa", "country_code"])

    z = zipfile.ZipFile(RAW / "gvc_trade.zip")
    t0 = time.time()
    tot_parts, sec_parts = [], []
    n_rows, n_diag_nonzero = 0, 0
    dtypes = {"exp": "category", "imp": "category", "sect": "int16", "t": "int16", "source": "category"}
    dtypes.update({v: "float64" for v in VALS})
    with z.open("gvc_trade.csv") as f:
        reader = pd.read_csv(f, usecols=["exp", "imp", "sect", "t", "source"] + VALS, dtype=dtypes,
                             chunksize=chunksize)
        for i, ch in enumerate(reader):
            n_rows += len(ch)
            diag = ch["exp"].astype(str) == ch["imp"].astype(str)
            n_diag_nonzero += int((ch.loc[diag, "gtrade"].abs() > 0).sum())
            ch = ch[~diag]
            ch["exp"] = ch["exp"].astype(str)
            ch["source"] = ch["source"].astype(str)
            tot_parts.append(ch.groupby(["exp", "t", "source"], observed=True)[VALS].sum())
            s = ch[ch["exp"].isin(ssa)]
            if len(s):
                sec_parts.append(s.groupby(["exp", "sect", "t", "source"], observed=True)[VALS].sum())
            print(f"chunk {i}: {n_rows:,} rows read, {time.time() - t0:.0f}s", flush=True)
            if max_chunks and i + 1 >= max_chunks:
                break
    print(f"done reading: {n_rows:,} rows, exporter=importer rows with nonzero trade: {n_diag_nonzero}", flush=True)

    tot = pd.concat(tot_parts).groupby(level=[0, 1, 2]).sum().reset_index()
    sec = pd.concat(sec_parts).groupby(level=[0, 1, 2, 3]).sum().reset_index()

    # world rows from the separate WORLD file (exp = imp = WLD), summed over sectors
    with z.open("gvc_trade_WORLD.csv") as f:
        w = pd.read_csv(f)
    w = w.groupby(["exp", "t", "source"])[VALS].sum().reset_index()
    tot = pd.concat([tot, w], ignore_index=True)

    tot = add_shares(tot)
    tot = tot.rename(columns={"exp": "iso3", "t": "year", "source": "wb_source_table", "gtrade": "gross_exports"})
    tot.insert(1, "country", tot["iso3"].map(name))
    tot.insert(2, "wb_region", tot["iso3"].map(region))
    tot["wb_source_table_label"] = tot["wb_source_table"].map(SRC_LABEL)
    tot["source"] = "World Bank GVC (WITS)"
    # Values USD million. Shares percent of gross exports. forwardness index from -1 to 1.
    # iso3 keeps WITS codes (SUD = Sudan, SDS = South Sudan, ROW = rest of world, WLD = world).
    tot = flag(tot).sort_values(["wb_source_table", "iso3", "year"])
    tot.to_csv(CLEAN / "gvc_wb_country_year.csv", index=False, float_format="%.4f")
    print(f"wrote gvc_wb_country_year.csv: {len(tot)} rows", flush=True)

    secs = pd.read_csv(RAW / "gvc-sectors.csv", encoding="utf-8-sig")
    sec = sec.merge(secs.rename(columns={"sect": "sect", "source": "source"}), on=["sect", "source"], how="left")
    sec = add_shares(sec)
    sec["sector_share_of_exports"] = sec["gtrade"] / sec.groupby(["exp", "t", "source"])["gtrade"].transform("sum") * 100
    sec = sec.rename(columns={"exp": "iso3", "t": "year", "source": "wb_source_table", "gtrade": "gross_exports",
                              "sect": "sector_num"})
    sec.insert(1, "country", sec["iso3"].map(name))
    sec["source"] = "World Bank GVC (WITS)"
    # GVC-related trade is traced in the exporting sector of this country. Sector lists differ by
    # wb_source_table (eora = 26 sectors, tiva = 50). Values USD million, shares percent.
    sec = flag(sec).sort_values(["wb_source_table", "iso3", "year", "sector_num"])
    sec.to_csv(CLEAN / "gvc_wb_sector.csv", index=False, float_format="%.4f")
    print(f"wrote gvc_wb_sector.csv: {len(sec)} rows. Total time {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main(*(int(a) for a in sys.argv[1:]))
