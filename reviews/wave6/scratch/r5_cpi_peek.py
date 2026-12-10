"""r5: peek at the TI CPI 2025 workbook structure (read-only)."""
import warnings
warnings.filterwarnings("ignore")
import zipfile, re
p = "data/raw/ti_cpi/CPI2025_Results.xlsx"
z = zipfile.ZipFile(p)
wb = z.read("xl/workbook.xml").decode("utf8")
print(re.findall(r'<sheet [^>]*name="([^"]+)"[^>]*r:id="([^"]+)"', wb))
print([n for n in z.namelist() if "sheet" in n][:20])
import openpyxl
wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
print(wb.sheetnames)
for ws in wb.worksheets:
    print("==", ws.title, ws.max_row, ws.max_column)
    for i, row in enumerate(ws.iter_rows(values_only=True)):
        print([c for c in row[:14]])
        if i > 4:
            break
