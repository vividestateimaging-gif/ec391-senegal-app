"""F-20261126-7 scratch: list every value that differs between two sets of section 5 outputs.

Each directory holds (anywhere below it) s5-*.json chart files, tiva.json, sectors.json, sources.json
and takeaways.md. Files are matched by name. JSON is compared leaf by leaf, takeaways.md line by line.

Run: .venv/bin/python reviews/fix/scratch/F-20261126-7/diff_outputs.py <dir_a> <dir_b>
Exit code 0 when nothing differs, 1 otherwise.
"""
import json
import sys
from pathlib import Path


def leaves(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from leaves(v, f"{path}/{k}")
    elif isinstance(obj, list):
        yield f"{path}/#len", len(obj)
        for i, v in enumerate(obj):
            yield from leaves(v, f"{path}[{i}]")
    else:
        yield path, obj


def index(d: Path) -> dict:
    out = {}
    for p in sorted(d.rglob("*")):
        if p.is_file() and (p.suffix == ".json" or p.name == "takeaways.md"):
            out.setdefault(p.name, p)
    return out


def main(a: str, b: str) -> int:
    ia, ib = index(Path(a)), index(Path(b))
    names = sorted(set(ia) | set(ib))
    n_diff = 0
    for name in names:
        if name not in ia or name not in ib:
            print(f"{name}: only in {'A' if name in ia else 'B'}")
            n_diff += 1
            continue
        ta, tb = ia[name].read_text(encoding="utf-8"), ib[name].read_text(encoding="utf-8")
        if ta == tb:
            print(f"{name}: identical")
            continue
        n_diff += 1
        if name.endswith(".json"):
            la, lb = dict(leaves(json.loads(ta))), dict(leaves(json.loads(tb)))
            for k in sorted(set(la) | set(lb)):
                if la.get(k) != lb.get(k):
                    print(f"{name}: {k}: {la.get(k)!r} -> {lb.get(k)!r}")
        else:
            for i, (x, y) in enumerate(zip(ta.splitlines(), tb.splitlines()), 1):
                if x != y:
                    print(f"{name} line {i}:\n  A: {x[:300]}\n  B: {y[:300]}")
    print(f"{n_diff} file(s) differ")
    return 1 if n_diff else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
