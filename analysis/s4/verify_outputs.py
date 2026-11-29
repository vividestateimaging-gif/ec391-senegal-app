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

# s4-chapter-detail name check: the lead headings must carry the same names as section 3's product tables
DETAIL_CHART = "s4-chapter-detail"
S3_PRODUCT_TABLES = ("s3-top-exports", "s3-top-imports")
HEADING_CELL = re.compile(r"^HS (\d{4}) (.+)$")

# s4-labour-rca-lpi number check (the Heckscher-Ohlin labour test)
LABOUR_CHART = "s4-labour-rca-lpi"
LABOUR_NAME = re.compile(r"^(.+) \(LPI (\d{4}) rank (\d+) of (\d+)\)$")
LPI_SCORE_CODE = "LP.LPI.OVRL.XQ"
LPI_RANK_CODE = "LP.LPI.OVRL.RK"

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


def heading_name_problems(chart):
    """Names in s4-chapter-detail must equal section 3's for the same heading (fix F-20261126-12). Returns (problems, infos).

    Every "Leading 4-digit heading" cell reads "HS <code> <name>". The name must be the official HS 2002 heading name
    from data/clean/hs_names.csv shortened by analysis/s3/common.py short_heading_name, which is also what the s3 product
    tables print in their "Product" column, so the two are compared directly: where s3-top-exports or s3-top-imports has
    a row for the same code, the names must be identical. A code that no s3 table lists is checked against the clean
    file instead: its name must start with the first word of one of the official name's semicolon-separated parts
    (the rule keeps one part, the one covering the heading's largest six-digit line, and cuts qualifiers after the
    product words, so the kept part's first word survives: HS 2809 keeps its second part, "phosphoric acid"), and the
    chart must cite the UN Comtrade classification list among its sources.
    """
    probs, notes = [], []
    cols = chart.get("data", {}).get("columns", [])
    idx = next((i for i, c in enumerate(cols) if c.startswith("Leading 4-digit heading")), None)
    if idx is None:
        return [f"{DETAIL_CHART}: no 'Leading 4-digit heading' column"], notes
    s3_names = {}
    for cid in S3_PRODUCT_TABLES:
        path = os.path.join(ROOT, "charts", f"{cid}.json")
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            c3 = json.load(f)
        c3_cols = c3.get("data", {}).get("columns", [])
        code_i = next((i for i, c in enumerate(c3_cols) if c == "HS4 code"), None)
        name_i = next((i for i, c in enumerate(c3_cols) if c.startswith("Product")), None)
        if code_i is None or name_i is None:
            probs.append(f"{DETAIL_CHART}: {cid} has no 'HS4 code' or 'Product' column to compare names with")
            continue
        for r in c3.get("data", {}).get("rows", []):
            s3_names.setdefault(str(r[code_i]), (cid, str(r[name_i])))
    official = {}
    with open(os.path.join(ROOT, "data", "clean", "hs_names.csv"), newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["level"] == "4":
                official[row["code"]] = row["name"]
    if not any("UN Comtrade HS 2002 classification" in (s.get("name") or "") for s in chart.get("sources", [])):
        probs.append(f"{DETAIL_CHART}: sources do not cite the UN Comtrade HS 2002 classification list the heading names come from")
    n_shared = 0
    for r in chart.get("data", {}).get("rows", []):
        m = HEADING_CELL.match(str(r[idx]))
        if not m:
            probs.append(f"{DETAIL_CHART}: heading cell {r[idx]!r} is not 'HS <code> <name>'")
            continue
        code, name = m.group(1), m.group(2)
        if code not in official:
            probs.append(f"{DETAIL_CHART}: HS {code} is not a heading in data/clean/hs_names.csv")
            continue
        if code in s3_names:
            n_shared += 1
            cid, s3_name = s3_names[code]
            if name != s3_name:
                probs.append(f"{DETAIL_CHART}: HS {code} is named {name!r} here but {s3_name!r} in {cid}")
        parts = [p.strip() for p in official[code].split(";") if p.strip()]
        first_words = {p.split()[0].strip(",;:.()").lower() for p in parts}
        if not any(name.lower().startswith(w) for w in first_words):
            probs.append(f"{DETAIL_CHART}: HS {code} name {name!r} does not start like any part of the official name {official[code]!r}")
    notes.append(f"{DETAIL_CHART}: {n_shared} of {len(chart.get('data', {}).get('rows', []))} lead headings also appear in the s3 product tables with the same name, the rest match the official names in data/clean/hs_names.csv")
    return probs, notes


def labour_problems(chart, results):
    """Second-way check of s4-labour-rca-lpi. Returns (problems, infos).

    Every RCA bar is re-derived straight from data/clean/trade_world_hs2.parquet (country share of the chapter over
    the world row's share, the three chapters summed for the last group), rounded with the same rule as
    common.rca_round written out here, with no code shared with labour_test.py. The LPI rank in each series name
    must equal the official LPI rank (LP.LPI.OVRL.RK) for that edition in data/clean/gov_lpi.csv, and "of N" must be
    the number of economies scored in that edition. The axis must be log and no drawn bar may be 0 or negative.
    """
    probs, notes = [], []
    try:
        import pandas as pd
    except ImportError:
        return [f"{LABOUR_CHART}: pandas is not available, so the number check did not run (use .venv/bin/python)"], notes
    if chart.get("y_scale") != "log":
        probs.append(f"{LABOUR_CHART}: y_scale is {chart.get('y_scale')!r}, not 'log' (values span several orders of magnitude)")
    year = int(results["year"])
    chapters = [str(c).zfill(2) for c in results["chapters"]]

    h2 = pd.read_parquet(os.path.join(ROOT, "data", "clean", "trade_world_hs2.parquet"))
    h2 = h2[h2["year"] == year].copy()
    h2["hs2"] = h2["hs2"].astype(str).str.zfill(2)
    world = h2[h2["is_world_total"]].groupby("hs2")["export_value_kusd"].sum()
    w_tot = float(world.sum())
    ctry = h2[~h2["is_world_total"]]
    tot = ctry.groupby("exporter_iso3")["export_value_kusd"].sum()

    def rca_of(code, chs):
        x = float(ctry[(ctry["exporter_iso3"] == code) & ctry["hs2"].isin(chs)]["export_value_kusd"].sum())
        w = float(world.reindex(chs).fillna(0.0).sum())
        return (x / float(tot[code])) / (w / w_tot)

    def rounded(v):
        if v <= 0:
            return None  # a log axis cannot draw 0, so the bar is left out
        return float(f"{v:.3g}") if abs(v) < 0.1 else float(round(v, 2))

    lpi = pd.read_csv(os.path.join(ROOT, "data", "clean", "gov_lpi.csv"), keep_default_na=False, na_values=[""])
    scores = lpi[(lpi["indicator_code"] == LPI_SCORE_CODE) & lpi["value"].notna()]
    official = lpi[(lpi["indicator_code"] == LPI_RANK_CODE) & lpi["value"].notna()]

    n_points = 0
    for s in chart.get("data", {}).get("series", []):
        code, name, ys = s.get("iso3"), s.get("name") or "", s.get("y", [])
        if not code or code not in tot.index:
            probs.append(f"{LABOUR_CHART}: series {name!r} has no iso3 or the economy has no {year} exports in data/clean")
            continue
        m = LABOUR_NAME.match(name)
        if not m:
            if "not in LPI" not in name:
                probs.append(f"{LABOUR_CHART}: series name {name!r} carries no LPI rank 'of N'")
        else:
            ed, rank, n = int(m.group(2)), int(m.group(3)), int(m.group(4))
            off = official[(official["iso3"] == code) & (official["year"] == ed)]["value"]
            if off.empty or int(off.iloc[0]) != rank:
                probs.append(f"{LABOUR_CHART}: {code} LPI {ed} rank in the name is {rank}, official rank in data/clean is {None if off.empty else int(off.iloc[0])}")
            n_scored = int((scores["year"] == ed).sum())
            if n_scored != n:
                probs.append(f"{LABOUR_CHART}: {code} LPI {ed} 'of {n}' but {n_scored} economies are scored in data/clean")
        if len(ys) != len(chapters) + 1:
            probs.append(f"{LABOUR_CHART}: {code} has {len(ys)} bars, expected {len(chapters) + 1}")
            continue
        expected = [rounded(rca_of(code, [k])) for k in chapters] + [rounded(rca_of(code, chapters))]
        for lab, v, e in zip(s.get("x", []), ys, expected):
            n_points += 1
            if v != e:
                probs.append(f"{LABOUR_CHART}: {code} {lab!r} is {v!r}, re-derived from data/clean {e!r}")
            if v is not None and v <= 0:
                probs.append(f"{LABOUR_CHART}: {code} {lab!r} is {v!r}, which a log axis cannot draw")
    notes.append(f"{LABOUR_CHART}: {n_points} RCA bars re-derived from data/clean, LPI ranks checked against the official ranks in gov_lpi.csv")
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

    # s4-chapter-detail name check: lead heading names equal section 3's for the same heading
    detail_path = os.path.join(ROOT, "charts", f"{DETAIL_CHART}.json")
    if not os.path.exists(detail_path):
        flag(f"{DETAIL_CHART}: chart file is missing, heading name check did not run")
    else:
        with open(detail_path, encoding="utf-8") as f:
            detail_chart = json.load(f)
        dp, di = heading_name_problems(detail_chart)
        for msg in dp:
            flag(msg)
        for msg in di:
            info(msg)
        print(f"{DETAIL_CHART} heading name check:", "passed" if not dp else f"{len(dp)} problem(s)")

    # s4-labour-rca-lpi number check: RCA bars and LPI ranks re-derived from data/clean
    labour_path = os.path.join(ROOT, "charts", f"{LABOUR_CHART}.json")
    labour_results = os.path.join(ROOT, "analysis", "s4", "results", "labour_test.json")
    if not os.path.exists(labour_path) or not os.path.exists(labour_results):
        flag(f"{LABOUR_CHART}: chart file or analysis/s4/results/labour_test.json is missing, number check did not run")
    else:
        with open(labour_path, encoding="utf-8") as f:
            labour_chart = json.load(f)
        with open(labour_results, encoding="utf-8") as f:
            labour_res = json.load(f)
        lp, li = labour_problems(labour_chart, labour_res)
        for msg in lp:
            flag(msg)
        for msg in li:
            info(msg)
        print(f"{LABOUR_CHART} number check:", "passed" if not lp else f"{len(lp)} problem(s)")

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
    print("All structural checks passed for", len(ids), "chart files, and the s4-fuel-share and s4-labour-rca-lpi number checks and the s4-chapter-detail heading name check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
