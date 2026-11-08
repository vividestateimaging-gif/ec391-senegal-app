"""Extract the main article text (and any linked PDF documents) from saved web pages. Usage: python3 -I html_to_text.py <file.html> [...]"""
import sys
from bs4 import BeautifulSoup
for path in sys.argv[1:]:
    s = BeautifulSoup(open(path, encoding="utf-8", errors="ignore").read(), "lxml")
    for t in s(["script", "style", "nav", "header", "footer", "noscript"]):
        t.decompose()
    main = s.find("article") or s.find("main") or s.find("div", class_=lambda c: c and "content" in c) or s.body
    text = "\n".join(l.strip() for l in main.get_text("\n").splitlines() if l.strip())
    pdfs = sorted({a["href"] for a in s.find_all("a", href=True) if a["href"].lower().endswith(".pdf")})
    out = path.rsplit(".", 1)[0] + ".txt"
    open(out, "w", encoding="utf-8").write(text + ("\n\nLINKED PDFS:\n" + "\n".join(pdfs) if pdfs else ""))
    print(out, len(text), "chars,", len(pdfs), "pdf links")
