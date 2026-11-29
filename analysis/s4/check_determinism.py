"""Re-run the section 4 pipeline and confirm every output is byte-identical.
Run: .venv/bin/python analysis/s4/check_determinism.py
"""
import hashlib
import pathlib
import runpy
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))


def snapshot() -> dict:
    files = sorted(ROOT.glob("charts/s4-*.json")) + sorted(HERE.glob("results/*.json")) + [ROOT / "content" / "s4.md", HERE / "takeaways.md", HERE / "page_draft.md"]
    return {str(f.relative_to(ROOT)): hashlib.sha256(f.read_bytes()).hexdigest() for f in files if f.exists()}


before = snapshot()
runpy.run_path(str(HERE / "run_all.py"), run_name="__main__")
after = snapshot()
changed = [f for f in after if before.get(f) != after[f]]
missing = [f for f in before if f not in after]
if changed or missing:
    print("NOT DETERMINISTIC. Changed:", changed, "Missing:", missing)
    sys.exit(1)
print(f"DETERMINISTIC: {len(after)} outputs identical after a full re-run.")
