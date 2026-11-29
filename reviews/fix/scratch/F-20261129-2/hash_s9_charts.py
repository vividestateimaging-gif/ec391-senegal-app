"""Hash every charts/s9-*.json (whole file, and the data block alone) so a later run can prove that only text moved.
Usage: .venv/bin/python reviews/fix/scratch/F-20261129-2/hash_s9_charts.py <label>
Writes reviews/fix/scratch/F-20261129-2/hashes_<label>.json and prints a one-line summary.
"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
OUT_DIR = pathlib.Path(__file__).resolve().parent
label = sys.argv[1] if len(sys.argv) > 1 else "now"

out = {}
for p in sorted((ROOT / "charts").glob("s9-*.json")):
    raw = p.read_bytes()
    chart = json.loads(raw.decode("utf-8"))
    data_blob = json.dumps(chart.get("data"), sort_keys=True, ensure_ascii=False).encode("utf-8")
    text_fields = {k: chart.get(k) for k in ("title", "subtitle", "note", "takeaway", "x_label", "y_label", "units")}
    other = {k: v for k, v in chart.items() if k not in ("data", "title", "subtitle", "note", "takeaway", "x_label", "y_label", "units")}
    out[p.name] = {
        "file_sha256": hashlib.sha256(raw).hexdigest(),
        "data_sha256": hashlib.sha256(data_blob).hexdigest(),
        "other_fields_sha256": hashlib.sha256(json.dumps(other, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest(),
        "text_sha256": hashlib.sha256(json.dumps(text_fields, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest(),
        "bytes": len(raw),
    }

target = OUT_DIR / f"hashes_{label}.json"
target.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"hashed {len(out)} s9 chart files -> {target.relative_to(ROOT)}")
