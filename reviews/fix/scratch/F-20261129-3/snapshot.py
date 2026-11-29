"""F-20261129-3 scratch: snapshot and compare the section 3 outputs.

Run: .venv/bin/python reviews/fix/scratch/F-20261129-3/snapshot.py store <label>
         stores sha256 of every section 3 output in <label>_hashes.json and copies charts/s3-*.json to <label>/
     .venv/bin/python reviews/fix/scratch/F-20261129-3/snapshot.py compare <label_a> <label_b>
         lists outputs whose hash differs and, for chart files, which JSON fields moved (with old and new text
         for string fields, and the number of differing points for data fields)

Outputs covered: charts/s3-*.json, analysis/s3/takeaways.md, analysis/s3/page_draft.md, analysis/s3/facts.json,
analysis/s3/facts/*.json. Writes only inside reviews/fix/scratch/F-20261129-3/.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parent


def outputs() -> list[pathlib.Path]:
    files = sorted((ROOT / "charts").glob("s3-*.json"))
    files += [ROOT / "analysis" / "s3" / n for n in ("takeaways.md", "page_draft.md", "facts.json")]
    files += sorted((ROOT / "analysis" / "s3" / "facts").glob("*.json"))
    return [f for f in files if f.exists()]


def hashes() -> dict[str, str]:
    return {str(f.relative_to(ROOT)): hashlib.sha256(f.read_bytes()).hexdigest() for f in outputs()}


def store(label: str) -> None:
    h = hashes()
    (HERE / f"{label}_hashes.json").write_text(json.dumps(h, indent=1) + "\n", encoding="utf-8")
    dest = HERE / label
    dest.mkdir(exist_ok=True)
    n = 0
    for f in outputs():
        if f.parent == ROOT / "charts":
            shutil.copy2(f, dest / f.name)
            n += 1
    print(f"stored {len(h)} hashes in {label}_hashes.json and copied {n} chart files to {label}/")


def field_diff(a: dict, b: dict, prefix: str = "") -> list[str]:
    out = []
    for k in sorted(set(a) | set(b)):
        va, vb = a.get(k), b.get(k)
        if va == vb:
            continue
        key = f"{prefix}{k}"
        if isinstance(va, dict) and isinstance(vb, dict):
            out += field_diff(va, vb, key + ".")
        elif isinstance(va, str) or isinstance(vb, str):
            out.append(f"{key}:\n      old: {va}\n      new: {vb}")
        elif isinstance(va, list) and isinstance(vb, list) and len(va) == len(vb):
            n = sum(1 for x, y in zip(va, vb) if x != y)
            out.append(f"{key}: {n} of {len(va)} items differ")
        else:
            out.append(f"{key}: old={json.dumps(va)[:200]} new={json.dumps(vb)[:200]}")
    return out


def compare(a: str, b: str) -> int:
    ha = json.loads((HERE / f"{a}_hashes.json").read_text(encoding="utf-8"))
    hb = json.loads((HERE / f"{b}_hashes.json").read_text(encoding="utf-8"))
    changed = sorted(k for k in hb if ha.get(k) != hb[k])
    missing = sorted(set(ha) - set(hb))
    print(f"{a} vs {b}: {len(hb)} outputs, {len(changed)} changed, {len(missing)} missing")
    for k in changed:
        print("  CHANGED", k)
        pa, pb = HERE / a / pathlib.Path(k).name, HERE / b / pathlib.Path(k).name
        if k.startswith("charts/") and pa.exists() and pb.exists():
            da = json.loads(pa.read_text(encoding="utf-8"))
            db = json.loads(pb.read_text(encoding="utf-8"))
            for line in field_diff(da, db):
                print("    ", line)
    for k in missing:
        print("  MISSING", k)
    return 1 if changed or missing else 0


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "store":
        store(sys.argv[2])
    elif mode == "compare":
        sys.exit(compare(sys.argv[2], sys.argv[3]))
    else:
        raise SystemExit("usage: snapshot.py store <label> | compare <label_a> <label_b>")
