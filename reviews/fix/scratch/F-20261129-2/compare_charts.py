"""Compare two folders of s9 chart files and say exactly what moved.
Usage: .venv/bin/python reviews/fix/scratch/F-20261129-2/compare_charts.py <dir_a> <dir_b>
Paths are relative to the project root (for example reviews/fix/scratch/F-20261129-2/before charts).

For each file: byte-identical, or a list of the fields that changed. The data block is walked leaf by leaf, so a changed
table cell is named with its row and column. For every changed leaf the numeric tokens of the old and new text are
compared, and any token that appears in one and not the other is listed. The last line says whether any numeric token
changed anywhere in a data block, which is the test the fix round asks for (only text may move, never a number).
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
NUMBER = re.compile(r"\d[\d,]*(?:\.\d+)?")
TEXT_FIELDS = ("title", "subtitle", "note", "takeaway", "x_label", "y_label", "units")


def leaves(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from leaves(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from leaves(v, f"{path}[{i}]")
    else:
        yield path.lstrip("."), obj


def numbers(x):
    return sorted(NUMBER.findall(json.dumps(x, ensure_ascii=False)))


def main(a: str, b: str) -> int:
    da, db = ROOT / a, ROOT / b
    any_numeric_data_change = False
    for pa in sorted(da.glob("s9-*.json")):
        pb = db / pa.name
        if not pb.exists():
            print(f"{pa.name}: MISSING in {b}")
            continue
        ra, rb = pa.read_bytes(), pb.read_bytes()
        if ra == rb:
            print(f"{pa.name}: byte-identical")
            continue
        ca, cb = json.loads(ra), json.loads(rb)
        changed_text = [k for k in TEXT_FIELDS if ca.get(k) != cb.get(k)]
        other = sorted(k for k in set(ca) | set(cb) if k not in TEXT_FIELDS and k != "data" and ca.get(k) != cb.get(k))
        print(f"{pa.name}: changed text fields {changed_text or 'none'}, other changed fields {other or 'none'}")
        for k in other:
            print(f"    {k}: {json.dumps(ca.get(k), ensure_ascii=False)[:200]} -> {json.dumps(cb.get(k), ensure_ascii=False)[:200]}")
        la, lb = dict(leaves(ca.get("data"))), dict(leaves(cb.get("data")))
        if la == lb:
            print("    data block: identical")
            continue
        for path in sorted(set(la) | set(lb)):
            va, vb = la.get(path, "<absent>"), lb.get(path, "<absent>")
            if va == vb:
                continue
            na, nb = numbers(va), numbers(vb)
            gone, new = sorted(set(na) - set(nb)), sorted(set(nb) - set(na))
            print(f"    data leaf {path}:")
            print(f"      old: {json.dumps(va, ensure_ascii=False)[:300]}")
            print(f"      new: {json.dumps(vb, ensure_ascii=False)[:300]}")
            print(f"      numeric tokens removed: {gone or 'none'}, added: {new or 'none'}")
            if gone or new:
                any_numeric_data_change = True
    extra = sorted(p.name for p in db.glob("s9-*.json") if not (da / p.name).exists())
    if extra:
        print("files only in", b, ":", ", ".join(extra))
    print("RESULT: numeric token changed inside a data block:", "YES" if any_numeric_data_change else "NO")
    return 1 if any_numeric_data_change else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
