"""Print the character length of note and takeaway for every s9 chart (and any chart ids given on the command line).
Usage: .venv/bin/python reviews/fix/scratch/F-20261129-5/text_lengths.py [chart-id ...]
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
CHARTS = ROOT / "charts"


def main() -> None:
    ids = sys.argv[1:]
    paths = [CHARTS / f"{i}.json" for i in ids] if ids else sorted(CHARTS.glob("s9-*.json"))
    for p in paths:
        ch = json.loads(p.read_text(encoding="utf-8"))
        note, take = ch.get("note", ""), ch.get("takeaway", "")
        flag_n = " OVER 1500" if len(note) > 1500 else ""
        flag_t = " OVER 600" if len(take) > 600 else ""
        print(f"{p.stem:24s} note {len(note):5d}{flag_n:10s} takeaway {len(take):4d}{flag_t}")


if __name__ == "__main__":
    main()
