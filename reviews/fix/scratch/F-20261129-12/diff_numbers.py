"""Compare files with their git HEAD version: which fields changed, and which numbers appeared or disappeared.

Usage: .venv/bin/python reviews/fix/scratch/F-20261129-12/diff_numbers.py [path ...]
With no paths, every file under charts/, content/ and analysis/*/takeaways.md that git reports as modified.
For chart JSON: lists changed top-level fields, sources removed or added, table cells removed or added, and whether
every data series is unchanged. For every file: the multiset of number tokens before and after. A number in the new
version that the old one did not have is a NEW number (must not happen in this task). Numbers that only disappear
come from cut sentences or cells, and are listed so each can be matched to a cut.
"""
from __future__ import annotations

import collections
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
NUM = re.compile(r"(?<![\w.])-?\d[\d,]*(?:\.\d+)?")


def git_head(path: str) -> str | None:
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"HEAD:{path}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def modified() -> list[str]:
    r = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "--", "charts", "content", "analysis"],
                       capture_output=True, text=True, check=True)
    out = []
    for ln in r.stdout.splitlines():
        p = ln[3:]
        if p.startswith("charts/") or p.startswith("content/") or p.endswith("takeaways.md"):
            out.append(p)
    return sorted(out)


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


def numbers(texts) -> collections.Counter:
    c = collections.Counter()
    for t in texts:
        for m in NUM.findall(t):
            c[m.replace(",", "")] += 1
    return c


def report(path: str) -> int:
    old_s, new_p = git_head(path), ROOT / path
    new_s = new_p.read_text(encoding="utf-8") if new_p.exists() else None
    print(f"== {path}")
    if old_s is None or new_s is None:
        print("   new file" if old_s is None else "   deleted")
        return 0
    if path.endswith(".json"):
        old, new = json.loads(old_s), json.loads(new_s)
        changed = [k for k in sorted(set(old) | set(new)) if old.get(k) != new.get(k)]
        print("   fields changed:", changed)
        os_, ns_ = {(s["name"], s["url"]) for s in old.get("sources", [])}, {(s["name"], s["url"]) for s in new.get("sources", [])}
        for s in sorted(os_ - ns_):
            print("   source removed:", s[0], "|", s[1])
        for s in sorted(ns_ - os_):
            print("   source added:", s[0], "|", s[1])
        od, nd = old.get("data", {}), new.get("data", {})
        if "series" in od or "series" in nd:
            print("   series identical:", od.get("series") == nd.get("series"))
        if "rows" in od or "rows" in nd:
            if od.get("columns") != nd.get("columns"):
                print("   columns:", od.get("columns"), "->", nd.get("columns"))
            ocells = collections.Counter(str(x) for r in od.get("rows", []) for x in r)
            ncells = collections.Counter(str(x) for r in nd.get("rows", []) for x in r)
            for cell in sorted((ocells - ncells).elements()):
                print("   cell removed:", cell[:300])
            for cell in sorted((ncells - ocells).elements()):
                print("   cell added:  ", cell[:300])
            print("   rows:", len(od.get("rows", [])), "->", len(nd.get("rows", [])))
        for k in ("note", "takeaway", "title", "subtitle"):
            if old.get(k) != new.get(k):
                print(f"   {k} before: {old.get(k)}")
                print(f"   {k} after:  {new.get(k)}")
        on, nn = numbers(strings(old)), numbers(strings(new))
    else:
        on, nn = numbers([old_s]), numbers([new_s])
    new_nums = nn - on
    gone = on - nn
    print("   NEW numbers (must be none):", sorted(new_nums.elements()) or "none")
    print("   numbers gone:", sorted(gone.elements()) or "none")
    return sum(new_nums.values())


paths = sys.argv[1:] or modified()
total_new = sum(report(p) for p in paths)
print(f"\n{len(paths)} files, {total_new} new number tokens")
sys.exit(1 if total_new else 0)
