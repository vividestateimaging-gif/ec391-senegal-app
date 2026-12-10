"""r5_cc_compact.py (T6.3-T5.2 run 2): compact the chart text dumps for sections 2, 3, 4, 5, 6 and gravity
to ID, TITLE, SUBTITLE, RANK, NOTE and TAKEAWAY lines only (plus table rows for s6-rank-exclusions),
so the written claims can be read without the series data. Read-only.
Run from the repo root: .venv/bin/python reviews/wave6/scratch/r5_cc_compact.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
KEEP = ("ID: ", "TITLE: ", "SUBTITLE: ", "RANK: ", "NOTE: ", "TAKEAWAY: ", "=====")
for sec in ("2", "3", "4", "5", "6", "gravity"):
    src = os.path.join(HERE, f"r5_charts_s{sec}.txt")
    dst = os.path.join(HERE, f"r5_cc_compact_s{sec}.txt")
    out = []
    cur_id = ""
    with open(src, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("ID: "):
                cur_id = line.split()[1]
            if line.startswith(KEEP):
                out.append(line.rstrip("\n"))
            elif line.startswith("  ROW:") and cur_id in ("s6-rank-exclusions", "s6-rank-table", "s5-rank-table", "s2-index-ranks"):
                out.append(line.rstrip("\n")[:400])
    with open(dst, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print(sec, len(out), "lines", os.path.getsize(dst), "bytes")
