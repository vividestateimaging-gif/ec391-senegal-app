import zipfile, io, os
import pandas as pd
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
for z in ["TariffProfilesSummary_E.zip", "TradeSummary_E.zip"]:
    Z = zipfile.ZipFile(os.path.join(ROOT, "data/raw/wto_tariff_profiles", z))
    for n in Z.namelist():
        print("==", z, n, Z.getinfo(n).file_size)
        raw = Z.read(n)
        for enc in ("utf-8", "utf-16", "latin-1"):
            try:
                t = raw.decode(enc); break
            except Exception:
                continue
        lines = t.splitlines()
        for l in lines[:4]:
            print("   ", l[:400])
        sen = [l for l in lines if "Senegal" in l]
        for l in sen[:6]:
            print("  SEN:", l[:500])
d = pd.read_csv(os.path.join(ROOT, "data/raw/unctad_iia/senegal_iia_navigator_bits.csv"))
print(d.shape, d.columns.tolist()); print(d.head(5).to_string())
print(open(os.path.join(ROOT, "data/raw/unctad_iia/README.md")).read()[:1500])
print(os.listdir(os.path.join(ROOT, "data/raw/unctad_iia/tips")))
