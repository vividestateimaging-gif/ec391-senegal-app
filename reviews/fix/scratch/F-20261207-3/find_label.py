"""Read-only: print every string in the section 4 chart files that contains one of the substrings given as arguments.
Usage: python3 reviews/fix/scratch/F-20261207-3/find_label.py "HS 67" 6704 wig
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
needles = sys.argv[1:]


def strings(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from strings(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from strings(v, f"{path}[{i}]")
    elif isinstance(obj, str):
        yield path, obj


for f in sorted(ROOT.glob("charts/s4-*.json")):
    data = json.loads(f.read_text(encoding="utf-8"))
    for path, s in strings(data):
        if any(n.lower() in s.lower() for n in needles):
            print(f"{f.stem}  {path.lstrip('.')}: {s[:160]}")
