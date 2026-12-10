"""r5_app_nums: list human-readable text in app/src (.ts/.tsx) that contains numbers (string literals and JSX text),
skipping code-like strings (CSS, paths, ids, format specs). Read-only.
Run: .venv/bin/python -I reviews/wave6/scratch/r5_app_nums.py"""
import glob
import os
import re

ROOT = os.getcwd()
files = sorted(glob.glob(os.path.join(ROOT, "app", "src", "**", "*.ts*"), recursive=True))
pat_str = re.compile(r"(\"(?:[^\"\\\n]|\\.)*\"|'(?:[^'\\\n]|\\.)*'|`(?:[^`\\]|\\.)*`)")
pat_jsx = re.compile(r">([^<>{}]*\d[^<>{}]*)<")
CODE = re.compile(r"^[\s\d.,:;%#()\-+*/=<>!&|?a-z_A-Z\[\]$@^~]*$")
for f in files:
    src = open(f, encoding="utf-8").read()
    out = []
    for m in list(pat_str.finditer(src)) + list(pat_jsx.finditer(src)):
        s = m.group(1) if m.re is pat_jsx else m.group(0)[1:-1]
        if not re.search(r"\d", s) or not re.search(r"[A-Za-z]{3,}\s+[A-Za-z]{2,}", s):
            continue  # needs a digit and at least two words of prose
        if re.search(r"(px|rem|em|rgba?|#[0-9a-f]{3,6}|var\(|\.json|\.csv|/data/|https?:|translate|scale\(|minmax|repeat\(|\bnth-)", s):
            continue
        ln = src[: m.start()].count("\n") + 1
        out.append((ln, s.strip()[:220]))
    if out:
        print("==", os.path.relpath(f, ROOT))
        for ln, s in sorted(set(out)):
            print(f"  L{ln}: {s}")
