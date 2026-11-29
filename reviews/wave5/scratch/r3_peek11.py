import zipfile, io, os
import openpyxl
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
for z, n in [("TariffProfilesSummary_E.zip", "Summ_all_EN_WTP26.xlsx"), ("TariffProfilesSummary_E.zip", "Summ_ag_EN_WTP26.xlsx"), ("TradeSummary_E.zip", "Summ_Trade_EN_WTP26.xlsx")]:
    b = zipfile.ZipFile(os.path.join(ROOT, "data/raw/wto_tariff_profiles", z)).read(n)
    wb = openpyxl.load_workbook(io.BytesIO(b), read_only=True, data_only=True)
    for ws in wb.worksheets:
        print("==", n, ws.title, ws.max_row, ws.max_column)
        for i, row in enumerate(ws.iter_rows(values_only=True)):
            if i < 7 or (row and any(str(c).startswith(("Senegal", "European Union", "Ghana")) for c in row if c)):
                print("  ", i, [str(c)[:18] if c is not None else "" for c in row][:24])
            if i > 400:
                break
