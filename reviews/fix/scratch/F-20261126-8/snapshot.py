"""F-20261126-8 scratch: snapshot and compare section 7 outputs.

  save <label>         hash and store the text of charts/s7-*.json, analysis/s7/takeaways.md,
                       analysis/s7/facts/*.json and content/s7.md in reviews/fix/scratch/F-20261126-8/snap_<label>.json
  compare <a> <b>      list files whose bytes differ between two snapshots (exit 1 if any differ)
  diff <a> <b>         for each differing file, show the changed JSON paths (charts and facts) or changed lines,
                       and list every number that appears in one version but not the other

Run: .venv/bin/python reviews/fix/scratch/F-20261126-8/snapshot.py save before
"""
import difflib
import glob
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parent
NUMBER = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")


def files():
    out = sorted(glob.glob(str(ROOT / "charts" / "s7-*.json")))
    out += [str(ROOT / "analysis" / "s7" / "takeaways.md")]
    out += sorted(glob.glob(str(ROOT / "analysis" / "s7" / "facts" / "*.json")))
    out += [str(ROOT / "content" / "s7.md")]
    return [pathlib.Path(p) for p in out]


def save(label):
    snap = {}
    for p in files():
        b = p.read_bytes()
        snap[str(p.relative_to(ROOT))] = {"sha256": hashlib.sha256(b).hexdigest(), "text": b.decode("utf-8")}
    (HERE / f"snap_{label}.json").write_text(json.dumps(snap, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"saved {len(snap)} files to snap_{label}.json")


def load(label):
    return json.loads((HERE / f"snap_{label}.json").read_text(encoding="utf-8"))


def compare(a, b):
    A, B = load(a), load(b)
    diff = sorted(k for k in set(A) | set(B) if A.get(k, {}).get("sha256") != B.get(k, {}).get("sha256"))
    print(f"{len(set(A) | set(B))} files, {len(diff)} differ between {a} and {b}")
    for k in diff:
        print("  differs:", k, "(missing in one)" if k not in A or k not in B else "")
    return 1 if diff else 0


def walk(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, f"{path}[{i}]")
    else:
        yield path, obj


def numbers(text):
    return sorted(set(NUMBER.findall(text)))


def diff(a, b):
    A, B = load(a), load(b)
    for k in sorted(set(A) | set(B)):
        if A.get(k, {}).get("sha256") == B.get(k, {}).get("sha256"):
            continue
        print(f"\n===== {k}")
        ta, tb = A.get(k, {}).get("text", ""), B.get(k, {}).get("text", "")
        if k.endswith(".json"):
            pa, pb = dict(walk(json.loads(ta))), dict(walk(json.loads(tb)))
            for path in sorted(set(pa) | set(pb)):
                if pa.get(path, "<absent>") != pb.get(path, "<absent>"):
                    print(f"  {path}\n    before: {pa.get(path, '<absent>')!r}\n    after:  {pb.get(path, '<absent>')!r}")
                    na, nb = numbers(str(pa.get(path, ""))), numbers(str(pb.get(path, "")))
                    if na != nb:
                        print(f"    numbers only before: {sorted(set(na) - set(nb))}  only after: {sorted(set(nb) - set(na))}")
        else:
            for line in difflib.unified_diff(ta.splitlines(), tb.splitlines(), lineterm="", n=0):
                print("  " + line)
            na, nb = numbers(ta), numbers(tb)
            print(f"  numbers only before: {sorted(set(na) - set(nb))}  only after: {sorted(set(nb) - set(na))}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "save":
        save(sys.argv[2])
    elif cmd == "compare":
        sys.exit(compare(sys.argv[2], sys.argv[3]))
    elif cmd == "diff":
        diff(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit(f"unknown command {cmd}")
