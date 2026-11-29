"""Text extraction + phrase search in saved raw documents (PDF, HTML, DOC, TXT, XLSX, JSON) for document facts.
Cache goes to reviews/wave5/scratch/r3_out/textcache/."""
import os, re, sys, hashlib, html, json
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import ROOT, OUT

CACHE = os.path.join(OUT, "textcache")
os.makedirs(CACHE, exist_ok=True)


def _norm(t):
    t = t.replace(" ", " ").replace(" ", " ").replace(" ", " ")
    t = t.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    t = t.replace("–", "-").replace("—", "-").replace("ﬁ", "fi").replace("ﬂ", "fl")
    t = re.sub(r"-\s*\n\s*", "-", t)
    t = re.sub(r"\s+", " ", t)
    return t


def text_of(rel):
    p = os.path.join(ROOT, rel)
    key = hashlib.md5(rel.encode()).hexdigest() + ".txt"
    cp = os.path.join(CACHE, key)
    if os.path.exists(cp):
        return open(cp, encoding="utf-8").read()
    ext = os.path.splitext(p)[1].lower()
    t = ""
    if ext == ".pdf":
        try:
            import pdfplumber
            with pdfplumber.open(p) as pdf:
                parts = []
                for pg in pdf.pages:
                    try:
                        parts.append(pg.extract_text() or "")
                    except Exception:
                        parts.append("")
                t = "\n".join(parts)
        except Exception:
            from pypdf import PdfReader
            r = PdfReader(p)
            t = "\n".join((pg.extract_text() or "") for pg in r.pages)
    elif ext in (".html", ".htm"):
        raw = open(p, "rb").read().decode("utf-8", errors="replace")
        raw = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw)
        t = html.unescape(re.sub(r"(?s)<[^>]+>", " ", raw))
    elif ext == ".doc":
        b = open(p, "rb").read()
        t = b.decode("latin-1", errors="replace") + "\n" + b.decode("utf-16le", errors="replace")
        t = re.sub(r"[^\x20-\x7eÀ-ſ\n]", " ", t)
    elif ext == ".xlsx":
        import openpyxl
        wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
        parts = []
        for ws in wb.worksheets:
            for row in ws.iter_rows(values_only=True):
                parts.append(" | ".join("" if v is None else str(v) for v in row))
        t = "\n".join(parts)
    else:
        t = open(p, "rb").read().decode("utf-8", errors="replace")
    t = _norm(t)
    open(cp, "w", encoding="utf-8").write(t)
    return t


def find(rel, pattern, flags=re.I, width=160):
    t = text_of(rel)
    m = re.search(pattern, t, flags)
    if not m:
        return None
    a = max(0, m.start() - width)
    return t[a:m.end() + width]


if __name__ == "__main__":
    rel, pat = sys.argv[1], sys.argv[2]
    w = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    t = text_of(rel)
    n = 0
    for m in re.finditer(pat, t, re.I):
        a = max(0, m.start() - w)
        print("...", t[a:m.end() + w], "...\n")
        n += 1
        if n >= 8:
            break
    print("matches:", n, "| text length:", len(t))
