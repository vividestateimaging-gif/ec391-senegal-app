"""T1.5: Senegal's bilateral investment treaties from the UNCTAD IIA Navigator (manual download step).

The IIA Navigator (investmentpolicy.unctad.org) sits behind a browser check that automated agents cannot pass, so this
step needs Cayden: open the page below in a normal browser and save it into data/raw/unctad_iia/ as
  senegal_iia_navigator.html   (File > Save Page As, "Webpage, HTML only")
or, if the page offers an export button, save the export there as .xlsx or .csv. Then run this script.

Page: https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal

Output: data/clean/policy_bits.csv
  short_title, partner, agreement_type, status, date_signed, date_in_force, date_terminated, source, source_url, retrieved
Without an input file the script writes the header only and says so. The column matching is by keyword, written
without sight of the live page, so check the printed column mapping when it first runs.
Usage: python3 -I scripts/t15_policy/clean_unctad_iia.py <repo_root> [retrieved YYYY-MM-DD]
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
RETRIEVED = sys.argv[2] if len(sys.argv) > 2 else ""
RAW = ROOT / "data/raw/unctad_iia"
OUT = ROOT / "data/clean/policy_bits.csv"
URL = "https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal"
COLS = ["short_title", "partner", "agreement_type", "status", "date_signed", "date_in_force", "date_terminated",
        "source", "source_url", "retrieved"]
KEYS = {"short_title": ["short title", "title"], "agreement_type": ["type"], "status": ["status"],
        "partner": ["parties", "partner"], "date_signed": ["signature", "signed"],
        "date_in_force": ["entry into force", "in force"], "date_terminated": ["termination"]}


def load():
    files = sorted(list(RAW.glob("*.html")) + list(RAW.glob("*.htm")) + list(RAW.glob("*.xlsx")) + list(RAW.glob("*.csv")))
    for f in files:
        if f.suffix in (".html", ".htm"):
            tabs = pd.read_html(f)
        elif f.suffix == ".xlsx":
            tabs = list(pd.read_excel(f, sheet_name=None).values())
        else:
            tabs = [pd.read_csv(f)]
        for t in tabs:
            cols = [str(c).lower() for c in t.columns]
            if any("signature" in c for c in cols) and any("status" in c for c in cols):
                return f, t
    return None, None


def main():
    f, t = load()
    if t is None:
        pd.DataFrame(columns=COLS).to_csv(OUT, index=False)
        print(f"No IIA Navigator file in {RAW}. Wrote header-only {OUT}. Manual step: save {URL}")
        return
    mapping = {}
    for out_col, keys in KEYS.items():
        for c in t.columns:
            if any(k in str(c).lower() for k in keys) and c not in mapping.values():
                mapping[out_col] = c
                break
    print("column mapping:", mapping)
    df = pd.DataFrame({k: t[v] for k, v in mapping.items()})
    if "partner" in df:
        df["partner"] = df["partner"].astype(str).str.replace("Senegal", "", regex=False).str.strip(" ,;")
    df["source"] = f"UNCTAD Investment Policy Hub, IIA Navigator, Senegal page (saved by hand: {f.name})"
    df["source_url"] = URL
    df["retrieved"] = RETRIEVED
    for c in COLS:
        if c not in df:
            df[c] = ""
    df[COLS].to_csv(OUT, index=False)
    bits = df[df["agreement_type"].astype(str).str.contains("BIT|Bilateral", case=False, na=False)]
    print(f"{len(df)} IIAs, {len(bits)} BITs;", bits["status"].value_counts().to_dict())


if __name__ == "__main__":
    main()
