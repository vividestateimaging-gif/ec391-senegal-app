"""Snapshot and compare the section 2 outputs (F-20261126-2 scratch tool, not part of the build).

Usage:
  python snapshot.py save <label>      copy charts/s2-*.json, analysis/s2/facts/*.json and takeaways.md
                                       to reviews/fix/scratch/F-20261126-2/<label>/ and write <label>/hashes.json
  python snapshot.py compare <a> <b>   byte compare two saved snapshots, then for each changed chart list the
                                       top-level keys that differ (only `sources` may differ in this task)
"""
import hashlib
import json
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parent


def outputs():
    files = sorted((ROOT / "charts").glob("s2-*.json"))
    files += sorted((ROOT / "analysis" / "s2" / "facts").glob("*.json"))
    files.append(ROOT / "analysis" / "s2" / "takeaways.md")
    return files


def save(label):
    dest = HERE / label
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    hashes = {}
    for f in outputs():
        rel = str(f.relative_to(ROOT))
        hashes[rel] = hashlib.sha256(f.read_bytes()).hexdigest()
        out = dest / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(f, out)
    (dest / "hashes.json").write_text(json.dumps(hashes, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"saved {len(hashes)} files to {dest}")


def compare(a, b):
    ha = json.loads((HERE / a / "hashes.json").read_text(encoding="utf-8"))
    hb = json.loads((HERE / b / "hashes.json").read_text(encoding="utf-8"))
    only_a, only_b = sorted(set(ha) - set(hb)), sorted(set(hb) - set(ha))
    changed = sorted(k for k in set(ha) & set(hb) if ha[k] != hb[k])
    print(f"{a} vs {b}: {len(ha)} vs {len(hb)} files, {len(changed)} changed, only in {a}: {only_a}, only in {b}: {only_b}")
    for rel in changed:
        line = f"  changed: {rel}"
        if rel.endswith(".json"):
            ja = json.loads((HERE / a / rel).read_text(encoding="utf-8"))
            jb = json.loads((HERE / b / rel).read_text(encoding="utf-8"))
            keys = sorted(k for k in set(ja) | set(jb) if ja.get(k) != jb.get(k))
            line += f" (keys that differ: {keys})"
        print(line)
    if not changed and not only_a and not only_b:
        print("  byte-identical")


if __name__ == "__main__":
    if sys.argv[1] == "save":
        save(sys.argv[2])
    elif sys.argv[1] == "compare":
        compare(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit(__doc__)
