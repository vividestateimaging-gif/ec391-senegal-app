"""Snapshot every section 6 build output: charts/s6-*.json, analysis/s6/facts/*.json, analysis/s6/takeaways.md.

Usage (from the repo root):
  .venv/bin/python reviews/fix/scratch/F-20261125-18/snap_s6.py <label>
      writes hashes_<label>.json and copies the files to snap_<label>/ (both in this scratch folder),
      prints the file count and the combined sha256 (sha256 over "path NUL file-sha256 newline", sorted by path).
  .venv/bin/python reviews/fix/scratch/F-20261125-18/snap_s6.py --compare <label_a> <label_b>
      lists the files whose sha256 differs between two saved snapshots.
Writes only inside its own folder.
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
    files = sorted((ROOT / "charts").glob("s6-*.json")) + sorted((ROOT / "analysis" / "s6" / "facts").glob("*.json"))
    files.append(ROOT / "analysis" / "s6" / "takeaways.md")
    return files


def snap(label: str) -> None:
    dest = HERE / f"snap_{label}"
    if dest.exists():
        shutil.rmtree(dest)
    files, combined = {}, hashlib.sha256()
    for p in outputs():
        rel = str(p.relative_to(ROOT))
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        files[rel] = h
        combined.update(rel.encode() + b"\0" + h.encode() + b"\n")
        (dest / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(p, dest / rel)
    out = {"label": label, "n": len(files), "combined": combined.hexdigest(), "files": files}
    (HERE / f"hashes_{label}.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(f"{label}: {len(files)} files, combined sha256 {out['combined']}")


def compare(a_label: str, b_label: str) -> None:
    a = json.loads((HERE / f"hashes_{a_label}.json").read_text(encoding="utf-8"))
    b = json.loads((HERE / f"hashes_{b_label}.json").read_text(encoding="utf-8"))
    keys = sorted(set(a["files"]) | set(b["files"]))
    diff = [k for k in keys if a["files"].get(k) != b["files"].get(k)]
    print(f"{a_label}: {a['n']} files, combined {a['combined']}")
    print(f"{b_label}: {b['n']} files, combined {b['combined']}")
    print(f"{len(diff)} file(s) differ" + (":" if diff else ""))
    for k in diff:
        print("  ", k)


if __name__ == "__main__":
    if sys.argv[1] == "--compare":
        compare(sys.argv[2], sys.argv[3])
    else:
        snap(sys.argv[1])
