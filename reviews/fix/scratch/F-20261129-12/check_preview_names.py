"""Apply test_g19_modes.py's new chart-text check (OFFICIAL_NAMES, read from the test's source) to the preview of the
old 'rejected' build and to the real charts, to show it catches the old bloc-members note and passes the final build.

Usage: .venv/bin/python reviews/fix/scratch/F-20261129-12/check_preview_names.py
"""
import ast
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parent
src = (ROOT / "analysis" / "s7" / "test_g19_modes.py").read_text(encoding="utf-8")
names = next(ast.literal_eval(n.value) for n in ast.walk(ast.parse(src))
             if isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "OFFICIAL_NAMES" for t in n.targets))
for label, folder in (("old rejected preview", HERE / "preview_rejected" / "charts"), ("real charts", ROOT / "charts")):
    hits = {}
    for f in sorted(folder.glob("s7-*.json")):
        ch = json.loads(f.read_text(encoding="utf-8"))
        text = json.dumps({k: v for k, v in ch.items() if k != "sources"}, ensure_ascii=False)
        found = sorted(n for n in names if n in text)
        if found:
            hits[f.stem] = found
    print(f"{label}: {hits or 'no chart text names an official text'}")
