"""F-20261126-8 scratch: confirm the WTO tariff profile rows in the saved raw files.

For each profile PDF given, prints its 'Simple average', 'Trade weighted average' and 'Imports in billion' lines.
For the summary trade table zip (last argument), prints the header rows (to see what its single year column means)
and the rows of Senegal, Cote d'Ivoire, Ghana and Mali. Prints only, writes nothing.
Run (isolated, raw paths as arguments, zip last):
  .venv/bin/python -I reviews/fix/scratch/F-20261126-8/check_raw_wto.py data/raw/wto_tariff_profiles/SN_e.pdf ... data/raw/wto_tariff_profiles/TradeSummary_E.zip
"""
import io
import sys
import zipfile

import pandas as pd
import pdfplumber

pdfs, zip_path = sys.argv[1:-1], sys.argv[-1]

for pdf_path in pdfs:
    with pdfplumber.open(pdf_path) as pdf:
        text = pdf.pages[0].extract_text() or ""
    print(f"=== {pdf_path} ===")
    for ln in text.splitlines():
        if ln.startswith(("Simple average", "Trade weighted average", "Imports in billion", "Summary")):
            print("  " + repr(ln))

with zipfile.ZipFile(zip_path) as z:
    member = [n for n in z.namelist() if n.lower().endswith(".xlsx")][0]
    df = pd.read_excel(io.BytesIO(z.read(member)), sheet_name="Sheet1", header=None)
head = df[pd.to_numeric(df[0], errors="coerce").isna()].head(6)
print(f"\n=== header rows of {member} (first 10 columns) ===")
with pd.option_context("display.width", 250, "display.max_columns", 30, "display.max_colwidth", 40):
    print(head.iloc[:, :10].to_string())
rows = df[pd.to_numeric(df[0], errors="coerce").isin([686, 384, 288, 466])]
print("\n=== rows for M49 686 (SEN), 384 (CIV), 288 (GHA), 466 (MLI), first 10 columns ===")
with pd.option_context("display.width", 250, "display.max_columns", 30):
    print(rows.iloc[:, :10].to_string())
