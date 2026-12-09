"""Scan every added or changed line under app/ (git diff against HEAD) for em dashes,
en dashes and semicolons, and for internal ids in the reader-facing files.

Reader-facing: MethodsPage.tsx, PromptLogPage.tsx, manifest.ts (badge labels).
Code files may use semicolons in code, so only reader-facing lines are checked
for them, but every changed line is checked for em dashes.

Usage (from the repo root): .venv/bin/python -I reviews/fix/scratch/F-20261208-2/scan_dashes.py
"""
import re
import subprocess

READER = ("app/src/pages/MethodsPage.tsx", "app/src/pages/PromptLogPage.tsx", "app/src/pages/methods/manifest.ts")
INTERNAL_ID = re.compile(r"\b(G\d+(\.\d+)?|X\d+|T\d+\.\d+[a-z]?|D\d{1,2}|[RC]\d|DF\d+|F-\d{8}-\d+)\b")

diff = subprocess.run(["git", "diff", "-U0", "--", "app"], capture_output=True, text=True, check=True).stdout
current = None
problems = []
added = 0
for line in diff.splitlines():
    if line.startswith("+++ b/"):
        current = line[6:]
        continue
    if not line.startswith("+") or line.startswith("+++"):
        continue
    added += 1
    text = line[1:]
    if "—" in text or "–" in text:
        problems.append(f"dash   {current}: {text.strip()}")
    if current in READER:
        stripped = text.strip()
        is_comment = stripped.startswith(("//", "*", "/*", "{/*"))
        # HTML entities (&apos; &ldquo;) render as quote marks, not semicolons.
        if ";" in re.sub(r"&[a-z]+;", "", text) and not is_comment:
            problems.append(f"semi   {current}: {stripped}")
        if INTERNAL_ID.search(text) and not is_comment:
            problems.append(f"id     {current}: {stripped}")
print(f"{added} added lines under app/ checked")
for p in problems:
    print(p)
print(f"{len(problems)} problem(s)")
