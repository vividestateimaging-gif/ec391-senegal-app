"""Extract the text of Ramondo's guidelines PDF (read-only) to reviews/wave6/scratch/r5_guidelines.txt."""
import sys

SRC = ("/Users/caydenkhullar/Library/Mobile Documents/com~apple~CloudDocs/"
       "School (Jun sem 1) working icloud/EC391 - International Trade/materials/"
       "Guidelines Country Team App (UPDATED)/GUIDELINES_country_app_F26_v2.pdf")
OUT = "/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave6/scratch/r5_guidelines.txt"

text = None
errors = []
try:
    import pypdf  # type: ignore
    reader = pypdf.PdfReader(SRC)
    text = "\n\n".join(f"--- page {i+1} ---\n" + (p.extract_text() or "") for i, p in enumerate(reader.pages))
except Exception as e:  # noqa: BLE001
    errors.append(f"pypdf: {e!r}")
if text is None:
    try:
        import PyPDF2  # type: ignore
        reader = PyPDF2.PdfReader(SRC)
        text = "\n\n".join(f"--- page {i+1} ---\n" + (p.extract_text() or "") for i, p in enumerate(reader.pages))
    except Exception as e:  # noqa: BLE001
        errors.append(f"PyPDF2: {e!r}")
if text is None:
    try:
        from pdfminer.high_level import extract_text  # type: ignore
        text = extract_text(SRC)
    except Exception as e:  # noqa: BLE001
        errors.append(f"pdfminer: {e!r}")
if text is None:
    try:
        import fitz  # type: ignore
        doc = fitz.open(SRC)
        text = "\n\n".join(f"--- page {i+1} ---\n" + page.get_text() for i, page in enumerate(doc))
    except Exception as e:  # noqa: BLE001
        errors.append(f"fitz: {e!r}")

if text is None:
    print("No PDF library available:\n" + "\n".join(errors))
    sys.exit(1)

with open(OUT, "w", encoding="utf-8") as f:
    f.write(text)
print(f"wrote {len(text)} chars to {OUT}")
