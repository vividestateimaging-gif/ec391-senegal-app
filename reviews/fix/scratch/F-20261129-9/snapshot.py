"""Snapshot and compare the section 2 and section 7 outputs for fix F-20261129-9.

Adapted from reviews/fix/scratch/F-20261129-4/snapshot.py (section 7 only) to cover section 2 too.

Snapshot (full contents): charts/s2-*.json, charts/s7-*.json, analysis/s2/facts/*.json, analysis/s7/facts/*.json,
analysis/s2/takeaways.md, analysis/s7/takeaways.md, content/s2.md, content/s7.md.
Hashes only: the snapshot files plus every other chart, every other content page, every other takeaways file,
analysis/s2/*.py, analysis/s7/*.py and config/peers.json, so the report can show what moved outside s2 and s7
(other agents work at the same time, so a change outside s2 and s7 is listed, not assumed to be mine).

Usage (from the repo root):
    .venv/bin/python reviews/fix/scratch/F-20261129-9/snapshot.py save <label>
    .venv/bin/python reviews/fix/scratch/F-20261129-9/snapshot.py hashes <label_a> <label_b>
    .venv/bin/python reviews/fix/scratch/F-20261129-9/snapshot.py numbers <label_a> <label_b>
        for every changed chart field and text line, the numbers before and after. Numeric JSON leaves must not move.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")
WORDNUM = re.compile(r"\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\b", re.I)
SECTIONS = ("s2", "s7")


def snap_files() -> list[Path]:
    out: list[Path] = []
    for s in SECTIONS:
        out += sorted((REPO / "charts").glob(f"{s}-*.json"))
        out += sorted((REPO / f"analysis/{s}/facts").glob("*.json"))
        out += [REPO / f"analysis/{s}/takeaways.md", REPO / f"content/{s}.md"]
    return [p for p in out if p.exists()]


def hash_files() -> list[Path]:
    out = snap_files()
    mine = set(out)
    out += sorted(p for p in (REPO / "charts").glob("*.json") if p not in mine)
    out += sorted(p for p in (REPO / "content").glob("*.md") if p not in mine)
    out += sorted(p for p in (REPO / "analysis").glob("*/takeaways.md") if p not in mine)
    for s in SECTIONS:
        out += sorted((REPO / f"analysis/{s}").glob("*.py"))
    out += [REPO / "config/peers.json"]
    return [p for p in out if p.exists()]


def rel(p: Path) -> str:
    return str(p.relative_to(REPO))


def save(label: str) -> None:
    hashes = {rel(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in hash_files()}
    snap = {}
    for p in snap_files():
        txt = p.read_text(encoding="utf-8")
        snap[rel(p)] = json.loads(txt) if p.suffix == ".json" else txt
    (HERE / f"hashes_{label}.json").write_text(json.dumps(hashes, indent=1, sort_keys=True), encoding="utf-8")
    (HERE / f"snapshot_{label}.json").write_text(json.dumps(snap, indent=1, ensure_ascii=False, sort_keys=True),
                                                 encoding="utf-8")
    print(f"{label}: hashed {len(hashes)} files, snapshot of {len(snap)} files")


def hashes(a: str, b: str) -> None:
    ha = json.loads((HERE / f"hashes_{a}.json").read_text(encoding="utf-8"))
    hb = json.loads((HERE / f"hashes_{b}.json").read_text(encoding="utf-8"))
    changed = sorted(k for k in ha.keys() & hb.keys() if ha[k] != hb[k])
    print(f"{a} vs {b}: {len(ha)} and {len(hb)} files, {len(changed)} differ")
    print(f"  only in {a}: {sorted(ha.keys() - hb.keys())}")
    print(f"  only in {b}: {sorted(hb.keys() - ha.keys())}")
    for k in changed:
        print("  differs:", k)


def leaves(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from leaves(v, f"{path}.{k}" if path else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from leaves(v, f"{path}[{i}]")
    else:
        yield path, obj


def show_text_change(where: str, o: str, w: str) -> None:
    no, nw = NUM.findall(o), NUM.findall(w)
    wo, ww = [x.lower() for x in WORDNUM.findall(o)], [x.lower() for x in WORDNUM.findall(w)]
    print(f"  {where}")
    print(f"     numbers before: {no}")
    print(f"     numbers after:  {nw}")
    print(f"     digits removed: {sorted(set(no) - set(nw))} | added: {sorted(set(nw) - set(no))}"
          f" | multiset equal: {sorted(no) == sorted(nw)}")
    print(f"     number words before: {wo} | after: {ww}")
    print(f"     before: {o}")
    print(f"     after:  {w}")


def numbers(a: str, b: str) -> None:
    sa = json.loads((HERE / f"snapshot_{a}.json").read_text(encoding="utf-8"))
    sb = json.loads((HERE / f"snapshot_{b}.json").read_text(encoding="utf-8"))
    non_string = 0
    for f in sorted(sa.keys() | sb.keys()):
        oa, ob = sa.get(f), sb.get(f)
        if oa == ob:
            continue
        print(f"\n== {f}")
        if isinstance(oa, str) or isinstance(ob, str):
            la, lb = (oa or "").splitlines(), (ob or "").splitlines()
            if len(la) != len(lb):
                print(f"  line count changed: {len(la)} -> {len(lb)}")
            for i in range(max(len(la), len(lb))):
                x = la[i] if i < len(la) else "<absent>"
                y = lb[i] if i < len(lb) else "<absent>"
                if x != y:
                    show_text_change(f"line {i + 1}", x, y)
            continue
        old, new = dict(leaves(oa)), dict(leaves(ob))
        for k in sorted(old.keys() | new.keys()):
            o, w = old.get(k, "<absent>"), new.get(k, "<absent>")
            if o == w:
                continue
            if not (isinstance(o, str) and isinstance(w, str)):
                non_string += 1
                print(f"  !! NON-STRING CHANGE at {k}: {o!r} -> {w!r}")
                continue
            show_text_change(k, o, w)
    print(f"\nnon-string (numeric) changes: {non_string}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "save":
        save(sys.argv[2])
    elif cmd == "hashes":
        hashes(sys.argv[2], sys.argv[3])
    elif cmd == "numbers":
        numbers(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit(f"unknown command {cmd}")
