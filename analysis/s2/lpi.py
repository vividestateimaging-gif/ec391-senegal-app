"""Section 2.6: Logistics Performance Index (LPI).

Senegal's latest LPI is the 2018 edition. It is not among the economies in LPI 2023, so 2018 is the edition
ranked here (settled in Wave 1). Ranks are computed from the score (1 = best, ties share the better rank) and
checked against the official LPI rank. The LPI has no Sub-Saharan aggregate, so the regional average is the
unweighted mean of the Sub-Saharan economies scored in each edition, our calculation.

Inputs: data/clean/gov_lpi.csv, data/clean/regions.csv, config/peers.json.
Writes: charts/s2-lpi-components.json, charts/s2-lpi-ranks.json, charts/s2-lpi-trend.json,
analysis/s2/facts/lpi.json
Run: .venv/bin/python analysis/s2/lpi.py
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import common as c

SCRIPT = "analysis/s2/lpi.py"
NAMES = c.names()
F, SSF = c.FOCUS, c.SSA_CODE
PEERS = c.peer_isos()[1:]
f = c.fmt
facts: dict = {}

lpi = c.load("gov_lpi.csv")
KEYS = ["OVRL", "CUST", "INFR", "ITRN", "LOGS", "TRAC", "TIME"]          # overall, then the six components
SHORT = {"OVRL": "Overall LPI", "CUST": "Customs", "INFR": "Infrastructure", "ITRN": "International shipments",
         "LOGS": "Logistics competence", "TRAC": "Tracking and tracing", "TIME": "Timeliness"}
COMP = KEYS[1:]
SC = {k: c.wide(lpi, f"LP.LPI.{k}.XQ") for k in KEYS}
OFF = {k: c.wide(lpi, f"LP.LPI.{k}.RK") for k in KEYS}
RLB, RUB = c.wide(lpi, "LP.LPI.OVRL.RK.LB"), c.wide(lpi, "LP.LPI.OVRL.RK.UB")
SLB, SUB = c.wide(lpi, "LP.LPI.OVRL.XQ.LB"), c.wide(lpi, "LP.LPI.OVRL.XQ.UB")
DEF = {k: lpi.loc[lpi["indicator_code"] == f"LP.LPI.{k}.XQ", "indicator_name"].iloc[0].split(", score")[0]
       for k in COMP}
EDS = sorted(int(y) for y in SC["OVRL"].columns)
SEN_EDS = [y for y in EDS if not pd.isna(SC["OVRL"].loc[F].get(y, np.nan))]
LY = max(SEN_EDS)          # Senegal's latest edition
LATEST = max(EDS)          # latest LPI edition
if LATEST in SEN_EDS:
    raise ValueError("Senegal is in the latest LPI edition now: revisit the 2018-only framing")
for k in KEYS:
    if SC[k].index.isin(c.aggregate_isos()).any():
        raise ValueError("LPI file holds a World Bank aggregate, drop it before ranking")

# Ranks from the score, checked against the official LPI ranks
rk = {k: {y: c.rank_frame(SC[k][y]) for y in EDS} for k in KEYS}
mismatch = {}
for y in EDS:
    for k in KEYS:
        off = OFF[k][y].dropna()
        mismatch[(k, y)] = int((rk[k][y]["global"].reindex(off.index) != off).sum())
mismatch_ly = sum(mismatch[(k, LY)] for k in KEYS)
mismatch_latest_ovrl = mismatch[("OVRL", LATEST)]


def differences(k: str, y: int) -> tuple[list, list]:
    """Economies whose rank differs from the official one, and those among them with an exactly tied score."""
    sc, off, ours = SC[k][y].dropna(), OFF[k][y].dropna(), rk[k][y]["global"]
    bad = [i for i in off.index if ours.get(i) != off[i]]
    return bad, [i for i in bad if int((sc == sc[i]).sum()) > 1]


diff_ly = {k: differences(k, LY) for k in KEYS}
diff_ly_isos = sorted({i for k in KEYS for i in diff_ly[k][0]})
if any(len(b) != len(t) for b, t in diff_ly.values()):
    raise ValueError(f"LPI {LY}: a rank differs from the official one without a tie, check before publishing")
if F in diff_ly_isos or any(F in differences("OVRL", y)[0] for y in SEN_EDS):
    raise ValueError("Senegal's LPI rank differs from the official rank: check before publishing")
latest_one_decimal = bool(np.allclose(SC["OVRL"][LATEST].dropna() * 10, (SC["OVRL"][LATEST].dropna() * 10).round()))

sen_by_ed = {}
for y in SEN_EDS:
    r = rk["OVRL"][y].loc[F]
    sen_by_ed[y] = {"score": float(SC["OVRL"].loc[F, y]), "global": int(r["global"]), "global_n": int(r["global_n"]),
                    "regional": int(r["regional"]), "regional_n": int(r["regional_n"]),
                    "official_rank": int(OFF["OVRL"].loc[F, y]),
                    "rank_lb": None if pd.isna(RLB.loc[F].get(y, np.nan)) else int(RLB.loc[F, y]),
                    "rank_ub": None if pd.isna(RUB.loc[F].get(y, np.nan)) else int(RUB.loc[F, y]),
                    "score_lb": None if pd.isna(SLB.loc[F].get(y, np.nan)) else float(SLB.loc[F, y]),
                    "score_ub": None if pd.isna(SUB.loc[F].get(y, np.nan)) else float(SUB.loc[F, y])}
# Peak and low editions are picks on a continuous score: c.only stops the build if one is ever tied.
peak_y = c.only(c.ties_max(SEN_EDS, lambda y: sen_by_ed[y]["score"]), "Senegal's peak LPI edition")
low_y = c.only(c.ties_min(SEN_EDS, lambda y: sen_by_ed[y]["score"]), "Senegal's lowest LPI edition")

comp = {}
for k in KEYS:
    r = rk[k][LY]
    m, n = c.ssa_mean(SC[k][LY])
    comp[k] = {"label": SHORT[k], "sen": float(SC[k].loc[F, LY]), "ssa_avg": m, "ssa_n": n,
               "global": int(r.loc[F, "global"]), "global_n": int(r.loc[F, "global_n"]),
               "regional": int(r.loc[F, "regional"]), "regional_n": int(r.loc[F, "regional_n"]),
               "peers": {p: ({"score": float(SC[k].loc[p, LY]), "global": int(r.loc[p, "global"]),
                              "regional": int(r.loc[p, "regional"])} if p in r.index else None) for p in PEERS}}
# Weakest components: the two worst global ranks, plus any component tied with the second (weakest first,
# list order on ties). Best component: every component tied for the best global rank.
by_rank = sorted(COMP, key=lambda k: (-comp[k]["global"], COMP.index(k)))
weakest = [k for k in by_rank if comp[k]["global"] >= comp[by_rank[1]]["global"]]
best_cs = c.ties_min(COMP, lambda k: comp[k]["global"])
below_avg = [k for k in COMP if comp[k]["sen"] < comp[k]["ssa_avg"]]
bottom_q = sorted([k for k in COMP if c.standing(comp[k]["regional"], comp[k]["regional_n"]) == c.PLACES[-1]],
                  key=lambda k: (-comp[k]["regional"], COMP.index(k)))
ssa_by_ed = {y: c.ssa_mean(SC["OVRL"][y]) for y in EDS}
latest_cov = {"n": int(SC["OVRL"][LATEST].notna().sum()),
              "n_ssa": ssa_by_ed[LATEST][1],
              "peers_in": [p for p in PEERS if not pd.isna(SC["OVRL"].loc[p].get(LATEST, np.nan))],
              "peers_out": [p for p in PEERS if pd.isna(SC["OVRL"].loc[p].get(LATEST, np.nan))]}
facts.update({"latest_edition_sen": LY, "latest_edition": LATEST, "editions": EDS, "sen_editions": SEN_EDS,
              "sen_by_edition": sen_by_ed, "peak_year": peak_y, "low_year": low_y, "components": comp,
              "weakest_components": weakest, "best_components": best_cs, "components_below_ssa_avg": below_avg,
              "components_bottom_quarter_ssa": bottom_q,
              "ssa_avg_by_edition": {y: v for y, (v, _) in ssa_by_ed.items()},
              "ssa_n_by_edition": {y: n for y, (_, n) in ssa_by_ed.items()},
              "latest_coverage": latest_cov, "rank_mismatches_latest_sen_edition": mismatch_ly,
              "rank_mismatch_economies_latest_sen_edition": diff_ly_isos,
              "overall_rank_mismatches_sen_editions": {y: mismatch[("OVRL", y)] for y in SEN_EDS},
              "rank_mismatches_latest_edition_overall": mismatch_latest_ovrl,
              "latest_edition_one_decimal": latest_one_decimal})

src = [c.lpi_score_source(f"LP.LPI.{k}.XQ", f"{SHORT[k]} score") for k in KEYS]
src_rank = c.lpi_rank_source("LP.LPI.OVRL.RK", "overall rank, used to check our ranks")
src_bounds = c.lpi_rank_source("LP.LPI.OVRL.RK.LB", "overall rank, lower bound")
src_bounds_u = c.lpi_rank_source("LP.LPI.OVRL.RK.UB", "overall rank, upper bound")
src_reg = c.regions_source()
s_ly = sen_by_ed[LY]
o = comp["OVRL"]
side = "below" if o["sen"] < o["ssa_avg"] else "above"


def names_list(items: list[str]) -> str:
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


# 1. Components, Senegal's latest edition
LSWITCH = [i for i in c.switcher_isos() if i in SC["OVRL"].index and not pd.isna(SC["OVRL"].loc[i].get(LY, np.nan))]
xcat = [SHORT[k] for k in KEYS]
series = [{"name": NAMES[i], "iso3": i, "x": xcat, "y": [float(SC[k].loc[i, LY]) for k in KEYS]} for i in LSWITCH]
series.append({"name": f"{NAMES[SSF]}, average of {o['ssa_n']} economies", "iso3": SSF, "x": xcat,
               "y": [comp[k]["ssa_avg"] for k in KEYS]})
comp_defs = ". ".join(f"{SHORT[k]}: {DEF[k][0].lower()}{DEF[k][1:]}" for k in COMP)
rank_range = (f" The LPI publishes a range for each rank: Senegal's {LY} rank lies between {s_ly['rank_lb']} and "
              f"{s_ly['rank_ub']} of {s_ly['global_n']}, so even the best case is {c.standing(s_ly['rank_lb'], s_ly['global_n'])}."
              if s_ly["rank_lb"] and s_ly["rank_ub"] else "")
c.write_chart({
    "id": "s2-lpi-components",
    "title": f"Logistics Performance Index {LY}: overall score and its six components",
    "type": "bar",
    "x_label": "LPI component",
    "y_label": "LPI score, 1 (low) to 5 (high)",
    "units": "LPI score, 1 to 5",
    "data": {"series": series},
    "sources": src + [src_bounds, src_bounds_u, src_reg],
    "note": (f"The LPI rates how well a country moves goods across its borders, from 1 (low) to 5 (high), based on a survey of "
             f"logistics professionals. {comp_defs}. {LY} is Senegal's latest edition, because Senegal is not covered by LPI "
             f"{LATEST}. The Sub-Saharan average is the unweighted mean of the {o['ssa_n']} Sub-Saharan economies scored in {LY}, "
             f"our calculation. Ranks use 1 = best logistics.{rank_range} Use the country menu to add other WAEMU or ECOWAS "
             f"members."),
    "takeaway": (f"In {LY} Senegal's LPI score was {f(o['sen'], 2)} out of 5, {side} the Sub-Saharan average of {f(o['ssa_avg'], 2)}, "
                 f"ranking {o['global']} of {o['global_n']} worldwide and {o['regional']} of {o['regional_n']} in Sub-Saharan Africa. "
                 "Its weakest components were "
                 + c.and_list([f"{SHORT[k].lower()} ({comp[k]['global']} of {o['global_n']})" for k in weakest]) + "."),
    "rubric_rows": ["2.6", "2.7", "G2"],
    "script": SCRIPT,
    "peer_switcher": True,
    "rank": {"global": o["global"], "global_n": o["global_n"], "regional": o["regional"], "regional_n": o["regional_n"],
             "year": LY, "index": "Logistics Performance Index"},
})

# 2. Rank table, Senegal's latest edition
rows = []
for k in KEYS:
    s = comp[k]
    rows.append([SHORT[k], f(s["sen"], 2), f(s["ssa_avg"], 2), c.of(s["global"], s["global_n"]),
                 c.of(s["regional"], s["regional_n"])]
                + [c.of(s["peers"][p]["regional"], s["regional_n"]) if s["peers"][p] else "not covered" for p in PEERS])
c.write_chart({
    "id": "s2-lpi-ranks",
    "title": f"Senegal's Logistics Performance Index ranks, {LY}",
    "type": "table",
    "units": "LPI score 1 to 5, ranks with 1 = best logistics",
    "data": {"columns": ["Measure", "Senegal score", "Sub-Saharan average score", "Global rank (of N)",
                         "Sub-Saharan Africa rank (of N)"] + [f"{NAMES[p]}, Sub-Saharan rank (of N)" for p in PEERS],
             "rows": rows},
    "sources": src + [src_rank, src_reg],
    "note": (f"Ranks are computed from the score, 1 = best, ties share the better rank. N = economies scored in {LY}, World Bank "
             f"aggregates excluded. "
             + (f"Our ranks equal the official LPI ranks for every measure in {LY}. " if not diff_ly_isos else
                f"Our ranks equal the official LPI ranks in {LY} except for {len(diff_ly_isos)} economies with exactly tied "
                f"component scores, which the official ranks split and ours do not. Senegal is not among them, so its ranks are "
                f"the official ones. ") +
             f"Sub-Saharan Africa = World Bank Sub-Saharan economies scored that year. The average is an unweighted mean, our calculation. "
             f"Senegal is not covered by LPI {LATEST}, so {LY} is its latest edition."),
    "takeaway": (f"In {LY} Senegal was below the Sub-Saharan average on {len(below_avg)} of {len(COMP)} LPI components"
                 + (f" and in the bottom quarter of the region on {len(bottom_q)}: "
                    + names_list([f"{SHORT[k].lower()} ({comp[k]['regional']} of {comp[k]['regional_n']})" for k in bottom_q])
                    if bottom_q else "")
                 + f". Its best {'component was' if len(best_cs) == 1 else 'components were'} "
                 + c.and_list([f"{SHORT[k].lower()} ({comp[k]['regional']} of {comp[k]['regional_n']} in the region, "
                               f"{comp[k]['global']} of {comp[k]['global_n']} worldwide)" for k in best_cs]) + "."),
    "rubric_rows": ["2.6", "2.7", "G2"],
    "script": SCRIPT,
    "rank": {"global": o["global"], "global_n": o["global_n"], "regional": o["regional"], "regional_n": o["regional_n"],
             "year": LY, "index": "Logistics Performance Index"},
})

# 3. Overall score by edition
TSWITCH = [i for i in c.switcher_isos() if i in SC["OVRL"].index]
trend = [{"name": NAMES[i], "iso3": i, "x": EDS, "y": c.xy(SC["OVRL"].loc[i], EDS)[1]} for i in TSWITCH]
trend.append({"name": f"{NAMES[SSF]}, unweighted average", "iso3": SSF, "x": EDS, "y": [ssa_by_ed[y][0] for y in EDS]})
path = ", ".join(f"{sen_by_ed[y]['global']} of {sen_by_ed[y]['global_n']} ({y})" for y in SEN_EDS)
ssa_path = ", ".join(f"{sen_by_ed[y]['regional']} of {sen_by_ed[y]['regional_n']} ({y})" for y in SEN_EDS)
decimal_note = (f" LPI {LATEST} scores are published to one decimal, so many economies tie." if latest_one_decimal else "")
peers_out = names_list([NAMES[p] for p in latest_cov["peers_out"]]) if latest_cov["peers_out"] else ""
c.write_chart({
    "id": "s2-lpi-trend",
    "title": f"Logistics Performance Index overall score, {EDS[0]}-{LATEST} editions",
    "type": "line",
    "x_label": "LPI edition (year)",
    "y_label": "LPI overall score, 1 (low) to 5 (high)",
    "units": "LPI score, 1 to 5",
    "data": {"series": trend},
    "sources": [src[0], src_reg],
    "note": (f"The LPI is published in survey editions, not every year. Senegal's global rank by edition (1 = best): {path}. Its Sub-Saharan "
             f"rank: {ssa_path}. Senegal{', ' + peers_out if peers_out else ''} and other economies are not covered by LPI {LATEST} "
             f"({latest_cov['n']} economies, {latest_cov['n_ssa']} of them Sub-Saharan), so their lines stop in {LY}. The "
             f"Sub-Saharan line is the unweighted mean of the Sub-Saharan economies scored in each edition, and that group changes "
             f"from edition to edition, our calculation.{decimal_note} Survey respondents change between editions, so read small moves "
             f"with care."),
    "takeaway": (f"Senegal's LPI score peaked at {f(sen_by_ed[peak_y]['score'], 2)} in {peak_y} ({sen_by_ed[peak_y]['global']} of "
                 f"{sen_by_ed[peak_y]['global_n']} worldwide) and fell to {f(s_ly['score'], 2)} in {LY} ({s_ly['global']} of "
                 f"{s_ly['global_n']}), its lowest score in {len(SEN_EDS)} editions. It is not in LPI {LATEST}, so {LY} is its latest "
                 f"score.") if low_y == LY else
                (f"Senegal's LPI score peaked at {f(sen_by_ed[peak_y]['score'], 2)} in {peak_y} ({sen_by_ed[peak_y]['global']} of "
                 f"{sen_by_ed[peak_y]['global_n']} worldwide) and was {f(s_ly['score'], 2)} in {LY} ({s_ly['global']} of "
                 f"{s_ly['global_n']}). It is not in LPI {LATEST}, so {LY} is its latest score."),
    "rubric_rows": ["2.6", "2.7"],
    "script": SCRIPT,
    "peer_switcher": True,
    "rank": {"global": s_ly["global"], "global_n": s_ly["global_n"], "regional": s_ly["regional"],
             "regional_n": s_ly["regional_n"], "year": LY, "index": "Logistics Performance Index"},
})

c.write_facts("lpi", facts)
print("LPI editions", EDS, "SEN editions", SEN_EDS, "latest SEN", LY)
print("SEN by edition", {y: (v["score"], v["global"], v["global_n"], v["regional"], v["regional_n"], v["rank_lb"], v["rank_ub"])
                         for y, v in sen_by_ed.items()})
for k in KEYS:
    s = comp[k]
    print(f"  {SHORT[k]:25s} SEN {s['sen']:.2f} SSA {s['ssa_avg']:.2f} global {s['global']}/{s['global_n']} "
          f"SSA {s['regional']}/{s['regional_n']} peers {[(p, v['regional'] if v else None) for p, v in s['peers'].items()]}")
print("weakest", weakest, "best", best_cs, "below SSA avg", below_avg)
print("mismatches", {f"{k}-{y}": v for (k, y), v in mismatch.items() if v})
print("latest coverage", latest_cov, "one decimal", latest_one_decimal)
