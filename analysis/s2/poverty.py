"""Section 2.2: poverty at $3.00 and at $2.15 a day (separate charts, G1.6) and the Gini index.

G1.6 is final (DECISIONS.md C1, 8 Dec 2026): both lines stay, $3.00 as the main measure and $2.15 alongside, never in
one chart. The charts no longer carry pending_clearance, and each note states the choice in plain words.

Inputs: data/clean/macro_poverty.csv (WDI and the April 2025 WDI archive), data/clean/regions.csv,
config/peers.json. Survey names come from data/raw/wdi/footnotes_SI.POV.DDAY_focus4.json (listed in
data/MANIFEST.csv), because no clean file carries them yet (requested from data-puller). Only text
labels are read from it. Every year and value comes from the clean file.
Two saved provider pages back the notes and are cited in the sources (each has its own manifest row):
the World Bank's June 2025 factsheet that set $3.00 in place of $2.15 (s2-poverty-300) and the World
Bank Microdata Library page of Senegal's EHCVM survey (all three charts). The build stops if either
page stops saying what the notes say.
Writes: charts/s2-poverty-300.json, s2-poverty-215.json, s2-gini.json, analysis/s2/facts/poverty.json
Run: .venv/bin/python analysis/s2/poverty.py
"""
from __future__ import annotations

import calendar
import json
import re

import pandas as pd

import common as c

SCRIPT = "analysis/s2/poverty.py"
POV300, POV215, GINI = "SI.POV.DDAY", "SI.POV.DDAY_ARCHIVE_202504", "SI.POV.GINI"
HARMONIZED = "EHCVM"   # the harmonized WAEMU household survey (WDI footnotes)
LOOKBACK = 10          # cross-country ranks use each economy's latest survey in the last 10 years

pov = c.load("macro_poverty.csv")
NAMES = c.names()
F, SSF = c.FOCUS, c.SSA_CODE
FOCUS4 = c.peer_isos()
f = c.fmt
W = {code: c.wide(pov, code) for code in [POV300, POV215, GINI]}
LABEL = {code: pov.loc[pov["indicator_code"] == code, "indicator_name"].iloc[0] for code in W}
UNIT = {code: pov.loc[pov["indicator_code"] == code, "unit"].iloc[0] for code in W}
LINE = {code: re.search(r"at (\$[\d.]+ a day \(\d{4} PPP\))", LABEL[code]).group(1) for code in (POV300, POV215)}
ARCHIVE_SPAN = re.search(r"\((the line WDI used [^)]+)\)", LABEL[POV215]).group(1)
_av = re.search(r"ARCHIVE_(\d{4})(\d{2})$", POV215)
ARCHIVE_VERSION = f"{calendar.month_name[int(_av.group(2))]} {_av.group(1)}"
LATEST_DATA_YEAR = int(W[POV300].columns.max())
RECENT_FROM = LATEST_DATA_YEAR - LOOKBACK


FOOTNOTES = json.loads((c.RAW / "wdi" / "footnotes_SI.POV.DDAY_focus4.json").read_text(encoding="utf-8"))


def survey_names() -> dict[tuple[str, int], str]:
    out = {}
    for key, v in FOOTNOTES.items():
        iso, _, yr = key.split("~")
        m = re.search(r"Based on data from ([^.]+)\.", v["footnote"])
        out[(iso, int(yr.replace("YR", "")))] = m.group(1).strip()
    return out


SURVEY = survey_names()
# The Gini note says these figures are consumption-based: check it in the footnotes for every year shown.
for _key, _v in FOOTNOTES.items():
    _iso, _, _yr = _key.split("~")
    if int(_yr.replace("YR", "")) >= int(W[POV300].columns.min()) and "consumption data" not in _v["footnote"]:
        raise ValueError(f"{_key} is not consumption-based: {_v['footnote']}")

# The notes say $3.00 replaced $2.15 (2017 PPP) and call EHCVM the harmonized household survey of the WAEMU
# countries. Check both against the saved provider pages, using the line values from the clean labels.
_d300, _d215 = (LINE[k].split(" ")[0] for k in (POV300, POV215))
_ppp215 = re.search(r"\((\d{4}) PPP\)", LINE[POV215]).group(1)
c.page_says(c.POVERTY_LINE_PAGE, f"new international poverty line of {_d300} per person per day",
            f"which replaces the previous {_d215} poverty line based on {_ppp215} PPPs")
c.page_says(c.EHCVM_PAGE, f"Senegal {HARMONIZED}", "(WAEMU) Household Survey harmonization Project",
            "harmonized, regional standards")
SRC_LINE_PAGE, SRC_SURVEY_PAGE = c.page_source(c.POVERTY_LINE_PAGE), c.page_source(c.EHCVM_PAGE)


def survey_years(code: str, iso: str) -> list[int]:
    if iso not in W[code].index:
        return []
    return [int(y) for y, v in W[code].loc[iso].items() if pd.notna(v)]


def break_info(iso: str) -> dict | None:
    """Last survey before the switch to the harmonized survey, and the first one after it."""
    years = survey_years(POV300, iso)
    names = {y: SURVEY.get((iso, y)) for y in years}
    missing = [y for y, n in names.items() if n is None]
    if missing:
        raise ValueError(f"{iso}: no survey name for {missing}")
    post = [y for y in years if names[y] == HARMONIZED]
    pre = [y for y in years if names[y] != HARMONIZED]
    if not post or not pre:
        return None
    first_post, last_pre = min(post), max(pre)
    gap = first_post - 1
    if gap <= last_pre:
        raise ValueError(f"{iso}: no year between {last_pre} and {first_post} to break the line")
    return {"last_pre": last_pre, "last_pre_survey": names[last_pre], "first_post": first_post,
            "gap_year": gap, "surveys": {y: names[y] for y in years}}


BREAKS = {iso: break_info(iso) for iso in FOCUS4}


def survey_series(code: str, iso: str) -> dict | None:
    """Survey-year points with a null at the survey switch, so the line is broken there."""
    years = survey_years(code, iso)
    if not years:
        return None
    b = BREAKS.get(iso)
    if b and set(years) != set(survey_years(POV300, iso)):
        raise ValueError(f"{iso}: {code} survey years differ from {POV300}, labels would not apply")
    pts = {y: float(W[code].loc[iso, y]) for y in years}
    if b:
        pts[b["gap_year"]] = None
    xs = sorted(pts)
    return {"name": NAMES[iso], "iso3": iso, "x": xs, "y": [pts[x] for x in xs]}


def ssf_series(code: str) -> dict | None:
    if SSF not in W[code].index:
        return None
    row = W[code].loc[SSF].dropna()
    return {"name": f"{NAMES[SSF]} (World Bank regional estimate)", "iso3": SSF,
            "x": [int(y) for y in row.index], "y": [float(v) for v in row.values]}


def latest_recent(code: str) -> tuple[pd.Series, pd.Series]:
    """Each economy's latest survey value from RECENT_FROM on, and its year."""
    df = W[code]
    cols = [y for y in df.columns if y >= RECENT_FROM]
    sub = df[cols]
    last_year = sub.apply(lambda r: r.last_valid_index(), axis=1).dropna().astype(int)
    vals = pd.Series({iso: sub.loc[iso, y] for iso, y in last_year.items()})
    return vals, last_year


def caveat() -> str:
    """Survey-change sentence built from the footnote labels and the clean years."""
    b = BREAKS[F]
    others = [p for p in FOCUS4[1:] if BREAKS.get(p)]
    earlier = [f"{n} ({y})" for y, n in sorted(b["surveys"].items()) if n != HARMONIZED and y != b["last_pre"]]
    txt = (f"Survey change: Senegal's {b['last_pre']} figure comes from {b['last_pre_survey']} and its "
           f"{' and '.join(str(y) for y, n in sorted(b['surveys'].items()) if n == HARMONIZED)} figures from {HARMONIZED}, "
           f"the harmonized household survey of the WAEMU countries, so the change between {b['last_pre']} and {b['first_post']} "
           f"mixes real change with a change of survey. The line is broken there.")
    if others:
        txt += " " + " and ".join(f"{NAMES[p]} ({BREAKS[p]['last_pre_survey']} to {HARMONIZED})" for p in others)
        txt += f" switch in {BREAKS[others[0]]['first_post']} too" if len({BREAKS[p]['first_post'] for p in others}) == 1 else " switch too"
        txt += "."
    if earlier:
        txt += f" Senegal's earlier points also come from other surveys: {', '.join(earlier)}."
    return txt


facts: dict = {"recent_from": RECENT_FROM, "breaks": BREAKS, "lines": LINE, "archive_span": ARCHIVE_SPAN}


def poverty_chart(code: str, chart_id: str, main: bool) -> None:
    sen_years = survey_years(code, F)
    y_last = max(sen_years)
    v_last = float(W[code].loc[F, y_last])
    ssf_same = W[code].loc[SSF].get(y_last) if SSF in W[code].index else None
    ssf_same = None if ssf_same is None or pd.isna(ssf_same) else float(ssf_same)
    ssf_last_year = int(W[code].loc[SSF].dropna().index.max())
    b = BREAKS[F]
    v_pre, v_post = float(W[code].loc[F, b["last_pre"]]), float(W[code].loc[F, b["first_post"]])
    same = sorted(y for y, n in b["surveys"].items() if n == HARMONIZED)   # like-for-like survey years
    same_first, same_last = same[0], same[-1]
    v_same_first, v_same_last = float(W[code].loc[F, same_first]), float(W[code].loc[F, same_last])
    vals, yrs = latest_recent(code)
    rk = c.rank_of(vals, F, higher_is_better=False)
    peers_last = {p: {"year": max(survey_years(code, p)), "value": float(W[code].loc[p, max(survey_years(code, p))])}
                  for p in FOCUS4[1:] if survey_years(code, p)}
    facts[chart_id] = {"sen_last_year": y_last, "sen_last": v_last, "ssf_same_year": ssf_same, "ssf_last_year": ssf_last_year,
                       "pre": {"year": b["last_pre"], "value": v_pre}, "post": {"year": b["first_post"], "value": v_post},
                       "same_survey": {"from_year": same_first, "from": v_same_first, "to_year": same_last, "to": v_same_last},
                       "rank": rk, "peers_last": peers_last,
                       "sen_all": {y: float(W[code].loc[F, y]) for y in sen_years}}
    series = [s for s in (survey_series(code, i) for i in FOCUS4) if s] + [s for s in [ssf_series(code)] if s]
    if ssf_same is not None:
        compare = f"against {f(ssf_same)}% for {NAMES[SSF]} that year"
    else:
        compare = (f"against {f(float(W[code].loc[SSF, ssf_last_year]))}% for {NAMES[SSF]} in {ssf_last_year}, "
                   f"the latest regional estimate in this series")
    lead = (f"This is the current World Bank line, which replaced {LINE[POV215]}, shown as the main measure." if main else
            f"This is the line in the course guidelines. It is {ARCHIVE_SPAN}, so these values come from the "
            f"{ARCHIVE_VERSION} WDI archive and will not be revised.")
    # The final choice (DECISIONS.md C1), stated once per chart in plain words, with the other line's label.
    other = (f"The {LINE[POV215]} line, the one in the course guidelines, has its own chart." if main else
             f"The {LINE[POV300]} line, the World Bank's current one, has its own chart and is our main measure.")
    c.write_chart({
        "id": chart_id,
        "title": f"Share of people living on less than {LINE[code]}, survey years",
        "type": "line",
        "x_label": "Survey year",
        "y_label": f"Population below {LINE[code]}, %",
        "units": "percent of population",
        "data": {"series": series},
        "sources": ([c.wdi_source(POV300, f"poverty headcount at {LINE[POV300]}"), SRC_LINE_PAGE] if main
                    else [c.poverty_archive_source()])
                   + [c.poverty_footnotes_source(), SRC_SURVEY_PAGE, c.regions_source()],
        "note": (f"{lead} Points are household survey years, so the gaps between them are long. " + caveat() +
                 f" {NAMES[SSF]} is the World Bank regional estimate, which fills the years between surveys. "
                 f"Ranks (1 = least poor) use each economy's latest survey from {RECENT_FROM} on, World Bank aggregates excluded. "
                 f"{other}"),
        "takeaway": (f"At {LINE[code]}, {f(v_last)}% of Senegal's population was poor in {y_last} "
                     f"(rank {c.of(rk['global'], rk['global_n'])} worldwide and {c.of(rk['regional'], rk['regional_n'])} in Sub-Saharan Africa, "
                     f"1 = least poor), {compare}. The fall from {f(v_pre)}% in {b['last_pre']} to {f(v_post)}% in "
                     f"{b['first_post']} spans a change of survey, while on the same survey the rate went from {f(v_same_first)}% in "
                     f"{same_first} to {f(v_same_last)}% in {same_last}."),
        "rubric_rows": ["2.2", "2.7"],
        "script": SCRIPT,
        "peer_switcher": True,
        "rank": {**{k: rk[k] for k in ("global", "global_n", "regional", "regional_n")}, "year": y_last,
                 "index": f"Poverty headcount at {LINE[code]}"},
    })


poverty_chart(POV300, "s2-poverty-300", main=True)
poverty_chart(POV215, "s2-poverty-215", main=False)

# ----------------------------------------------------------------------------
# Gini
# ----------------------------------------------------------------------------
g_years = survey_years(GINI, F)
g_last_year = max(g_years)
g_last = float(W[GINI].loc[F, g_last_year])
gvals, gyrs = latest_recent(GINI)
g_rank = c.rank_of(gvals, F, higher_is_better=False)
ssa_recent = gvals[gvals.index.isin(c.ssa_isos())]
ssa_median = float(ssa_recent.median())
b = BREAKS[F]
g_pre, g_post = float(W[GINI].loc[F, b["last_pre"]]), float(W[GINI].loc[F, b["first_post"]])
facts["gini"] = {"sen_last_year": g_last_year, "sen_last": g_last, "rank": g_rank, "ssa_median_recent": ssa_median,
                 "ssa_n_recent": int(len(ssa_recent)), "pre": {"year": b["last_pre"], "value": g_pre},
                 "post": {"year": b["first_post"], "value": g_post},
                 "sen_all": {y: float(W[GINI].loc[F, y]) for y in g_years},
                 "peers_last": {p: {"year": max(survey_years(GINI, p)), "value": float(W[GINI].loc[p, max(survey_years(GINI, p))])}
                                for p in FOCUS4[1:] if survey_years(GINI, p)}}
direction = "below" if g_last < ssa_median else "above"
c.write_chart({
    "id": "s2-gini",
    "title": "Inequality: Gini index, survey years",
    "type": "line",
    "x_label": "Survey year",
    "y_label": "Gini index, 0 (equal) to 100 (unequal)",
    "units": UNIT[GINI],
    "data": {"series": [s for s in (survey_series(GINI, i) for i in FOCUS4) if s]},
    "sources": [c.wdi_source(GINI, "Gini index"), c.poverty_footnotes_source(), SRC_SURVEY_PAGE, c.regions_source()],
    "note": ("Gini index of household consumption per person from the same surveys as the poverty figures. "
             "0 means everyone has the same, 100 means one person has everything. The World Bank publishes no regional Gini, "
             f"so the regional comparison is the median of the {len(ssa_recent)} Sub-Saharan economies with a survey from {RECENT_FROM} on. "
             + caveat() +
             f" Ranks (1 = most equal) use each economy's latest survey from {RECENT_FROM} on. They mix consumption surveys, used here, "
             "with the income surveys of many richer economies, which are not directly comparable."),
    "takeaway": (f"Senegal's Gini index was {f(g_last)} in {g_last_year}, {direction} the Sub-Saharan median of {f(ssa_median)}. "
                 f"It ranks {c.of(g_rank['global'], g_rank['global_n'])} worldwide and {c.of(g_rank['regional'], g_rank['regional_n'])} "
                 f"in Sub-Saharan Africa (1 = most equal, latest survey from {RECENT_FROM} on)."),
    "rubric_rows": ["2.2", "2.7"],
    "script": SCRIPT,
    "peer_switcher": True,
    "rank": {**{k: g_rank[k] for k in ("global", "global_n", "regional", "regional_n")}, "year": g_last_year, "index": "Gini index"},
})

c.write_facts("poverty", facts)
for k in ("s2-poverty-300", "s2-poverty-215", "gini"):
    print(k, facts[k]["sen_last_year"], facts[k]["sen_last"], facts[k]["rank"])
