"""Search the text of saved raw files (PDF, HTML, TXT, MD) for keywords (F-20261118-4, read-only).

Usage: .venv/bin/python -I scripts/F-20261118-4/search_raw_text.py <root folder> <keyword> [<keyword> ...]
Keywords are case-insensitive regular expressions. Prints file, PDF page (1-based index) and a snippet for each hit.
Writes nothing. Run in isolated mode because the files are downloaded data.
"""
import re
import sys
from pathlib import Path

from pypdf import PdfReader

EXTS = {".pdf", ".html", ".htm", ".txt", ".md"}


def pages_of(path):
    if path.suffix.lower() == ".pdf":
        try:
            reader = PdfReader(str(path))
            for i, page in enumerate(reader.pages, 1):
                try:
                    yield i, page.extract_text() or ""
                except Exception as exc:  # a broken page should not stop the sweep
                    yield i, f"[page text error: {exc}]"
        except Exception as exc:
            yield 0, f"[file error: {exc}]"
        return
    raw = path.read_text(encoding="utf-8", errors="replace")
    raw = re.sub(r"<script.*?</script>", " ", raw, flags=re.S)
    raw = re.sub(r"<style.*?</style>", " ", raw, flags=re.S)
    yield "", re.sub(r"<[^>]+>", " ", raw)


def main(argv):
    root = Path(argv[0])
    pats = [(k, re.compile(k, re.I)) for k in argv[1:]]
    files = sorted(p for p in root.rglob("*") if p.is_file() and p.suffix.lower() in EXTS)
    print(f"{len(files)} files under {root}")
    hits = 0
    for path in files:
        for page, text in pages_of(path):
            flat = re.sub(r"\s+", " ", text)
            if flat.startswith("[file error") or flat.startswith("[page text error"):
                print(f"{path} p{page}: {flat[:120]}")
                continue
            for key, pat in pats:
                for m in pat.finditer(flat):
                    hits += 1
                    s = max(0, m.start() - 160)
                    print(f"{path} p{page} [{key}]: ...{flat[s:m.end() + 200]}...")
    print(f"total hits: {hits}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
