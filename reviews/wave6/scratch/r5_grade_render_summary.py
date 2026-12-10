"""Summarise r5_render_audit.json (written by r5_shots.mjs) for the grader:
per page, what rendered, which figures lack axis titles / takeaway / rank, errors,
From class boxes, overflow at phone width, suspicious text. Writes r5_grade_render_summary.txt."""
import json
import os

ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
SRC = os.path.join(ROOT, "reviews/wave6/scratch/r5_render_audit.json")
OUT = os.path.join(ROOT, "reviews/wave6/scratch/r5_grade_render_summary.txt")
NO_AXES = {"table", "radar", "treemap"}


def main():
    with open(SRC) as fh:
        rep = json.load(fh)
    lines = [f"base: {rep['base']}  when: {rep['when']}", ""]
    for key, page in rep["pages"].items():
        lap = page.get("laptop", {})
        ph = page.get("phone", {})
        ao = lap.get("auditOpen") or {}
        ac = lap.get("auditClosed") or {}
        pa = ph.get("audit") or {}
        lines.append(f"=== {key} ({page['route']}) ===")
        if lap.get("error"):
            lines.append(f"  LAPTOP ERROR: {lap['error']}")
        if ph.get("error"):
            lines.append(f"  PHONE ERROR: {ph['error']}")
        lines.append(f"  title: {ao.get('title')}  h1: {ao.get('h1')}")
        lines.append(f"  lead: {ao.get('lead')}")
        lines.append(f"  docHeight laptop: {ao.get('docHeight')}  phone: {pa.get('docHeight')}  overflow px laptop/phone: {ao.get('horizontalOverflowPx')}/{pa.get('horizontalOverflowPx')}")
        lines.append(f"  waits: {lap.get('waits')}  phone wait: {ph.get('wait')}")
        lines.append(f"  h2 headings ({len(ao.get('headings', []))}): {ao.get('headings')}")
        lines.append(f"  toc: {ao.get('toc')}")
        fc = ao.get("fromClass", [])
        lines.append(f"  From class boxes: {len(fc)} -> {[ (f['title'], f['items'], f['shown'], f['more']) for f in fc ]}")
        lines.append(f"  text folds: {ao.get('textFolds')}  chart folds: {ao.get('chartFolds')}  chart errors: {ao.get('chartErrors')}  placeholders: {ao.get('placeholders')}")
        lines.append(f"  suspicious text: {ao.get('suspiciousText')}")
        figs = ao.get("figures", [])
        lines.append(f"  figures (folds open): {len(figs)}  closed-state figures: {len(ac.get('figures', []))}")
        states = {}
        for f in figs:
            states[f.get("state")] = states.get(f.get("state"), 0) + 1
        lines.append(f"  figure states: {states}")
        for f in figs:
            flags = []
            if f.get("state") not in ("ready", "done", None) and f.get("state") != "ready":
                flags.append(f"state={f.get('state')}")
            if f.get("error"):
                flags.append(f"ERROR: {f['error'][:120]}")
            if f.get("type") not in NO_AXES:
                if not f.get("xTitle"):
                    flags.append("no x axis title rendered")
                if not f.get("yTitle"):
                    flags.append("no y axis title rendered")
            if not f.get("takeaway"):
                flags.append("no takeaway rendered")
            if not f.get("title"):
                flags.append("no title")
            if f.get("type") == "table" and not f.get("tableRows"):
                flags.append("table with 0 rows")
            if f.get("type") not in NO_AXES and f.get("type") != "table" and not f.get("traces"):
                flags.append(f"0 traces drawn (plotState={f.get('plotState')})")
            if (f.get("height") or 0) < 120:
                flags.append(f"height {f.get('height')}px")
            if f.get("mock"):
                flags.append("MOCK")
            if flags:
                lines.append(f"    - {f['id']} [{f.get('type')}] {'(in fold)' if f.get('inFold') or f.get('inTextFold') else ''}: " + " | ".join(flags))
        with_rank = sum(1 for f in figs if f.get("rank"))
        lines.append(f"  figures with a rendered rank line: {with_rank} of {len(figs)}")
        lines.append(f"  console errors ({len(lap.get('consoleErrors', []))}): {lap.get('consoleErrors', [])[:8]}")
        lines.append(f"  failed requests ({len(lap.get('failedRequests', []))}): {lap.get('failedRequests', [])[:8]}")
        lines.append(f"  phone: figures {len(pa.get('figures', []))}, suspicious {pa.get('suspiciousText')}, chart shots {ph.get('chartShots')}")
        lines.append("")
    # Per-figure listing for the grader (title, axis titles, rank, takeaway lead)
    lines.append("=== every rendered figure (laptop, folds open) ===")
    for key, page in rep["pages"].items():
        for f in (page.get("laptop", {}).get("auditOpen") or {}).get("figures", []):
            lines.append(
                f"{key} | {f['id']} | {f.get('type')} | title='{f.get('title')}' | x='{f.get('xTitle')}' | y='{f.get('yTitle')}' | y2='{f.get('y2Title')}' | rank='{f.get('rank')}' | legend={f.get('legendItems')} traces={f.get('traces')} rows={f.get('tableRows')} | peer={f.get('peerSwitcher')} slider={f.get('yearSlider')} | h={f.get('height')} | fold={f.get('inFold') or f.get('inTextFold')} | brief='{(f.get('brief') or '')[:90]}' | noteLead='{(f.get('noteLead') or '')[:90]}'"
            )
    with open(OUT, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines[:200]))
    print(f"... full: {OUT}")


if __name__ == "__main__":
    main()
