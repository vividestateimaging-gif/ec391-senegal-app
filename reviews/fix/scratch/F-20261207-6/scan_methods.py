"""F-20261207-6 scratch: plain-words scan of the Methods page as a reader sees it.

Usage: .venv/bin/python reviews/fix/scratch/F-20261207-6/scan_methods.py <label>

Reads the files dump_methods.mjs wrote for <label> (prose text, <code> list,
links, data dictionary rows) and the Methods page source files, then prints:

  A. internal ids in the page prose (the project's own pattern from
     scripts/find_internal_ids.py plus this task's extra ids: DF10, C1, E12,
     G4, T7, P3-SEND, A1 and similar)
  B. file paths and file names in the page prose (web addresses left out)
  C. every <code> element outside the data dictionary tables
  D. every link outside the data dictionary whose text looks like a path
  E. chart ids cited in the prose (the site's evidence convention, listed for review)
  F. internal ids in the data dictionary columns (file, notes, made-by)
  G. reader-facing strings in the source files that are not rendered in the
     normal page state (placeholders, loading text, search hint) with paths or ids

Exit code 0 always. The counts are the result. Writes the same report to
methods_<label>_scan.txt next to this script.
"""

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent.parent
label = sys.argv[1] if len(sys.argv) > 1 else "now"

# scripts/find_internal_ids.py's INTERNAL_ID (kept equal to check_content.py's)
PROJECT_ID = re.compile(r"\b(?:G\d\.\d+|T\d\.\d+[a-z]?|D-ANSD|D\d{1,2}|F-\d{8}-\d+|X\d+|Wave \d+|Gate \d+)\b")
# Extra ids named in this task: DF10, decisions C1 to C5, event ids E12, rubric rows G4,
# task ids without a decimal (T7), packets (P3-SEND), approvals (A1), G3.x is in PROJECT_ID.
EXTRA_ID = re.compile(r"\b(?:DF\d+|C\d|E\d{1,2}|G\d|T\d|P\d(?:-[A-Z]+)?|A\d|S\d\.\d+)\b")
CLAIM_ID = re.compile(r"\[C\d{2,3}\b[^\]]*\]")
WEB = re.compile(r"\b(?:https?://\S+|(?:[\w-]+\.)+(?:org|com|int|gov|fr|nl|sn|world|app|io)(?:/\S*)?)")
FILE_NAME = re.compile(r"(?<![\w@])[\w.-]+\.(?:md|csv|json|py|ts|tsx|mjs|js|parquet|xlsx|xls|pdf|zip|txt|ya?ml|toml)\b")
REPO_PATH = re.compile(
    r"(?<![\w/:.])(?:\.venv|data|analysis|charts|scripts|content|config|app|prompt-log|reviews|research|queue|inbox|approvals|public|src)"
    r"/[\w./-]*"
)
CHART_ID = re.compile(r"\b(?:s\d|gravity|home)-[a-z0-9][a-z0-9-]*\b")
PATHLIKE_LINK = re.compile(r"[/\\]|\.(?:md|csv|json|py|ts|tsx)\b")


def load(name):
    return (HERE / f"methods_{label}_{name}").read_text(encoding="utf-8")


prose = load("prose.txt")
code = json.loads(load("code.json"))
links = json.loads(load("links.json"))
manifest = json.loads(load("manifest.json"))
lines_out = []


def say(s=""):
    lines_out.append(s)


def hits(pattern, text):
    return [m.group(0) for m in pattern.finditer(text)]


def without_web(text):
    return WEB.sub(" ", text)


prose_lines = [ln for ln in prose.splitlines() if ln.strip()]

say(f"Plain-words scan of the built Methods page, label '{label}'")
say(f"prose lines: {len(prose_lines)}, code elements outside the dictionary: {len(code)}, links: {len(links)}")
say()

say("A. Internal ids in the page prose")
a_count = 0
for ln in prose_lines:
    t = without_web(ln)
    found = hits(PROJECT_ID, t) + hits(EXTRA_ID, t) + hits(CLAIM_ID, t)
    if found:
        a_count += len(found)
        say(f"  {sorted(set(found))}  <- {ln.strip()[:160]}")
say(f"  total: {a_count}")
say()

say("B. File paths and file names in the page prose (web addresses left out)")
b_count = 0
for ln in prose_lines:
    t = without_web(ln)
    found = hits(REPO_PATH, t) + hits(FILE_NAME, t)
    if found:
        b_count += len(found)
        say(f"  {sorted(set(found))}  <- {ln.strip()[:160]}")
say(f"  total: {b_count}")
say()

say("C. <code> elements outside the data dictionary tables")
for c in code:
    say(f"  {c}")
say(f"  total: {len(code)}")
say()

say("D. Links outside the data dictionary whose text looks like a path or file name")
d_count = 0
for lk in links:
    if lk["inDictionary"]:
        continue
    text = lk["text"]
    if PATHLIKE_LINK.search(without_web(text)):
        d_count += 1
        say(f"  text={text!r} href={lk['href']}")
say(f"  total: {d_count}")
say("  (all links outside the dictionary, for review)")
for lk in links:
    if not lk["inDictionary"]:
        say(f"    {lk['text']!r} -> {lk['href']}")
say()

say("E. Chart ids cited in the prose (evidence links, listed for review)")
e_ids = sorted(set(hits(CHART_ID, prose)))
say(f"  {e_ids}")
say()

say("F. Internal ids in the data dictionary (file, notes, made-by columns)")
f_count = 0
examples = []
for g in manifest["groups"]:
    for row in g["rows"]:
        for i, cell in enumerate(row):
            col = g["head"][i] if i < len(g["head"]) else str(i)
            if col in ("Link",):
                continue
            t = without_web(cell)
            found = hits(PROJECT_ID, t) + hits(CLAIM_ID, t) + [x for x in hits(EXTRA_ID, t) if not x.startswith("C")]
            if found:
                f_count += 1
                if len(examples) < 40:
                    examples.append(f"  [{g['group']} | {col}] {sorted(set(found))}  <- {cell[:140]}")
for e in examples:
    say(e)
say(f"  cells with an id: {f_count} (first 40 shown)")
say(f"  summary line: {manifest['summary']}")
say()

say("G. Source lines (JSX text and strings) with a path or id outside a link target or code comment")
SRC_FILES = [ROOT / "app/src/pages/MethodsPage.tsx", *sorted((ROOT / "app/src/pages/methods").glob("*.ts*"))]
# Constructs whose paths are link targets or data locations, never shown as text.
TARGET = re.compile(
    r"repoFile\([^)]*\)|repoFolder\([^)]*\)|loadText\([^)]*\)|scripts=\{\[[^\]]*\]\}|path=\{?['\"][^'\"]*['\"]\}?"
    r"|(?:file|folder)=\{?['\"][^'\"]*['\"]\}?|path: ['\"][^'\"]*['\"]"
    r"|href=\{[^}]*\}|href=['\"][^'\"]*['\"]|\{/\*.*?\*/\}|//.*$|index\.docs\.manifest|SCRIPT_PATH = .*$"
)
g_count = 0
for f in SRC_FILES:
    for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        s = line.strip()
        if s.startswith(("//", "*", "/*", "import ")):
            continue
        t = without_web(TARGET.sub(" ", line))
        found = hits(REPO_PATH, t) + hits(FILE_NAME, t) + hits(PROJECT_ID, t) + hits(EXTRA_ID, t)
        if found:
            g_count += 1
            say(f"  {f.relative_to(ROOT)}:{n} {sorted(set(found))}  <- {s[:150]}")
say(f"  total: {g_count}")
say()
say(f"SUMMARY ids_in_prose={a_count} paths_in_prose={b_count} code_outside_dict={len(code)} "
    f"pathlike_link_text={d_count} dict_cells_with_ids={f_count} source_strings={g_count}")

report = "\n".join(lines_out) + "\n"
(HERE / f"methods_{label}_scan.txt").write_text(report, encoding="utf-8")
print(report)
