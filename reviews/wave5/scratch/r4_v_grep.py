"""T5.1 r4 verifier: grep raw documents (pdf/html/txt) for a regex, with a text cache under reviews/.
usage: r4_v_grep.py <regex> <file-or-glob> [<file-or-glob> ...] [--ctx N]"""
import sys, os, re, glob, hashlib, html
args = sys.argv[1:]
ctx = 160
if "--ctx" in args:
    i = args.index("--ctx"); ctx = int(args[i + 1]); del args[i:i + 2]
pat = re.compile(args[0], re.I | re.S)
CACHE = "reviews/wave5/scratch/r4_v_text"
os.makedirs(CACHE, exist_ok=True)

def text_of(p):
    key = hashlib.md5((p + str(os.path.getmtime(p))).encode()).hexdigest()
    cp = os.path.join(CACHE, key + ".txt")
    if os.path.exists(cp):
        return open(cp, encoding="utf-8").read()
    t = ""
    if p.lower().endswith(".pdf"):
        try:
            from pypdf import PdfReader
            r = PdfReader(p)
            t = "\n".join(f"[[page {i+1}]]\n" + (pg.extract_text() or "") for i, pg in enumerate(r.pages))
        except Exception as e:
            t = f"[pdf error {e}]"
    else:
        raw = open(p, "rb").read().decode("utf-8", "replace")
        if p.lower().endswith((".html", ".htm")):
            raw = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S | re.I)
            raw = html.unescape(re.sub(r"<[^>]+>", " ", raw))
        t = raw
    open(cp, "w", encoding="utf-8").write(t)
    return t

files = []
for a in args[1:]:
    files += sorted(glob.glob(a)) if any(ch in a for ch in "*?[") else [a]
for p in files:
    t = text_of(p)
    ms = list(pat.finditer(t))
    if not ms:
        continue
    print(f"### {p}: {len(ms)} hit(s)")
    for m in ms[:6]:
        a, b = max(0, m.start() - ctx), min(len(t), m.end() + ctx)
        pg = t.rfind("[[page ", 0, m.start())
        page = t[pg:pg + 14].strip() if pg >= 0 else ""
        print(f"  {page} ...{' '.join(t[a:b].split())}...")
