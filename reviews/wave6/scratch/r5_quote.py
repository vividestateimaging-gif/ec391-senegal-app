"""r5_quote: find text in saved raw source files (pdf, html, doc, txt, json) and print context.
Usage: .venv/bin/python -I reviews/wave6/scratch/r5_quote.py <raw file> <regex> [<regex> ...] [--width N] [--max N]
Extracted text is cached in reviews/wave6/scratch/r5_txt_cache/. Read-only on data/."""
import hashlib
import os
import re
import sys

SCR = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(SCR, "r5_txt_cache")
os.makedirs(CACHE, exist_ok=True)


def text_of(path):
    h = hashlib.sha1((os.path.abspath(path) + str(os.path.getmtime(path))).encode()).hexdigest()[:16]
    cp = os.path.join(CACHE, h + ".txt")
    if os.path.exists(cp):
        return open(cp, encoding="utf-8").read()
    low = path.lower()
    if low.endswith(".pdf"):
        try:
            import pypdf
            r = pypdf.PdfReader(path)
            t = "\n".join(f"[[page {i + 1}]] " + (p.extract_text() or "") for i, p in enumerate(r.pages))
        except Exception as e:  # noqa: BLE001
            from pdfminer.high_level import extract_text
            t = extract_text(path) + f"\n[pypdf failed: {e!r}]"
    elif low.endswith((".html", ".htm", ".xml", ".aspx")):
        from bs4 import BeautifulSoup
        raw = open(path, "rb").read()
        soup = BeautifulSoup(raw, "lxml")
        for s in soup(["script", "style"]):
            s.decompose()
        t = soup.get_text(" ")
    elif low.endswith(".doc"):
        raw = open(path, "rb").read()
        a = raw.decode("latin-1", errors="ignore")
        b = raw.decode("utf-16le", errors="ignore")
        t = a + "\n[[utf16]]\n" + b
    else:
        t = open(path, "rb").read().decode("utf-8", errors="ignore")
    t = re.sub(r"[ \t\r\f\v ]+", " ", t)
    open(cp, "w", encoding="utf-8").write(t)
    return t


def main():
    args = sys.argv[1:]
    width, mx = 220, 6
    if "--width" in args:
        i = args.index("--width"); width = int(args[i + 1]); del args[i:i + 2]
    if "--max" in args:
        i = args.index("--max"); mx = int(args[i + 1]); del args[i:i + 2]
    path, pats = args[0], args[1:]
    t = text_of(path)
    print(f"== {path} ({len(t)} chars)")
    for p in pats:
        ms = list(re.finditer(p, t, flags=re.I))
        print(f"-- /{p}/: {len(ms)} hits")
        for m in ms[:mx]:
            a, b = max(0, m.start() - width), min(len(t), m.end() + width)
            pg = re.findall(r"\[\[page (\d+)\]\]", t[:m.start()])
            print(f"   [p.{pg[-1] if pg else '?'}] ...{t[a:b].replace(chr(10), ' ')}...")


if __name__ == "__main__":
    main()
