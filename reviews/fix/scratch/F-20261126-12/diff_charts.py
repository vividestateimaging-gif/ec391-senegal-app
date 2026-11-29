"""Scratch for F-20261126-12 (read-only): compare every charts/s4-*.json with the copy attempt 1 saved before any change
(reviews/fix/scratch/F-20261126-12/<id>.json). Walks both JSON trees in parallel and prints every leaf that differs.
A changed number (int, float, bool or None against a number) is an ERROR. Changed strings, and added strings (a new
source entry, a longer note), are listed so they can be read. Exit 1 on any numeric change."""
import json
import pathlib
import sys

ROOT = pathlib.Path("/Users/caydenkhullar/Projects/ec391-senegal-app")
BEFORE = ROOT / "reviews" / "fix" / "scratch" / "F-20261126-12"
NUM = (int, float)

changes, errors = [], []


def walk(a, b, path):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a:
                added(b[k], f"{path}.{k}")
            elif k not in b:
                errors.append(f"REMOVED {path}.{k}: {a[k]!r}")
            else:
                walk(a[k], b[k], f"{path}.{k}")
    elif isinstance(a, list) and isinstance(b, list):
        for i in range(max(len(a), len(b))):
            if i >= len(a):
                added(b[i], f"{path}[{i}]")
            elif i >= len(b):
                errors.append(f"REMOVED {path}[{i}]: {a[i]!r}")
            else:
                walk(a[i], b[i], f"{path}[{i}]")
    elif a != b:
        if isinstance(a, str) and isinstance(b, str):
            changes.append(f"STRING {path}:\n      was: {a!r}\n      now: {b!r}")
        else:
            errors.append(f"NUMBER {path}: {a!r} -> {b!r}")


def added(v, path):
    """Anything added must be strings only (a source entry is a dict of strings)."""
    if isinstance(v, dict):
        for k, x in v.items():
            added(x, f"{path}.{k}")
    elif isinstance(v, list):
        for i, x in enumerate(v):
            added(x, f"{path}[{i}]")
    elif isinstance(v, str):
        changes.append(f"ADDED STRING {path}: {v!r}")
    else:
        errors.append(f"ADDED NON-STRING {path}: {v!r}")


identical = []
for before in sorted(BEFORE.glob("s4-*.json")):
    after = ROOT / "charts" / before.name
    a = json.loads(before.read_text(encoding="utf-8"))
    b = json.loads(after.read_text(encoding="utf-8"))
    if before.read_bytes() == after.read_bytes():
        identical.append(before.name)
        continue
    print("=" * 78)
    print(before.name, "differs")
    walk(a, b, before.stem)

print("=" * 78)
print(f"{len(identical)} chart files byte-identical to the baseline: {identical}")
print(f"{len(changes)} string changes:")
for c in changes:
    print("  ", c)
print(f"{len(errors)} numeric or structural changes:")
for e in errors:
    print("  ", e)
sys.exit(1 if errors else 0)
