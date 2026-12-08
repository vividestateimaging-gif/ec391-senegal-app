"""Read-only: list file paths, internal ids and build-process words in section 7 reader-facing text (decision 10).

Scans:
  charts/s7-*.json   every string except the fields that are addresses or ids by design: "id", "script" (the app
                     builds the repo link from it), "rubric_rows", "pending_clearance", and each source's "url" and
                     "retrieved". So the title, units, labels, columns, cells, note, takeaway and source names are read.
  content/s7.md      every line, after removing URLs and markdown link targets (the link text stays).
Patterns:
  path       a folder path (data/, config/, analysis/, research/, reviews/, scripts/, charts/, content/, app/,
             queue/, inbox/, prompt-log/) or a file name ending in .csv .json .py .md .parquet .pdf .xlsx .zip .txt
  id         the finder's internal ids (scripts/find_internal_ids.py), plus lowercase wave/gate, E-numbers (E12),
             the policy brief's citation tags (W2, W3, B1, D4, U1) and claim ids ([C24])
  process    orchestrator, DECISIONS.md, MANIFEST, clean file, raw file, fact row, builder, T1.5-style task words
Each hit is printed with where it sits, so a person can judge it. Exit code 0 always (it is a lead finder).
Run: .venv/bin/python reviews/fix/scratch/F-20261207-2/scan_plain.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SKIP_KEYS = {"id", "script", "rubric_rows", "pending_clearance", "url", "retrieved"}
PATH = re.compile(r"\b(?:data|config|analysis|research|reviews|scripts|charts|content|app|queue|inbox|prompt-log)/[\w./%-]*"
                  r"|\b[\w-]+\.(?:csv|json|py|md|parquet|pdf|xlsx|zip|txt)\b")
ID = re.compile(r"\b(?:G\d\.\d+|T\d\.\d+[a-z]?|D-ANSD|D\d{1,2}|F-\d{8}-\d+|X\d+|[Ww]ave \d+|[Gg]ate \d+|E\d{1,2}"
                r"|[WBU]\d{1,2})\b|\[C\d{2,3}\b[^\]]*\]")
PROCESS = re.compile(r"\b(?:[Oo]rchestrator|DECISIONS\.md|MANIFEST|clean file|raw file|fact row|builder|"
                     r"G19_STATUS|pending_clearance)\b")
URL = re.compile(r"https?://\S+")
LINK_TARGET = re.compile(r"\]\([^)]*\)")


def strings(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in SKIP_KEYS:
                continue
            yield from strings(v, f"{path}.{k}" if path else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from strings(v, f"{path}[{i}]")
    elif isinstance(obj, str):
        yield path, obj


def hits(text: str) -> list[tuple[str, str]]:
    out = []
    for kind, pat in (("path", PATH), ("id", ID), ("process", PROCESS)):
        for m in pat.finditer(text):
            out.append((kind, m.group(0)))
    return out


def context(text: str, token: str, width: int = 60) -> str:
    i = text.find(token)
    return text[max(0, i - width): i + len(token) + width].replace("\n", " ")


def main() -> None:
    n = 0
    for f in sorted((ROOT / "charts").glob("s7-*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        for where, s in strings(data):
            for kind, tok in hits(s):
                n += 1
                print(f"{f.stem} {where}: {kind} {tok!r}  ...{context(s, tok)}...")
    page = (ROOT / "content" / "s7.md").read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(page, 1):
        prose = URL.sub("", LINK_TARGET.sub("]", line))
        for kind, tok in hits(prose):
            n += 1
            print(f"content/s7.md line {i}: {kind} {tok!r}  ...{context(prose, tok)}...")
    print(f"total hits: {n}")


if __name__ == "__main__":
    main()
