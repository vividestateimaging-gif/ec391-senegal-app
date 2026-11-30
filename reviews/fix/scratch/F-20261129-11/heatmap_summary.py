"""Read-only: summarize charts/s4-rca-heatmap.json (shape of z, text, frames, text_frames, z_cap).

Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261129-11/heatmap_summary.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
c = json.loads((ROOT / "charts" / "s4-rca-heatmap.json").read_text(encoding="utf-8"))
d = c["data"]
print("type", c["type"], "year_slider", c.get("year_slider"), "peer_switcher", c.get("peer_switcher"))
print("data keys", sorted(d.keys()))
print("x", d["x"])
print("y", d["y"])
print("z shape", len(d["z"]), "x", len(d["z"][0]))
print("z_cap", d.get("z_cap"), "zmid", d.get("zmid"))
print("frames keys", sorted(d.get("frames", {}).keys()))
print("text_frames keys", sorted(d.get("text_frames", {}).keys()))
print("text shape", len(d["text"]), "x", len(d["text"][0]))
print("z row 0", d["z"][0])
print("text row 0", d["text"][0])
for k in sorted(d.get("text_frames", {})):
    tf = d["text_frames"][k]
    fr = d["frames"][k]
    capped = sum(1 for r in fr for v in r if v is not None and v >= d.get("z_cap", 1e9))
    nulls = sum(1 for r in tf for v in r if v is None)
    types = sorted({type(v).__name__ for r in tf for v in r})
    mx = max(v for r in tf for v in r if v is not None)
    print(f"frame {k}: capped cells {capped}, null text {nulls}, text types {types}, max {mx}")
# Is data.z equal to one of the frames?
for k, fr in d.get("frames", {}).items():
    if fr == d["z"]:
        print("data.z equals frame", k)
    if d["text_frames"][k] == d["text"]:
        print("data.text equals text_frames", k)
# Longest printed value per frame (as plain str)
for k in sorted(d.get("text_frames", {})):
    vals = [v for r in d["text_frames"][k] for v in r if v is not None]
    print(k, "longest repr", max((repr(v) for v in vals), key=len))
print("units", c["units"])
print("takeaway", c["takeaway"])
print("note", c["note"])
