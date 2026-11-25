"""Print sha256 hashes of every section 9 output (F-20261118-4, read-only).

Usage: .venv/bin/python scripts/F-20261118-4/hash_outputs.py [--compare <earlier hash file> | --save <hash file>]
Covers charts/s9-*.json, analysis/s9/takeaways.md, analysis/s9/facts/*.json, data/clean/s9_case_timeline.csv,
data/MANIFEST.csv, data/manifest/T2.9.csv and content/s9.md. With --compare, reads an earlier output of this
script and prints which files changed, appeared or disappeared. With --save, writes the hashes to the named file
inside scripts/F-20261118-4/ (and nowhere else). Otherwise writes nothing.
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def targets():
    files = sorted((ROOT / "charts").glob("s9-*.json"))
    files += [ROOT / "analysis" / "s9" / "takeaways.md"]
    files += sorted((ROOT / "analysis" / "s9" / "facts").glob("*.json"))
    files += [ROOT / "data" / "clean" / "s9_case_timeline.csv", ROOT / "data" / "MANIFEST.csv",
              ROOT / "data" / "manifest" / "T2.9.csv", ROOT / "content" / "s9.md"]
    return files


def hashes():
    out = {}
    for f in targets():
        if f.exists():
            out[str(f.relative_to(ROOT))] = hashlib.sha256(f.read_bytes()).hexdigest()
    return out


def main(argv):
    now = hashes()
    if argv[:1] == ["--compare"]:
        old = {}
        for line in Path(argv[1]).read_text(encoding="utf-8").splitlines():
            parts = line.split()
            if len(parts) == 2 and len(parts[0]) == 64:
                old[parts[1]] = parts[0]
        changed = [k for k in sorted(now) if k in old and old[k] != now[k]]
        added = [k for k in sorted(now) if k not in old]
        gone = [k for k in sorted(old) if k not in now]
        print(f"{len(now)} files now, {len(old)} before: {len(changed)} changed, {len(added)} new, {len(gone)} gone")
        for k in changed:
            print("changed  " + k)
        for k in added:
            print("new      " + k)
        for k in gone:
            print("gone     " + k)
        return 0
    listing = "".join(f"{v}  {k}\n" for k, v in now.items())
    if argv[:1] == ["--save"]:
        out = (Path(__file__).resolve().parent / Path(argv[1]).name)
        out.write_text(listing, encoding="utf-8")
        print(f"saved {len(now)} hashes to {out.relative_to(ROOT)}")
        return 0
    print(listing, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
