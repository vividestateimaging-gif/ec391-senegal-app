"""List reader-facing strings in charts/s9-*.json (and content/s9.md, analysis/s9/takeaways.md) that contain file paths or
internal ids. Skips the structured fields script, url, pending_clearance and rubric_rows. Read-only.
Run: .venv/bin/python reviews/fix/scratch/F-20261207-1/list_paths_in_charts.py
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[4]
PATH = re.compile(r"(?:data/clean/|data/raw/|config/|analysis/|scripts/|charts/|research/|reviews/|\.csv\b|\.json\b|\.py\b|\.parquet\b)")
IDS = re.compile(r"\b(?:G\d\.\d+|T\d\.\d+[a-z]?|D-ANSD|D\d{1,2}|X\d+|F-\d{8}-\d+|Wave \d+|Gate \d+)\b")
SKIP = {"script", "url", "pending_clearance", "rubric_rows"}


def walk(obj, where):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in SKIP:
                continue
            yield from walk(v, f"{where}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, f"{where}[{i}]")
    elif isinstance(obj, str):
        yield where, obj


n = 0
for f in sorted((ROOT / "charts").glob("s9-*.json")):
    data = json.loads(f.read_text(encoding="utf-8"))
    for where, s in walk(data, f.stem):
        if PATH.search(s) or IDS.search(s):
            n += 1
            print(f"{where}: {s[:300]}")
            print("-" * 60)
for name in ("content/s9.md", "analysis/s9/takeaways.md"):
    for i, line in enumerate((ROOT / name).read_text(encoding="utf-8").splitlines(), 1):
        for m in PATH.finditer(line):
            n += 1
            print(f"{name} line {i}: ...{line[max(0, m.start() - 80):m.end() + 40]}...")
print("hits:", n)
