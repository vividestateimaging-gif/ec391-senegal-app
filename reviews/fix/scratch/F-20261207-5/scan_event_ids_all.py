"""Read-only: list timeline event ids (E01 to E99) in reader-facing text across ALL sections (F-20261207-5).

Usage (from the repo root): .venv/bin/python reviews/fix/scratch/F-20261207-5/scan_event_ids_all.py

scripts/find_internal_ids.py does not look for event ids, so this lists them as leads. Chart strings are read
without the id, script, url, retrieved and pending_clearance fields (the app never shows an event's id). Pages and
takeaways are read without URLs, link targets and inline code. Nothing is changed.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
EVENT_ID = re.compile(r"\b[Ee]vent [A-Z]?\d{2}\b|\bE\d{2}\b")
SKIP = {"id", "script", "url", "retrieved", "pending_clearance"}
URL = re.compile(r"https?://\S+")
LINK = re.compile(r"\]\([^)]*\)")
CODE = re.compile(r"`[^`]*`")


def strings(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k not in SKIP:
                yield from strings(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from strings(v, f"{path}[{i}]")
    elif isinstance(obj, str):
        yield path.lstrip("."), obj


def main() -> int:
    n = 0
    for f in sorted((ROOT / "charts").glob("*.json")):
        for field, text in strings(json.loads(f.read_text(encoding="utf-8"))):
            for m in EVENT_ID.finditer(URL.sub("", text)):
                n += 1
                print(f"CHART {f.stem} {field}: {m.group(0)}")
    for f in sorted((ROOT / "content").glob("*.md")):
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for m in EVENT_ID.finditer(CODE.sub("", URL.sub("", LINK.sub("]", line)))):
                n += 1
                print(f"PAGE {f.name} line {i}: {m.group(0)}")
    for f in sorted((ROOT / "analysis").glob("*/takeaways.md")):
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for m in EVENT_ID.finditer(CODE.sub("", URL.sub("", LINK.sub("]", line)))):
                n += 1
                print(f"TAKEAWAYS {f.parent.name} line {i}: {m.group(0)}")
    print(f"{n} event-id hits")
    return 0


if __name__ == "__main__":
    sys.exit(main())
