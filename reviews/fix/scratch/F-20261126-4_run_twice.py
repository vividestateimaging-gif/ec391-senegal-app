"""F-20261126-4 scratch: is analysis/s3/run_all.py byte-identical across two runs?

Run: .venv/bin/python reviews/fix/scratch/F-20261126-4_run_twice.py snapshot   (after run 1: store sha256 of every output)
     .venv/bin/python reviews/fix/scratch/F-20261126-4_run_twice.py compare    (after run 2: compare)
Outputs covered: charts/s3-*.json, analysis/s3/takeaways.md, analysis/s3/page_draft.md, analysis/s3/facts.json,
analysis/s3/facts/*.json. Writes only reviews/fix/scratch/F-20261126-4_run1_hashes.json.
"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
STORE = ROOT / "reviews" / "fix" / "scratch" / "F-20261126-4_run1_hashes.json"


def outputs() -> dict[str, str]:
    files = sorted((ROOT / "charts").glob("s3-*.json"))
    files += [ROOT / "analysis" / "s3" / n for n in ("takeaways.md", "page_draft.md", "facts.json")]
    files += sorted((ROOT / "analysis" / "s3" / "facts").glob("*.json"))
    return {str(f.relative_to(ROOT)): hashlib.sha256(f.read_bytes()).hexdigest() for f in files}


mode = sys.argv[1] if len(sys.argv) > 1 else "snapshot"
now = outputs()
if mode == "snapshot":
    STORE.write_text(json.dumps(now, indent=1) + "\n", encoding="utf-8")
    print(f"stored {len(now)} hashes in {STORE.relative_to(ROOT)}")
else:
    before = json.loads(STORE.read_text(encoding="utf-8"))
    changed = sorted(k for k in now if before.get(k) != now[k])
    missing = sorted(set(before) - set(now))
    print(f"compared {len(now)} outputs: {len(changed)} changed, {len(missing)} missing")
    for k in changed:
        print("  CHANGED", k)
    for k in missing:
        print("  MISSING", k)
    sys.exit(1 if changed or missing else 0)
