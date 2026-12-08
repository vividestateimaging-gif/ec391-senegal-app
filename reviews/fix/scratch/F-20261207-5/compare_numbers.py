"""Compare the numbers in changed outputs with the committed version (F-20261207-5). Read-only.

Usage (from the repo root):
  .venv/bin/python reviews/fix/scratch/F-20261207-5/compare_numbers.py <file> [<file> ...]

For each file:
  - first checks that the committed version (git HEAD) has the hash recorded in hashes_baseline.txt, so HEAD is the
    state before this task
  - JSON: every numeric leaf (int or float, booleans left out) must be identical at the same path
  - JSON and text: the numbers written inside strings are counted before and after, and any number that appears or
    disappears is listed (a lead: a pinpoint such as "paragraph 112" may appear on purpose)
Exit code 1 if a numeric leaf differs or HEAD is not the baseline.
"""

import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
NUMBER = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")


def baseline() -> dict:
    out = {}
    for line in (HERE / "hashes_baseline.txt").read_text(encoding="utf-8").splitlines():
        h, p = line.split("  ", 1)
        out[p] = h
    return out


def leaves(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from leaves(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from leaves(v, f"{path}[{i}]")
    else:
        yield path, obj


def text_numbers(strings) -> Counter:
    c = Counter()
    for s in strings:
        c.update(t.rstrip(",") for t in NUMBER.findall(s))
    return c


def main(files) -> int:
    base, bad = baseline(), 0
    for rel in files:
        head_bytes = subprocess.run(["git", "-C", str(ROOT), "show", f"HEAD:{rel}"], capture_output=True).stdout
        now_bytes = (ROOT / rel).read_bytes()
        if base.get(rel) and hashlib.sha256(head_bytes).hexdigest() != base[rel]:
            print(f"{rel}: HEAD is not the baseline, compare by hand")
            bad += 1
            continue
        head_txt, now_txt = head_bytes.decode("utf-8"), now_bytes.decode("utf-8")
        if rel.endswith(".json"):
            h, n = json.loads(head_txt), json.loads(now_txt)
            hn = {p: v for p, v in leaves(h) if isinstance(v, (int, float)) and not isinstance(v, bool)}
            nn = {p: v for p, v in leaves(n) if isinstance(v, (int, float)) and not isinstance(v, bool)}
            diff = sorted(p for p in set(hn) | set(nn) if hn.get(p) != nn.get(p))
            hs = [v for _, v in leaves(h) if isinstance(v, str)]
            ns = [v for _, v in leaves(n) if isinstance(v, str)]
        else:
            diff, hs, ns = [], [head_txt], [now_txt]
        th, tn = text_numbers(hs), text_numbers(ns)
        gained, lost = sorted((tn - th).elements()), sorted((th - tn).elements())
        status = "numeric leaves identical" if not diff else f"{len(diff)} NUMERIC LEAVES DIFFER: {diff[:8]}"
        print(f"{rel}: {status}. Numbers in text gained {gained or 'none'}, lost {lost or 'none'}")
        bad += bool(diff)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
