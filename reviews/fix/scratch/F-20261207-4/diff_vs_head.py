"""Compare every charts/s3-*.json in the working tree with the committed copy (git HEAD), field by field.

Usage: .venv/bin/python reviews/fix/scratch/F-20261207-4/diff_vs_head.py

Prints each JSON path whose value differs, with old and new text for string fields. Any difference in a
non-string value (a number, a list of numbers) is reported as NUMBER CHANGE, because this task may change
wording only. Exit 1 if a non-string value changed. Standard library only.
"""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def flatten(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from flatten(v, path + "." + k)
    elif isinstance(obj, list):
        if all(not isinstance(v, (dict, list)) for v in obj):
            yield path.lstrip("."), obj
        else:
            for i, v in enumerate(obj):
                yield from flatten(v, "%s[%d]" % (path, i))
    else:
        yield path.lstrip("."), obj


def main():
    number_changes = 0
    text_changes = 0
    for f in sorted((ROOT / "charts").glob("s3-*.json")):
        rel = f.relative_to(ROOT).as_posix()
        old_raw = subprocess.run(["git", "-C", str(ROOT), "show", "HEAD:" + rel], capture_output=True, text=True)
        if old_raw.returncode != 0:
            print(rel, "NOT IN HEAD")
            continue
        old = dict(flatten(json.loads(old_raw.stdout)))
        new = dict(flatten(json.loads(f.read_text(encoding="utf-8"))))
        for key in sorted(set(old) | set(new)):
            if old.get(key) == new.get(key):
                continue
            o, n = old.get(key), new.get(key)
            if isinstance(o, str) and isinstance(n, str):
                text_changes += 1
                print("%s  %s\n  old: %s\n  new: %s" % (rel, key, o, n))
            else:
                number_changes += 1
                print("%s  %s  NUMBER CHANGE\n  old: %r\n  new: %r" % (rel, key, o, n))
    print("text fields changed: %d, non-text fields changed: %d" % (text_changes, number_changes))
    return 1 if number_changes else 0


if __name__ == "__main__":
    sys.exit(main())
