"""Read-only: where the official-text label sits in each s7 chart and in content/s7.md.

Prints, for each chart with the label, the note (with the label's sentence
marked), every other string that carries the label (path in the JSON) and the
first sentence of the note. Then every page sentence of content/s7.md that
carries the label.

Usage (from the repo root): .venv/bin/python -I reviews/fix/scratch/F-20261208-2/show_labels.py
"""
import json
import pathlib
import re

ROOT = pathlib.Path.cwd()
LABEL = "(official text, outside the course's approved source list)"


def walk(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk(v, f"{path}.{k}" if path else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, f"{path}[{i}]")
    elif isinstance(obj, str):
        yield path, obj


for f in sorted((ROOT / "charts").glob("s7-*.json")):
    c = json.loads(f.read_text(encoding="utf-8"))
    hits = [(p, s) for p, s in walk(c) if LABEL in s]
    if not hits:
        continue
    print(f"===== {c['id']} ({c['type']}) =====")
    note = c["note"]
    print(f"note length {len(note)} chars, label at char {note.find(LABEL)}")
    print("NOTE:", note)
    print()
    for p, s in hits:
        if p == "note":
            continue
        print(f"  {p}: {s}")
    print()
    print("SOURCES:")
    for s in c["sources"]:
        print("  -", s["name"], "|", s["url"], "|", s.get("outside_approved_list", ""))
    print()

print("===== content/s7.md sentences with the label =====")
text = (ROOT / "content" / "s7.md").read_text(encoding="utf-8")
for n, line in enumerate(text.splitlines(), start=1):
    if LABEL in line:
        for m in re.finditer(re.escape(LABEL), line):
            start = max(0, m.start() - 160)
            print(f"line {n}: ...{line[start:m.end() + 20]}")
print("label count in content/s7.md:", text.count(LABEL))
