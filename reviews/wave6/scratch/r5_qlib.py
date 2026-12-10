"""r5_qlib: shared helpers to find cited text (page or paragraph) in saved raw files. Read-only on data/."""
import os
import re

from r5_quote import text_of

_cache = {}


def doc(path):
    if path not in _cache:
        t = text_of(path).replace(" ", " ").replace(" ", " ")
        parts = re.split(r"\[\[page (\d+)\]\]", t)
        if len(parts) > 1:
            pages = {int(parts[i]): re.sub(r"\s+", " ", parts[i + 1]) for i in range(1, len(parts) - 1, 2)}
        else:
            pages = {0: re.sub(r"\s+", " ", t)}
        full, offs = "", []
        for p in sorted(pages):
            offs.append((len(full), p))
            full += pages[p] + " "
        _cache[path] = (pages, full, offs)
    return _cache[path]


def para_at(full, pos):
    ms = list(re.finditer(r"(?<![\d.,])(\d{1,2}\.\d{1,3})\.\s{1,3}(?=[A-Z(\"'])", full[:pos]))
    return ms[-1].group(1) if ms else None


def page_at(offs, pos):
    p = None
    for o, pg in offs:
        if o <= pos:
            p = pg
    return p


def check(L, where, path, pat, want=None, kind="page", note=""):
    pages, full, offs = doc(path)
    hits = list(re.finditer(pat, full, flags=re.I))
    locs = sorted({(para_at(full, m.start()) if kind == "para" else page_at(offs, m.start())) for m in hits}, key=lambda x: str(x))
    ok = bool(hits) and (want is None or any(str(w) in [str(x) for x in locs] for w in (want if isinstance(want, (list, tuple)) else [want])))
    ctx = ""
    if hits:
        m = hits[0]
        ctx = full[max(0, m.start() - 90): m.end() + 90]
    L.add(where, f"{kind} {want}" if want is not None else "stated", f"{len(hits)} hits at {kind}s {locs[:8]}: ...{ctx}...", os.path.relpath(path, os.getcwd()), ok, note)
    return ok
