"""r5_extract.py: dump every chart's text fields and source hosts for the T6.3-T5.2 claim check.

Writes reviews/wave6/scratch/r5_charts_<section>.txt (one per section) and r5_hosts.txt.
Read-only on charts/. Run from the repo root with .venv/bin/python.
"""
import json
import os
import re
import sys
from urllib.parse import urlparse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
CHARTS = os.path.join(ROOT, "charts")
OUT = os.path.dirname(os.path.abspath(__file__))

APPROVED_HOST_SUFFIXES = [
    "worldbank.org", "transparency.org", "transparencycdn.org", "undp.org",
    "imf.org", "oecd.org", "unctad.org", "wto.org", "designoftradeagreements.org",
    "comtrade.un.org", "comtradeapi.un.org", "un.org", "cepii.fr", "oec.world", "rug.nl",
    "dataverse.nl", "wiod.org", "worldmrio.com", "fdimarkets.com", "ansd.sn", "bceao.int",
]
EXCEPTION_HOSTS = ["congress.gov", "govinfo.gov", "au.int", "au-afcfta.org", "faolex.fao.org"]
DISCLAIMER = "(official text, outside the course's approved source list)"


def host_ok(host):
    return any(host == s or host.endswith("." + s) for s in APPROVED_HOST_SUFFIXES)


def host_exception(host):
    return any(host == s or host.endswith("." + s) for s in EXCEPTION_HOSTS)


def scan_punct(text):
    issues = []
    if "—" in text:
        issues.append("EM DASH")
    if "–" in text:
        issues.append("EN DASH")
    if ";" in text:
        issues.append("SEMICOLON")
    return issues


def main():
    files = sorted(f for f in os.listdir(CHARTS) if f.endswith(".json"))
    by_section = {}
    host_lines = []
    punct_lines = []
    pending_lines = []
    for fn in files:
        path = os.path.join(CHARTS, fn)
        with open(path, encoding="utf-8") as fh:
            ch = json.load(fh)
        sec = str(ch.get("section", "?"))
        by_section.setdefault(sec, []).append(ch)
        # pending clearance leftovers
        raw = json.dumps(ch, ensure_ascii=False)
        if "pending_clearance" in ch or "pending clearance" in raw.lower() or "waiting for the professor" in raw.lower():
            pending_lines.append(f"{fn}: pending-clearance wording or field present")
        # hosts
        marked_any = False
        for s in ch.get("sources", []):
            url = s.get("url", "")
            host = urlparse(url).netloc.lower()
            marked = s.get("outside_approved_list", False)
            if marked:
                marked_any = True
            if host_exception(host):
                status = "EXCEPTION_HOST" + ("" if marked else " UNMARKED")
            elif host_ok(host):
                status = "ok"
            else:
                status = "NOT_APPROVED"
            if status != "ok":
                host_lines.append(f"{fn}\t{status}\t{host}\t{s.get('name','')}")
        has_disc_note = DISCLAIMER in ch.get("note", "")
        if marked_any or has_disc_note:
            host_lines.append(f"{fn}\tDISCLAIMER_IN_NOTE={has_disc_note}\tMARKED_SOURCE={marked_any}")
        # punctuation
        text_fields = {"title": ch.get("title", ""), "subtitle": ch.get("subtitle", ""),
                       "note": ch.get("note", ""), "takeaway": ch.get("takeaway", ""),
                       "x_label": ch.get("x_label", ""), "y_label": ch.get("y_label", "")}
        data = ch.get("data", {})
        if ch.get("type") == "table":
            for i, row in enumerate(data.get("rows", [])):
                text_fields[f"row{i}"] = " | ".join(str(c) for c in row)
            text_fields["columns"] = " | ".join(str(c) for c in data.get("columns", []))
        for k, v in text_fields.items():
            iss = scan_punct(str(v))
            if iss:
                punct_lines.append(f"{fn}\t{k}\t{','.join(iss)}")

    for sec, charts in by_section.items():
        out = os.path.join(OUT, f"r5_charts_s{sec}.txt")
        with open(out, "w", encoding="utf-8") as fh:
            for ch in charts:
                fh.write("=" * 100 + "\n")
                fh.write(f"ID: {ch['id']}   TYPE: {ch.get('type')}   RUBRIC: {ch.get('rubric_rows')}\n")
                fh.write(f"TITLE: {ch.get('title')}\n")
                if ch.get("subtitle"):
                    fh.write(f"SUBTITLE: {ch.get('subtitle')}\n")
                fh.write(f"X: {ch.get('x_label','')}   Y: {ch.get('y_label','')}   UNITS: {ch.get('units')}\n")
                if ch.get("rank"):
                    fh.write(f"RANK: {json.dumps(ch['rank'])}\n")
                fh.write("SOURCES:\n")
                for s in ch.get("sources", []):
                    flag = " [OUTSIDE_APPROVED_LIST]" if s.get("outside_approved_list") else ""
                    fh.write(f"  - {s.get('name')} <{s.get('url')}> ({s.get('retrieved')}){flag}\n")
                fh.write(f"NOTE: {ch.get('note')}\n")
                fh.write(f"TAKEAWAY: {ch.get('takeaway')}\n")
                data = ch.get("data", {})
                if ch.get("type") == "table":
                    fh.write(f"COLUMNS: {data.get('columns')}\n")
                    for row in data.get("rows", []):
                        fh.write(f"  ROW: {json.dumps(row, ensure_ascii=False)}\n")
                else:
                    series = data.get("series")
                    if series:
                        names = [f"{s.get('name')}({s.get('iso3','')})" for s in series]
                        fh.write(f"SERIES: {names}\n")
                        # print x range and last y value for a quick numeric check
                        for s in series[:12]:
                            xs = s.get("x", [])
                            ys = s.get("y", [])
                            if xs and ys:
                                fh.write(f"    {s.get('name')}: x {xs[0]}..{xs[-1]} n={len(xs)} first_y={ys[0]} last_y={ys[-1]}\n")
                    if data.get("axes"):
                        fh.write(f"AXES: {data.get('axes')}\n")
                        for s in data.get("series", []):
                            fh.write(f"    {s.get('name')}: {s.get('values')}\n")
                    if data.get("labels") and ch.get("type") == "treemap":
                        fh.write(f"TREEMAP labels(n={len(data['labels'])}): {data['labels'][:40]}\n")
                    if ch.get("type") == "heatmap":
                        fh.write(f"HEATMAP x={data.get('x')} y={data.get('y')}\n")
                fh.write("\n")
    with open(os.path.join(OUT, "r5_hosts.txt"), "w", encoding="utf-8") as fh:
        fh.write("# Source hosts not on the approved list, exception hosts, and disclaimer status\n")
        fh.write("\n".join(host_lines) + "\n")
        fh.write("\n# Punctuation (em/en dash, semicolon) in chart text fields\n")
        fh.write("\n".join(punct_lines) + "\n")
        fh.write("\n# Pending-clearance leftovers\n")
        fh.write("\n".join(pending_lines) + "\n")
    print("sections:", {k: len(v) for k, v in by_section.items()})
    print("host issues:", len(host_lines), "punct issues:", len(punct_lines), "pending:", len(pending_lines))


if __name__ == "__main__":
    main()
