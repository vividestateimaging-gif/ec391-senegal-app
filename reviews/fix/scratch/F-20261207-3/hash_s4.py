"""Hash every section 4 output (charts, results, takeaways, page draft, content/s4.md) to a file.
Usage: .venv/bin/python reviews/fix/scratch/F-20261207-3/hash_s4.py <label> [<other label>]
Writes reviews/fix/scratch/F-20261207-3/hashes_<label>.txt and, when a second label is given, prints the files
that differ from hashes_<other label>.txt. Exit code 1 when anything differs (used for the byte-identical check).
"""
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parent


def snapshot() -> dict:
    files = sorted(ROOT.glob("charts/s4-*.json")) + sorted((ROOT / "analysis" / "s4" / "results").glob("*.json"))
    files += [ROOT / "content" / "s4.md", ROOT / "analysis" / "s4" / "takeaways.md", ROOT / "analysis" / "s4" / "page_draft.md"]
    return {str(f.relative_to(ROOT)): hashlib.sha256(f.read_bytes()).hexdigest() for f in files if f.exists()}


def main() -> int:
    label = sys.argv[1]
    snap = snapshot()
    out = HERE / f"hashes_{label}.txt"
    out.write_text("".join(f"{h}  {f}\n" for f, h in snap.items()), encoding="utf-8")
    print(f"wrote {out} ({len(snap)} files)")
    if len(sys.argv) > 2:
        other = HERE / f"hashes_{sys.argv[2]}.txt"
        prev = {}
        for line in other.read_text(encoding="utf-8").splitlines():
            h, f = line.split("  ", 1)
            prev[f.strip()] = h
        changed = [f for f in snap if prev.get(f) != snap[f]]
        missing = [f for f in prev if f not in snap]
        new = [f for f in snap if f not in prev]
        print("changed:", changed)
        print("missing:", missing)
        print("new:", new)
        return 1 if (changed or missing or new) else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
