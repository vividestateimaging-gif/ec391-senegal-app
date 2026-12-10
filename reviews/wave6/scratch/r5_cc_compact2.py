"""r5_cc_compact2.py (T6.3-T5.2 run 3): compact the chart text dumps for sections 1, 7 and 9
to ID, TITLE, SUBTITLE, RANK, NOTE, TAKEAWAY and SOURCE lines (plus table rows for the s1 and s7 tables),
so the written claims can be re-read without the series data. Read-only on charts/.
Run from the repo root: .venv/bin/python reviews/wave6/scratch/r5_cc_compact2.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
KEEP = ("ID: ", "TITLE: ", "SUBTITLE: ", "RANK: ", "NOTE: ", "TAKEAWAY: ", "SOURCE", "=====")
TABLES = ("s1-facts-table", "s1-timeline-events", "s7-agreements", "s7-bloc-members", "s7-integration-stages",
          "s7-sez-regime", "s7-ntm-list", "s7-trade-remedies", "s9-watch-table", "s9-quick-metrics")
for sec in ("1", "7", "9"):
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
            elif line.startswith("  ROW:") and cur_id in TABLES:
                out.append(line.rstrip("\n")[:600])
    with open(dst, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print(sec, len(out), "lines", os.path.getsize(dst), "bytes")
