"""Section 4 verification pass and number check. Read-only.

Structural checks (T2.5 round 2): every charts/s4-*.json against charts/SCHEMA.md and the T2.5 task text
(formula in the note, six heatmap frames with zmid 1, iso3 on every series, sources with url and
retrieved date, no em dashes or semicolons in site text), then content/s4.md placements and
analysis/s4/takeaways.md chart ids.

Number check for s4-fuel-share (added in the fix round after the final number check found zero fuel
shares drawn as gaps): every point is re-derived a second way, straight from data/clean and config/,
without common.py or rca.py. A country-year with exports but no HS 27 row must be drawn as 0.0 (the
economy exported goods but no fuels). A country-year with no export row at all must be a gap (null).
Every other point must equal the share rounded to one decimal. The note must name the count of zero
points and say what a gap means, and analysis/s4/results/rca.json must list the same zero points.
Section 4 has no check_numbers.py, so the check lives here, in fuel_share_problems().

Prints a report and exits 1 if a check fails. Writes nothing.

Run: .venv/bin/python analysis/s4/verify_outputs.py
"""
import csv
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHARTS = sorted(glob.glob(os.path.join(ROOT, "charts", "s4-*.json")))
REQUIRED = ["id", "section", "title", "type", "units", "data", "sources", "note",
            "takeaway", "rubric_rows", "script"]
AXIS_FREE = {"table", "radar", "treemap"}
BAD_CHARS = {"—": "em dash", "–": "en dash", ";": "semicolon"}
HEATMAP_YEARS = ["2003", "2008", "2013", "2018", "2023", "2024"]

# s4-fuel-share number check
FUEL_CHART = "s4-fuel-share"
FUEL_HS2 = "27"
START_YEAR = 2003  # G1.5: Senegal's BACI series start in 2003
GAP_SENTENCE = "A gap means the economy has no exports in BACI that year."
ZERO_COUNT = re.compile(r"\((\d+) points among the countries in the switcher had no fuel exports at all\)")

problems = []
infos = []
ids = []


def flag(msg):
    problems.append(msg)


def info(msg):
    infos.append(msg)


def economy_names():
    """Names that mark a series as a country or aggregate series (regions.csv, peers.json).
    regions.csv is read with the csv module, which does no NA parsing (Namibia's iso2 is 'NA')."""
    names = set()
    with open(os.path.join(ROOT, "data", "clean", "regions.csv"), newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            names.add(row["country"])
    with open(os.path.join(ROOT, "config", "peers.json"), encoding="utf-8") as f:
        peers = json.load(f)
    agg = peers.get("regional_aggregate", {})
    if agg.get("name"):
        names.add(agg["name"])
    for v in (peers.get("countries") or {}).values():
        if isinstance(v, dict) and v.get("name"):
            names.add(v["name"])
    return names


ECONOMY_NAMES = economy_names()


def is_country_series(name):
    """True when the series name is, or starts with, a known economy or aggregate name
    (for example 'Sub-Saharan Africa (45 economies combined)')."""
    name = name or ""
    return any(name == n or name.startswith(n + " (") for n in ECONOMY_NAMES)


def check_text(cid, label, value):
    for ch, name in BAD_CHARS.items():
        if ch in (value or ""):
            flag(f"{cid}: {name} in {label}: {value[:70]!r}")


def fuel_share_problems(chart, results):
    """Second-way check of s4-fuel-share. Returns (problems, infos), both lists of strings.

    `chart` is the parsed chart file and `results` the parsed analysis/s4/results/rca.json, passed in so a
    test can hand in mutated copies. Everything else is read here from config/peers.json,
    data/clean/regions.csv, data/clean/trade_world_hs2.parquet (countries and the Sub-Saharan aggregate)
    and data/clean/trade_world_hs2_world_totals.csv (the World series). No code is shared with rca.py.
    A fuel share is HS 27 exports over all goods exports, in percent, 0 where the economy has no HS 27
    row (the clean file lists positive flows only, which is checked too).
    """
    probs, notes = [], []
    try:
        import pandas as pd
    except ImportError:
        return [f"{FUEL_CHART}: pandas is not available, so the zero and gap check did not run (use .venv/bin/python)"], notes

    with open(os.path.join(ROOT, "config", "peers.json"), encoding="utf-8") as f:
        peers = json.load(f)
    switcher = [peers["focus"]] + [c for c in peers["countries"] if c != peers["focus"]]
    ssf = peers["regional_aggregate"]["code"]
    with open(os.path.join(ROOT, "data", "clean", "regions.csv"), newline="", encoding="utf-8") as f:
        reg = [r for r in csv.DictReader(f) if r["is_aggregate"] == "0" and r["region"] != ""]
    economies = {r["iso3"] for r in reg}
    ssa = {r["iso3"] for r in reg if r["region_code"] == ssf}

    h2 = pd.read_parquet(os.path.join(ROOT, "data", "clean", "trade_world_hs2.parquet"))
    h2 = h2[(~h2["is_world_total"]) & (h2["year"] >= START_YEAR)].copy()
    h2["hs2"] = h2["hs2"].astype(str).str.zfill(2)
    n_nonpos = int((h2["export_value_kusd"] <= 0).sum())
    if n_nonpos:
        probs.append(f"{FUEL_CHART}: {n_nonpos} clean rows have export_value_kusd <= 0, so a missing HS 27 row is no longer the only way to a zero share")

    tot = h2.groupby(["exporter_iso3", "year"])["export_value_kusd"].sum()
    fuel = h2[h2["hs2"] == FUEL_HS2].groupby(["exporter_iso3", "year"])["export_value_kusd"].sum()
    share = 100 * fuel.reindex(tot.index).fillna(0.0) / tot
    share_d = {(c, int(y)): float(v) for (c, y), v in share.items()}

    ssa_h2 = h2[h2["exporter_iso3"].isin(ssa)]
    ssf_tot = ssa_h2.groupby("year")["export_value_kusd"].sum()
    ssf_fuel = ssa_h2[ssa_h2["hs2"] == FUEL_HS2].groupby("year")["export_value_kusd"].sum().reindex(ssf_tot.index).fillna(0.0)
    ssf_d = {int(y): float(v) for y, v in (100 * ssf_fuel / ssf_tot).items()}

    wt = pd.read_csv(os.path.join(ROOT, "data", "clean", "trade_world_hs2_world_totals.csv"), dtype={"hs2": str})
    wt = wt[wt["year"] >= START_YEAR]
    w_tot = wt.groupby("year")["export_value_kusd"].sum()
    w_fuel = wt[wt["hs2"].str.zfill(2) == FUEL_HS2].groupby("year")["export_value_kusd"].sum().reindex(w_tot.index).fillna(0.0)
    w_d = {int(y): float(v) for y, v in (100 * w_fuel / w_tot).items()}

    def expected(code, year):
        if code == "WLD":
            return round(w_d[year], 1) if year in w_d else None
        if code == ssf:
            return round(ssf_d[year], 1) if year in ssf_d else None
        return round(share_d[(code, year)], 1) if (code, year) in share_d else None

    series = {s.get("iso3"): dict(zip(s.get("x", []), s.get("y", []))) for s in chart.get("data", {}).get("series", [])}
    years = sorted({y for pts in series.values() for y in pts})

    # (a) every point equals the re-derived share, null only where the economy has no export row
    n_points = 0
    for code, pts in series.items():
        for y, v in pts.items():
            n_points += 1
            e = expected(code, y)
            if v != e:
                probs.append(f"{FUEL_CHART}: {code} {y} is {v!r}, re-derived from data/clean {e!r}")

    # (b) switcher country-years with exports but no fuels are 0.0, country-years with no exports are null
    zero_pts = sorted((c, y) for (c, y), v in share_d.items() if c in switcher and v == 0)
    gaps = sorted((c, y) for c in switcher for y in years if (c, y) not in share_d)
    for c, y in zero_pts:
        v = series.get(c, {}).get(y, "no point")
        if v != 0.0 or v is None or isinstance(v, bool):
            probs.append(f"{FUEL_CHART}: {c} {y} has exports but no fuels in data/clean and is drawn as {v!r}, not 0.0")
    nulls = sorted((c, y) for c, pts in series.items() for y, v in pts.items() if v is None)
    if nulls != gaps:
        probs.append(f"{FUEL_CHART}: gaps drawn {nulls} are not the switcher country-years with no exports {gaps}")

    # (c) the note says how many zero points there are, and what a gap means
    note = chart.get("note", "") or ""
    m = ZERO_COUNT.search(note)
    if not m:
        probs.append(f"{FUEL_CHART}: note does not say how many switcher points had no fuel exports at all")
    elif int(m.group(1)) != len(zero_pts):
        probs.append(f"{FUEL_CHART}: note says {m.group(1)} zero-fuel points, data/clean gives {len(zero_pts)}")
    if GAP_SENTENCE not in note:
        probs.append(f"{FUEL_CHART}: note lacks the sentence {GAP_SENTENCE!r}")

    # (d) results/rca.json lists the same zero points (write_text.py and the console summary read it)
    res_pts = sorted((str(c), int(y)) for c, y in (results.get("fuel", {}) or {}).get("zero_fuel_points", []))
    if res_pts != zero_pts:
        probs.append(f"{FUEL_CHART}: results/rca.json zero_fuel_points {res_pts} differ from data/clean {zero_pts}")

    # (e) context for the ranks in endowments.py: economies with exports but no fuels in the newest year enter
    # the fuel-share rank and the medians with a share of 0 (a real value, not missing data)
    latest = max(years) if years else None
    if latest is not None:
        zero_econ = sorted(c for (c, y), v in share_d.items() if y == latest and v == 0 and c in economies)
        n_econ = sum(1 for (c, y) in share_d if y == latest and c in economies)
        notes.append(f"{FUEL_CHART}: in {latest}, {len(zero_econ)} of the {n_econ} World Bank economies with exports had no HS 27 exports {zero_econ} (ranked with a 0% share)")
    notes.append(f"{FUEL_CHART}: {n_points} points re-derived from data/clean, {len(zero_pts)} zero-fuel points {zero_pts}, {len(gaps)} gaps {gaps}")
    return probs, notes


def main():
    for path in CHARTS:
        with open(path) as f:
            c = json.load(f)
        cid = os.path.basename(path)[:-5]
        ids.append(cid)
        print("=" * 78)
        print(cid, "|", c.get("type"), "|", c.get("title"))
        for k in REQUIRED:
            if k not in c:
                flag(f"{cid}: missing required field {k}")
        if c.get("id") != cid:
            flag(f"{cid}: id field {c.get('id')!r} differs from file name")
        if c.get("type") not in AXIS_FREE:
            for k in ("x_label", "y_label"):
                if not c.get(k):
                    flag(f"{cid}: missing {k}")
            print("  x_label:", c.get("x_label"), "| y_label:", c.get("y_label"))
        print("  units:", c.get("units"), "| rubric_rows:", c.get("rubric_rows"),
              "| script:", c.get("script"))
        if not os.path.exists(os.path.join(ROOT, c.get("script", "") or "missing")):
            flag(f"{cid}: script path {c.get('script')!r} does not exist")
        for s in c.get("sources", []):
            for k in ("name", "url", "retrieved"):
                if not s.get(k):
                    flag(f"{cid}: source missing {k}: {s}")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s.get("retrieved", "")):
                flag(f"{cid}: retrieved not YYYY-MM-DD: {s.get('retrieved')!r}")
            print("  source:", s.get("name"), "|", s.get("url"), "|", s.get("retrieved"))
        print("  takeaway:", c.get("takeaway"))
        print("  note:", c.get("note"))
        for k in ("title", "subtitle", "takeaway", "note", "x_label", "y_label", "units"):
            check_text(cid, k, c.get(k) or "")
        for opt in ("pending_clearance", "peer_switcher", "year_slider", "rank", "subtitle"):
            if opt in c:
                print(f"  {opt}:", c[opt])
        d = c.get("data", {})
        if "series" in d:
            for s in d["series"]:
                xs = s.get("x", [])
                print(f"  series: {s.get('name')!r} iso3={s.get('iso3')!r} n={len(xs)} "
                      f"x=[{xs[0] if xs else None} .. {xs[-1] if xs else None}]")
                if "iso3" not in s or not s.get("iso3"):
                    # The rule is "every country series carries its iso3". Non-country series
                    # (one country's product groups, or with vs without fuels) are keyed by
                    # name in the app (app/src/lib/peers.ts seriesKey), by design.
                    if is_country_series(s.get("name")):
                        flag(f"{cid}: country series {s.get('name')!r} has no iso3")
                    else:
                        info(f"{cid}: non-country series {s.get('name')!r} has no iso3 (keyed by name in the app, by design)")
                elif is_country_series(s.get("name")) is False and not re.fullmatch(r"[A-Z]{3}", str(s.get("iso3"))):
                    flag(f"{cid}: series {s.get('name')!r} has a malformed iso3 {s.get('iso3')!r}")
                if len(xs) != len(s.get("y", [])):
                    flag(f"{cid}: series {s.get('name')!r} x and y lengths differ")
                check_text(cid, f"series name {s.get('name')!r}", s.get("name") or "")
                for lab in s.get("label", []) or []:
                    check_text(cid, "scatter label", str(lab))
        if c.get("type") == "heatmap":
            print("  x:", d.get("x"))
            print("  y:", d.get("y"))
            frames = d.get("frames", {})
            print("  zmid:", d.get("zmid"), "| frames:", sorted(frames.keys()))
            zs = [d.get("z")] + list(frames.values())
            for z in zs:
                if len(z) != len(d["y"]) or any(len(r) != len(d["x"]) for r in z):
                    flag(f"{cid}: z shape does not match x and y")
            flat = [v for z in zs for r in z for v in r if v is not None]
            print("  z range across frames:", min(flat), "to", max(flat))
            if sorted(frames.keys()) != HEATMAP_YEARS:
                flag(f"{cid}: frames {sorted(frames.keys())} are not {HEATMAP_YEARS}")
            if d.get("zmid") != 1:
                flag(f"{cid}: zmid is {d.get('zmid')!r}, not 1")
            if frames and d.get("z") != frames[HEATMAP_YEARS[-1]]:
                print("  (z differs from the last frame)")
            for lab in d.get("y", []):
                check_text(cid, "heatmap y label", str(lab))
        if c.get("type") == "table":
            print("  columns:", d.get("columns"))
            for r in d.get("rows", []):
                print("   ", r)
                if len(r) != len(d.get("columns", [])):
                    flag(f"{cid}: row length differs from columns: {r}")
                for cell in r:
                    if isinstance(cell, str):
                        check_text(cid, "table cell", cell)

    # content/s4.md
    content_path = os.path.join(ROOT, "content", "s4.md")
    with open(content_path) as f:
        text = f.read()
    placed = re.findall(r"^\[\[chart:([^\]]+)\]\]\s*$", text, flags=re.M)
    print("=" * 78)
    print("content/s4.md places", len(placed), "charts:", placed)
    for cid in ids:
        if cid not in placed:
            flag(f"content/s4.md: chart {cid} is not placed")
    for p in placed:
        if p not in ids:
            flag(f"content/s4.md: places unknown chart {p}")
    if len(placed) != len(set(placed)):
        flag("content/s4.md: a chart is placed twice")
    for i, line in enumerate(text.splitlines(), 1):
        for ch, name in BAD_CHARS.items():
            if ch in line:
                flag(f"content/s4.md line {i}: {name}: {line.strip()[:70]!r}")
        for m in re.finditer(r"\[\[chart:[^\]]+\]\]", line):
            if line.strip() != m.group(0):
                flag(f"content/s4.md line {i}: placement not on its own line")

    # analysis/s4/takeaways.md
    tk_path = os.path.join(ROOT, "analysis", "s4", "takeaways.md")
    with open(tk_path) as f:
        tk = f.read()
    for i, line in enumerate(tk.splitlines(), 1):
        for ch, name in BAD_CHARS.items():
            if ch in line:
                flag(f"takeaways.md line {i}: {name}: {line.strip()[:70]!r}")
    for cid in sorted(set(re.findall(r"s4-[a-z0-9-]+", tk))):
        if cid not in ids:
            flag(f"takeaways.md cites a chart that does not exist: {cid}")
    rows_in_tk = re.findall(r"^\| (4\.\d) ", tk, flags=re.M)
    print("takeaways.md rows:", rows_in_tk)
    for row in ["4.1", "4.2", "4.3", "4.4", "4.5"]:
        if row not in rows_in_tk:
            flag(f"takeaways.md: row {row} missing")

    # which charts cover which rubric rows
    cover = {}
    for path in CHARTS:
        with open(path) as f:
            c = json.load(f)
        for r in c.get("rubric_rows", []):
            cover.setdefault(r, []).append(c["id"])
    print("rubric_rows covered by charts:", json.dumps(cover, indent=1))

    # s4-fuel-share number check: zeros and gaps re-derived from data/clean
    print("=" * 78)
    fuel_path = os.path.join(ROOT, "charts", f"{FUEL_CHART}.json")
    results_path = os.path.join(ROOT, "analysis", "s4", "results", "rca.json")
    if not os.path.exists(fuel_path) or not os.path.exists(results_path):
        flag(f"{FUEL_CHART}: chart file or analysis/s4/results/rca.json is missing, zero and gap check did not run")
    else:
        with open(fuel_path, encoding="utf-8") as f:
            fuel_chart = json.load(f)
        with open(results_path, encoding="utf-8") as f:
            rca_results = json.load(f)
        fp, fi = fuel_share_problems(fuel_chart, rca_results)
        for msg in fp:
            flag(msg)
        for msg in fi:
            info(msg)
        print(f"{FUEL_CHART} zero and gap check:", "passed" if not fp else f"{len(fp)} problem(s)")

    print("=" * 78)
    if infos:
        print("INFO (%d):" % len(infos))
        for m in infos:
            print(" -", m)
    if problems:
        print("PROBLEMS (%d):" % len(problems))
        for p in problems:
            print(" -", p)
        return 1
    print("All structural checks passed for", len(ids), "chart files, and the s4-fuel-share zero and gap check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
