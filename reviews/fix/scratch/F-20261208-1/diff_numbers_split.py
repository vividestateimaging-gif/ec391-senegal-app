"""Which number tokens did this task add, and where from? Compares files with their git HEAD version.

Usage: .venv/bin/python reviews/fix/scratch/F-20261208-1/diff_numbers_split.py
Files: the s7 charts, content/s7.md and analysis/s7/takeaways.md that git reports as modified.
Charts: strings are split into reader text (everything but "sources") and source entries (names, URLs, dates). For
each part it lists the strings added (multiset difference against HEAD) with the number tokens they carry, then the
tokens added overall (counter difference). Data series must be identical. Markdown: lines added and removed (difflib),
prose with URLs and link targets removed, and link targets on their own.
Then every token added to reader text must be one of ALLOWED (the restored facts' dates, the law number, the tax rate
and the law's own number), or a REPEAT explained below. Anything else is reported as UNEXPECTED (exit code 1).
Same token pattern as reviews/fix/scratch/F-20261129-12/diff_numbers.py.
"""
import collections
import difflib
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
NUM = re.compile(r"(?<![\w.])-?\d[\d,]*(?:\.\d+)?")
URL = re.compile(r"https?://\S+")
LINK_TARGET = re.compile(r"\]\(([^)]*)\)")
# Tokens of the restored facts: 12 March 2019 (ratification), 2 September 2026 (law signed), 31 December 2028 (AGOA
# end), Public Law 119-103, the 3% tax, Law 2017-07 (and its month, January 2017, the When cell of the zone row).
ALLOWED = {"12": "12 March 2019, ratification (African Union list)", "2019": "12 March 2019, ratification",
           "2": "2 September 2026, law signed (Public Law 119-103)", "2026": "2 September 2026, law signed, or "
           "September 2026, the date of the AfCFTA Secretariat tracker the AfCFTA facts come from",
           "31": "31 December 2028, AGOA's end (Public Law 119-103)", "2028": "31 December 2028, AGOA's end",
           "119": "Public Law 119-103", "103": "Public Law 119-103", "3": "the 3% zone tax (Law 2017-07)",
           "2017": "Law 2017-07's number, or January 2017, its date, already the date of the zone law rows, or (once, "
                   "in the page footnote) the year of the WTO's 2017 review, an approved source",
           "07": "Law 2017-07's number"}
# Repeats of numbers the page already had, from approved sources or computed, not from an official text.
REPEAT = {"15": "15 West African countries in the bloc table (row count of config/peers.json's countries, the "
                "scope Gate 2 set for the Ghana and Nigeria sentence), or para 15 of the IMF paper (approved)",
          "2025": "June 2025, the date of the IMF paper (approved source, cited by link)"}


def git_head(path):
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"HEAD:{path}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def modified():
    r = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "--", "charts", "content", "analysis"],
                       capture_output=True, text=True, check=True)
    keep = []
    for ln in r.stdout.splitlines():
        p = ln[3:]
        if p.startswith("charts/s7-") or p == "content/s7.md" or p == "analysis/s7/takeaways.md":
            keep.append(p)
    return sorted(keep)


def strings(o):
    if isinstance(o, dict):
        for v in o.values():
            yield from strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from strings(v)
    elif isinstance(o, str):
        yield o
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        yield repr(o)


def tokens(texts):
    c = collections.Counter()
    for t in texts:
        for m in NUM.findall(t):
            c[m.replace(",", "")] += 1
    return c


def show(label, old_strs, new_strs):
    """Strings added in one part, with their tokens, and the token counter difference. Returns tokens added."""
    added = collections.Counter(new_strs) - collections.Counter(old_strs)
    removed = collections.Counter(old_strs) - collections.Counter(new_strs)
    for s in sorted(added.elements()):
        print(f"   + {label}: {s[:230]}" + (" ..." if len(s) > 230 else "") + f"   tokens {sorted(tokens([s]).elements())}")
    for s in sorted(removed.elements()):
        print(f"   - {label}: {s[:230]}" + (" ..." if len(s) > 230 else ""))
    plus = tokens(new_strs) - tokens(old_strs)
    minus = tokens(old_strs) - tokens(new_strs)
    print(f"   {label} tokens added: {sorted(plus.elements()) or 'none'}, removed: {sorted(minus.elements()) or 'none'}")
    return plus


def md_parts(text):
    lines = text.splitlines()
    prose = [URL.sub("", LINK_TARGET.sub("]", ln)) for ln in lines]
    links = [t for ln in lines for t in LINK_TARGET.findall(ln)]
    return prose, links


text_added = collections.Counter()
unexpected = []
for path in modified():
    old, new = git_head(path), (ROOT / path).read_text(encoding="utf-8")
    print(f"== {path}")
    if path.endswith(".json"):
        o, n = json.loads(old), json.loads(new)
        if "series" in o.get("data", {}) or "series" in n.get("data", {}):
            print("   data series identical:", o["data"].get("series") == n["data"].get("series"))
        plus = show("text", list(strings({k: v for k, v in o.items() if k != "sources"})),
                    list(strings({k: v for k, v in n.items() if k != "sources"})))
        show("sources", list(strings(o.get("sources", []))), list(strings(n.get("sources", []))))
    else:
        op, ol = md_parts(old)
        np_, nl = md_parts(new)
        diff = [d for d in difflib.ndiff(op, np_) if d[:2] in ("+ ", "- ")]
        plus = show("prose", [d[2:] for d in diff if d.startswith("- ")], [d[2:] for d in diff if d.startswith("+ ")])
        show("link targets", ol, nl)
    text_added += plus
    for tok in plus:
        if tok not in ALLOWED and tok not in REPEAT:
            unexpected.append((path, tok))

print("\nTokens added to reader text, all files:", dict(sorted(text_added.items())))
for tok in sorted(text_added):
    why = ALLOWED.get(tok) or REPEAT.get(tok) or "UNEXPECTED"
    kind = "restored fact" if tok in ALLOWED else ("repeat, not from an official text" if tok in REPEAT else "?")
    print(f"   {tok} x{text_added[tok]}: {kind}: {why}")
print("UNEXPECTED:", unexpected or "none")
sys.exit(1 if unexpected else 0)
