"""Hash every section 6 build output (charts/s6-*.json, analysis/s6/facts/*.json, analysis/s6/takeaways.md).

Usage: .venv/bin/python reviews/fix/scratch/F-20261125-14/hash_s6.py <label>
Writes reviews/fix/scratch/F-20261125-14/hashes_<label>.json and prints the combined sha256.
With a second label (compare mode), prints the files that differ between two saved hash files:
       .venv/bin/python reviews/fix/scratch/F-20261125-14/hash_s6.py --compare <label_a> <label_b>
Read only: never writes outside its own folder.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parent


def outputs() -> list[pathlib.Path]:
    files = sorted((ROOT / "charts").glob("s6-*.json")) + sorted((ROOT / "analysis" / "s6" / "facts").glob("*.json"))
    files.append(ROOT / "analysis" / "s6" / "takeaways.md")
    return files


def main() -> None:
    if sys.argv[1] == "--compare":
        a = json.loads((HERE / f"hashes_{sys.argv[2]}.json").read_text())
        b = json.loads((HERE / f"hashes_{sys.argv[3]}.json").read_text())
        keys = sorted(set(a["files"]) | set(b["files"]))
        diff = [k for k in keys if a["files"].get(k) != b["files"].get(k)]
        print(f"{sys.argv[2]}: {len(a['files'])} files, combined {a['combined']}")
        print(f"{sys.argv[3]}: {len(b['files'])} files, combined {b['combined']}")
        print(f"{len(diff)} file(s) differ:")
        for k in diff:
            print("  ", k)
        return
    label = sys.argv[1]
    files = {}
    combined = hashlib.sha256()
    for p in outputs():
        rel = str(p.relative_to(ROOT))
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        files[rel] = h
        combined.update(rel.encode() + b"\0" + h.encode() + b"\n")
    out = {"label": label, "n": len(files), "combined": combined.hexdigest(), "files": files}
    (HERE / f"hashes_{label}.json").write_text(json.dumps(out, indent=1) + "\n")
    print(f"{label}: {len(files)} files, combined sha256 {out['combined']}")


if __name__ == "__main__":
    main()
