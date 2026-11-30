"""T5.2-r4: which text-extraction libraries the venv has."""
import importlib.util

for m in ("pypdf", "PyPDF2", "pdfplumber", "fitz", "pdfminer", "openpyxl", "pandas", "bs4", "docx"):
    print(m, bool(importlib.util.find_spec(m)))
