"""F-20261125-17 scratch: sha256 of every section 4 output, written to a JSON file and compared with earlier records.

Outputs covered: charts/s4-*.json, analysis/s4/results/*.json, analysis/s4/takeaways.md,
analysis/s4/page_draft.md, content/s4.md. The combined hash is sha256 over "path NUL sha256 newline" lines.

Usage: .venv/bin/python reviews/fix/scratch/F-20261125-17/hash_s4.py <out.json> [<earlier.json> ...]
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
files = (
    sorted(ROOT.glob("charts/s4-*.json"))
    + sorted(ROOT.glob("analysis/s4/results/*.json"))
    + [ROOT / "analysis" / "s4" / "takeaways.md", ROOT / "analysis" / "s4" / "page_draft.md", ROOT / "content" / "s4.md"]
)
h = {str(f.relative_to(ROOT)): hashlib.sha256(f.read_bytes()).hexdigest() for f in files if f.exists()}
combined = hashlib.sha256("".join(f"{k}\0{v}\n" for k, v in sorted(h.items())).encode()).hexdigest()
out = pathlib.Path(sys.argv[1])
out.write_text(json.dumps({"combined": combined, "files": h}, indent=1) + "\n", encoding="utf-8")
print(len(h), "files, combined sha256", combined, "->", out.name)
for other in sys.argv[2:]:
    o = json.loads(pathlib.Path(other).read_text(encoding="utf-8"))
    diff = sorted(k for k in set(h) | set(o["files"]) if h.get(k) != o["files"].get(k))
    print("  vs", pathlib.Path(other).name + ":", "identical" if not diff else f"DIFFER in {len(diff)} file(s): {diff}")
