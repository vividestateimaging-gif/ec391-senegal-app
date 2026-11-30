"""Extract the text of Ramondo's guidelines PDF (read-only) to a scratch file."""
import sys
from pathlib import Path

SRC = Path.home() / "Library/Mobile Documents/com~apple~CloudDocs/School (Jun sem 1) working icloud/EC391 - International Trade/materials/Guidelines Country Team App (UPDATED)/GUIDELINES_country_app_F26_v2.pdf"
OUT = Path("reviews/wave5/scratch/r4_guidelines.txt")

text = None
errors = []
for mod in ("pypdf", "PyPDF2"):
    try:
        lib = __import__(mod)
        reader = lib.PdfReader(str(SRC))
        text = "\n\n=== PAGE BREAK ===\n\n".join((p.extract_text() or "") for p in reader.pages)
        print(f"used {mod}, {len(reader.pages)} pages")
        break
    except Exception as e:  # noqa: BLE001
        errors.append(f"{mod}: {e!r}")
if text is None:
    try:
        from pdfminer.high_level import extract_text
        text = extract_text(str(SRC))
        print("used pdfminer")
    except Exception as e:  # noqa: BLE001
        errors.append(f"pdfminer: {e!r}")
if text is None:
    print("no PDF library available:\n" + "\n".join(errors))
    sys.exit(1)
OUT.write_text(text)
print(f"wrote {OUT} ({len(text)} chars)")
