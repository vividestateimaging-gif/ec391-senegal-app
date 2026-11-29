"""Section 2.4 and 2.5: Worldwide Governance Indicators (six dimensions) and the Corruption Perceptions Index.

Inputs: data/clean/gov_wgi.csv, data/clean/gov_cpi.csv, data/clean/regions.csv, config/peers.json.
Writes: charts/s2-wgi-radar.json, s2-wgi-ranks.json, s2-wgi-rule-of-law.json, s2-cpi-trend.json,
s2-cpi-ranks.json, analysis/s2/facts/governance.json
Run: .venv/bin/python analysis/s2/governance.py

WGI ranks are computed from the estimate (the percentile rank was retired in the 2025 revision).
The radar and trend show the 0-100 governance score, a linear rescaling of the estimate.
There is no Sub-Saharan aggregate for WGI or CPI, so the regional average is the unweighted mean
of the Sub-Saharan economies with a value, computed here.
The method sentences in the notes rest on saved provider pages, cited in the sources (each has its
own manifest row): the WDI July 2026 release note, the WGI documentation page and the WGI 2025
methodology paper (s2-wgi-radar, and the documentation page on s2-wgi-rule-of-law too), and
Transparency International's CPI methodology explainer (s2-cpi-trend). The build stops if an HTML
page stops saying what the note says.
"""
from __future__ import annotations

import pandas as pd

import common as c

SCRIPT = "analysis/s2/governance.py"
DIMS = ["VA", "PV", "GE", "RQ", "RL", "CC"]   # usual WGI order
TREND_DIM = "RL"                              # Rule of Law: her example in the guidelines, and the Nunn link
WINDOW = 20

NAMES = c.names()
F, SSF = c.FOCUS, c.SSA_CODE
PEERS = c.peer_isos()[1:]
SSA = c.ssa_isos()
f = c.fmt
facts: dict = {}

# ----------------------------------------------------------------------------
# WGI
# ----------------------------------------------------------------------------
wgi = c.load("gov_wgi.csv")
EST = {d: c.wide(wgi, f"GOV_WGI_{d}.EST") for d in DIMS}
SC = {d: c.wide(wgi, f"GOV_WGI_{d}.SC") for d in DIMS}
DIM_NAME = {d: wgi.loc[wgi["indicator_code"] == f"GOV_WGI_{d}.EST", "indicator_name"].iloc[0].split(" - ")[0] for d in DIMS}
Y = int(max(EST[d].loc[F].dropna().index.max() for d in DIMS))
Y0 = Y - WINDOW
SWITCH = [i for i in c.switcher_isos() if all(i in SC[d].index for d in DIMS)]
src_wgi, src_reg = c.wgi_source(), c.regions_source()
# Provider pages behind "The World Bank no longer publishes percentile ranks" and "a linear rescaling of the WGI
# estimate between fixed best and worst benchmarks". The paper is the primary document (its Annex 1 compares the old
# and new outputs) and is cited only, because its text cannot be searched here.
c.page_says(c.WGI_RELEASE_NOTE_PAGE, "replacing previous percentile ranks")
c.page_says(c.WGI_DOCUMENTATION_PAGE, "as an absolute score, ranging from 0 to 100",
            "mapped linearly between these two benchmarks")
src_wgi_note, src_wgi_doc = c.page_source(c.WGI_RELEASE_NOTE_PAGE), c.page_source(c.WGI_DOCUMENTATION_PAGE)
src_wgi_paper = c.page_source(c.WGI_METHODOLOGY_PAPER)

ranks = {}          # ranks[d][iso] in year Y
ranks0 = {}         # ranks in Y0
score_rank_mismatch = 0
for d in DIMS:
    rf = c.rank_frame(EST[d][Y])
    ranks[d] = rf
    ranks0[d] = c.rank_frame(EST[d][Y0])
    rs = c.rank_frame(SC[d][Y])
    score_rank_mismatch += int((rs["global"] != rf["global"]).sum())

ssa_avg = {d: c.ssa_mean(SC[d][Y]) for d in DIMS}
sen_score = {d: float(SC[d].loc[F, Y]) for d in DIMS}
sen_est = {d: float(EST[d].loc[F, Y]) for d in DIMS}
above_avg = [d for d in DIMS if sen_score[d] > ssa_avg[d][0]]
above_all_peers = [d for d in DIMS if all(sen_score[d] > float(SC[d].loc[p, Y]) for p in PEERS)]
reg_rank = {d: int(ranks[d].loc[F, "regional"]) for d in DIMS}
reg_n = {d: int(ranks[d].loc[F, "regional_n"]) for d in DIMS}
glob_rank = {d: int(ranks[d].loc[F, "global"]) for d in DIMS}
glob_n = {d: int(ranks[d].loc[F, "global_n"]) for d in DIMS}
# Every dimension tied for the best (or worst) regional rank / N, not just the first one in DIMS.
best = c.ties_min(DIMS, key=lambda d: c.share(reg_rank[d], reg_n[d]))
worst = c.ties_max(DIMS, key=lambda d: c.share(reg_rank[d], reg_n[d]))
facts["wgi"] = {
    "year": Y, "start": Y0, "dim_names": DIM_NAME, "sen_score": sen_score, "sen_est": sen_est,
    "ssa_avg": {d: ssa_avg[d][0] for d in DIMS}, "ssa_avg_n": {d: ssa_avg[d][1] for d in DIMS},
    "global_rank": glob_rank, "global_n": glob_n, "regional_rank": reg_rank, "regional_n": reg_n,
    "regional_rank_start": {d: int(ranks0[d].loc[F, "regional"]) for d in DIMS},
    "regional_n_start": {d: int(ranks0[d].loc[F, "regional_n"]) for d in DIMS},
    "global_rank_start": {d: int(ranks0[d].loc[F, "global"]) for d in DIMS},
    "global_n_start": {d: int(ranks0[d].loc[F, "global_n"]) for d in DIMS},
    "above_ssa_avg": above_avg, "above_all_peers": above_all_peers, "best": best, "worst": worst,
    "peer_regional_rank": {p: {d: int(ranks[d].loc[p, "regional"]) for d in DIMS} for p in PEERS},
    "score_vs_estimate_rank_mismatches": score_rank_mismatch,
}


def names_list(ds: list[str]) -> str:
    n = [DIM_NAME[d] for d in ds]
    return n[0] if len(n) == 1 else ", ".join(n[:-1]) + " and " + n[-1]


def dims_ranked(ds: list[str]) -> str:
    """'Political Stability (16 of 48)' or, for a tie, 'Government Effectiveness and Control of Corruption (both 6 of 48)'."""
    return c.tied_ranks([DIM_NAME[d] for d in ds], [(reg_rank[d], reg_n[d]) for d in ds])


radar_series = [{"name": NAMES[i], "iso3": i, "values": [float(SC[d].loc[i, Y]) for d in DIMS]} for i in SWITCH]
radar_series.append({"name": f"{NAMES[SSF]}, average of {ssa_avg[DIMS[0]][1]} economies",
                     "iso3": SSF, "values": [ssa_avg[d][0] for d in DIMS]})
peer_clause = (f", and above all three peers on {names_list(above_all_peers)}" if above_all_peers else "")
c.write_chart({
    "id": "s2-wgi-radar",
    "title": f"Worldwide Governance Indicators, six dimensions, {Y}",
    "type": "radar",
    "units": "governance score, 0 (worst) to 100 (best)",
    "data": {"axes": [DIM_NAME[d] for d in DIMS], "series": radar_series},
    "sources": [src_wgi, src_wgi_note, src_wgi_doc, src_wgi_paper, src_reg],
    "note": ("The 0 to 100 governance score is a linear rescaling of the WGI estimate between fixed best and worst benchmarks. "
             "It is not a percentile. The World Bank no longer publishes percentile ranks, so our ranks come from the estimate, "
             "with 1 = best. "
             f"The Sub-Saharan average is the unweighted mean of the {ssa_avg[DIMS[0]][1]} Sub-Saharan economies with a score, our calculation, "
             "because WGI has no regional aggregate. WGI publishes margins of error, so economies with close scores are not clearly different. "
             "Use the country menu to add other WAEMU or ECOWAS members."),
    "takeaway": (f"Senegal scores above the Sub-Saharan average on {len(above_avg)} of {len(DIMS)} dimensions in {Y}{peer_clause}. "
                 f"Its strongest regional {'rank is' if len(best) == 1 else 'ranks are'} {dims_ranked(best)} and its weakest "
                 f"{'is' if len(worst) == 1 else 'are'} {dims_ranked(worst)}."),
    "rubric_rows": ["2.4", "2.7", "G2"],
    "script": SCRIPT,
    "peer_switcher": True,
    "rank": {"global": glob_rank["RL"], "global_n": glob_n["RL"], "regional": reg_rank["RL"], "regional_n": reg_n["RL"],
             "year": Y, "index": f"WGI {DIM_NAME['RL']}"},
})

rows = []
for d in DIMS:
    rows.append([DIM_NAME[d], f(sen_est[d], 2), f(sen_score[d]), f(ssa_avg[d][0]),
                 c.of(glob_rank[d], glob_n[d]), c.of(reg_rank[d], reg_n[d]),
                 c.of(int(ranks0[d].loc[F, "regional"]), int(ranks0[d].loc[F, "regional_n"]))]
                + [c.of(int(ranks[d].loc[p, "regional"]), int(ranks[d].loc[p, "regional_n"])) for p in PEERS])
improved = [d for d in DIMS if reg_rank[d] / reg_n[d] < facts["wgi"]["regional_rank_start"][d] / facts["wgi"]["regional_n_start"][d]]
c.write_chart({
    "id": "s2-wgi-ranks",
    "title": f"Senegal's WGI ranks worldwide and in Sub-Saharan Africa, {Y}",
    "type": "table",
    "units": "estimate (about -2.5 to 2.5), score (0 to 100), ranks with 1 = best governance",
    "data": {"columns": ["Dimension", "Senegal estimate", "Senegal score (0-100)", "Sub-Saharan average score",
                         "Global rank (of N)", "Sub-Saharan Africa rank (of N)", f"Sub-Saharan rank in {Y0} (of N)"]
             + [f"{NAMES[p]}, Sub-Saharan rank (of N)" for p in PEERS],
             "rows": rows},
    "sources": [src_wgi, src_reg],
    "note": (f"Ranks are computed from the WGI estimate, 1 = best, ties share the better rank. N = economies with an estimate that year. "
             "The global N counts every economy WGI covers, including a few that are not World Bank economies, such as Taiwan, China. "
             f"Sub-Saharan Africa = the {len(SSA)} World Bank Sub-Saharan economies. Ranking on the 0 to 100 score gives the same ranks "
             f"({score_rank_mismatch} differences). The Sub-Saharan average score is an unweighted mean, our calculation."),
    "takeaway": (f"Senegal ranks {reg_rank['RL']} of {reg_n['RL']} in Sub-Saharan Africa on {DIM_NAME['RL']} and "
                 f"{glob_rank['RL']} of {glob_n['RL']} worldwide in {Y}. Its regional rank improved since {Y0} on "
                 f"{len(improved)} of {len(DIMS)} dimensions."),
    "rubric_rows": ["2.4", "2.7", "G2"],
    "script": SCRIPT,
    "rank": {"global": glob_rank["RL"], "global_n": glob_n["RL"], "regional": reg_rank["RL"], "regional_n": reg_n["RL"],
             "year": Y, "index": f"WGI {DIM_NAME['RL']}"},
})
facts["wgi"]["improved_since_start"] = improved

# Rule of Law over time
YRS = [y for y in range(Y0, Y + 1) if y in SC[TREND_DIM].columns]
trend = []
for i in SWITCH:
    x, y = c.xy(SC[TREND_DIM].loc[i], YRS)
    trend.append({"name": NAMES[i], "iso3": i, "x": x, "y": y})
ssa_series = [c.ssa_mean(SC[TREND_DIM][yr]) for yr in YRS]
trend.append({"name": f"{NAMES[SSF]}, unweighted average", "iso3": SSF, "x": YRS, "y": [v for v, _ in ssa_series]})
rl_by_year = {yr: c.rank_of(EST[TREND_DIM][yr], F) for yr in YRS}
# Every year tied for the best (or worst) regional rank / N. The regional N moves from 47 to 48, so compare rank / N.
best_years = c.ties_min(YRS, key=lambda yr: c.share(rl_by_year[yr]["regional"], rl_by_year[yr]["regional_n"]))
worst_years = c.ties_max(YRS, key=lambda yr: c.share(rl_by_year[yr]["regional"], rl_by_year[yr]["regional_n"]))
best_years_txt = c.tied_ranks([str(yr) for yr in best_years],
                              [(rl_by_year[yr]["regional"], rl_by_year[yr]["regional_n"]) for yr in best_years])
facts["rule_of_law"] = {"years": YRS, "sen_score": {yr: float(SC[TREND_DIM].loc[F, yr]) for yr in YRS},
                        "ssa_avg": {yr: v for yr, (v, _) in zip(YRS, ssa_series)},
                        "regional_rank": {yr: rl_by_year[yr]["regional"] for yr in YRS},
                        "regional_n": {yr: rl_by_year[yr]["regional_n"] for yr in YRS},
                        "best_years": best_years, "worst_years": worst_years}
c.write_chart({
    "id": "s2-wgi-rule-of-law",
    "title": f"WGI {DIM_NAME[TREND_DIM]} score, {YRS[0]}-{YRS[-1]}",
    "type": "line",
    "x_label": "Year",
    "y_label": f"{DIM_NAME[TREND_DIM]} score, 0 (worst) to 100 (best)",
    "units": "governance score, 0 to 100",
    "data": {"series": trend},
    "sources": [src_wgi, src_wgi_doc, src_reg],
    "note": (f"{DIM_NAME[TREND_DIM]} measures confidence in the rules of society: contract enforcement, property rights, the police and the courts. "
             "Score = linear rescaling of the WGI estimate, not a percentile. Regional ranks come from the estimate, with 1 = best. "
             "The Sub-Saharan line is the unweighted mean of the Sub-Saharan economies with a score each year, our calculation. "
             "WGI publishes margins of error, so small year-to-year moves are usually not significant."),
    "takeaway": (f"Senegal's {DIM_NAME[TREND_DIM]} score was {f(facts['rule_of_law']['sen_score'][Y])} in {Y}, against a Sub-Saharan average of "
                 f"{f(facts['rule_of_law']['ssa_avg'][Y])}. Its regional rank went from {rl_by_year[YRS[0]]['regional']} of "
                 f"{rl_by_year[YRS[0]]['regional_n']} in {YRS[0]} to {rl_by_year[Y]['regional']} of {rl_by_year[Y]['regional_n']} in {Y}, "
                 f"with its best {'year' if len(best_years) == 1 else 'years'} in {best_years_txt}."),
    "rubric_rows": ["2.4", "2.7"],
    "script": SCRIPT,
    "peer_switcher": True,
    "rank": {**{k: rl_by_year[Y][k] for k in ("global", "global_n", "regional", "regional_n")}, "year": Y,
             "index": f"WGI {DIM_NAME[TREND_DIM]}"},
})

# ----------------------------------------------------------------------------
# CPI
# ----------------------------------------------------------------------------
cpi = c.load("gov_cpi.csv")
SCORE = c.wide(cpi, "TI.CPI.SCORE")
TI_RANK = c.wide(cpi, "TI.CPI.RANK")
LO, HI = c.wide(cpi, "TI.CPI.CI_LOWER"), c.wide(cpi, "TI.CPI.CI_UPPER")
NSRC = c.wide(cpi, "TI.CPI.NSOURCES")
CY = sorted(int(y) for y in SCORE.columns)
C0, C1 = CY[0], CY[-1]
CSWITCH = [i for i in c.switcher_isos() if i in SCORE.index]
src_cpi = c.cpi_source()
# TI's methodology explainer backs three sentences of the trend note: what the CPI measures, that ranks move with the
# number of countries, and that scores are comparable only from the first year shown on.
c.page_says(c.CPI_METHOD_PAGE, "according to experts and businesspeople",
            "Ranks can change merely if the number of countries included in the index changes",
            f"only CPI results from {C0} onwards can be compared")
src_cpi_method = c.page_source(c.CPI_METHOD_PAGE)

cpi_rank = {}
ti_mismatch = 0
for yr in CY:
    rf = c.rank_frame(SCORE[yr])
    cpi_rank[yr] = rf
    ti = TI_RANK[yr].dropna()
    ti_mismatch += int((rf["global"].reindex(ti.index) != ti).sum())
ssa_cpi = {yr: c.ssa_mean(SCORE[yr]) for yr in CY}
sen = {yr: float(SCORE.loc[F, yr]) for yr in CY}
g = {yr: int(cpi_rank[yr].loc[F, "global"]) for yr in CY}
gn = {yr: int(cpi_rank[yr].loc[F, "global_n"]) for yr in CY}
r = {yr: int(cpi_rank[yr].loc[F, "regional"]) for yr in CY}
rn = {yr: int(cpi_rank[yr].loc[F, "regional_n"]) for yr in CY}
peak = max(sen.values())
peak_years = [yr for yr in CY if sen[yr] == peak]
facts["cpi"] = {"years": CY, "sen": sen, "ssa_avg": {yr: v for yr, (v, _) in ssa_cpi.items()},
                "ssa_n": {yr: n for yr, (_, n) in ssa_cpi.items()}, "global_rank": g, "global_n": gn,
                "regional_rank": r, "regional_n": rn, "ci_low": {yr: float(LO.loc[F, yr]) for yr in CY},
                "ci_high": {yr: float(HI.loc[F, yr]) for yr in CY}, "peak": peak, "peak_years": peak_years,
                "ti_rank_mismatches": ti_mismatch,
                "peers_latest": {p: {"score": float(SCORE.loc[p, C1]), "global": int(cpi_rank[C1].loc[p, "global"]),
                                     "regional": int(cpi_rank[C1].loc[p, "regional"])} for p in PEERS}}

trend = [{"name": NAMES[i], "iso3": i, "x": CY, "y": c.xy(SCORE.loc[i], CY)[1]} for i in CSWITCH]
trend.append({"name": f"{NAMES[SSF]}, unweighted average", "iso3": SSF, "x": CY, "y": [ssa_cpi[yr][0] for yr in CY]})
direction = "rose" if sen[C1] > sen[C0] else "fell"
side = "above" if sen[C1] > ssa_cpi[C1][0] else "below"
c.write_chart({
    "id": "s2-cpi-trend",
    "title": f"Corruption Perceptions Index score, {C0}-{C1}",
    "type": "line",
    "x_label": "Year",
    "y_label": "CPI score, 0 (highly corrupt) to 100 (very clean)",
    "units": "CPI score, 0 to 100",
    "data": {"series": trend},
    "sources": [src_cpi, src_cpi_method, src_reg],
    "note": (f"Transparency International scores perceived public-sector corruption from expert and business surveys. "
             f"Scores are comparable only from {C0} on, so earlier editions are left out. TI warns that ranks move when the number of "
             f"countries changes ({min(gn.values())} to {max(gn.values())} over these years), so the score leads. Senegal's {C1} score has a "
             f"90% confidence interval of {f(LO.loc[F, C1])} to {f(HI.loc[F, C1])}. The Sub-Saharan line is the unweighted mean of the "
             f"Sub-Saharan economies scored each year, our calculation. Ranks are ours from the score, 1 = least corrupt, and match TI's "
             f"published ranks ({ti_mismatch} differences). CC BY-ND 4.0."),
    "takeaway": (f"Senegal's CPI score {direction} from {f(sen[C0], 0)} in {C0} to {f(sen[C1], 0)} in {C1}, {side} the Sub-Saharan average of "
                 f"{f(ssa_cpi[C1][0], 0)}. In {C1} it ranks {g[C1]} of {gn[C1]} worldwide and {r[C1]} of {rn[C1]} in Sub-Saharan Africa."),
    "rubric_rows": ["2.5", "2.7", "G2"],
    "script": SCRIPT,
    "peer_switcher": True,
    "rank": {"global": g[C1], "global_n": gn[C1], "regional": r[C1], "regional_n": rn[C1], "year": C1, "index": "CPI"},
})

rows = [[str(yr), f(sen[yr], 0), f"{f(LO.loc[F, yr], 0)} to {f(HI.loc[F, yr], 0)}", f(ssa_cpi[yr][0], 0),
         c.of(g[yr], gn[yr]), c.of(r[yr], rn[yr]), f(NSRC.loc[F, yr], 0)] for yr in CY]
best_r = c.ties_min(CY, key=lambda yr: r[yr])          # every year with the best (lowest) regional rank
best_pairs = {(r[yr], rn[yr]) for yr in best_r}
best_r_txt = (f"{r[best_r[0]]} of {rn[best_r[0]]} in {c.and_list(best_r)}" if len(best_pairs) == 1 else
              c.and_list([f"{r[yr]} of {rn[yr]} in {yr}" for yr in best_r]))
c.write_chart({
    "id": "s2-cpi-ranks",
    "title": f"Senegal's Corruption Perceptions Index score and ranks, {C0}-{C1}",
    "type": "table",
    "units": "CPI score 0 to 100, ranks with 1 = least corrupt",
    "data": {"columns": ["Year", "Senegal score", "90% confidence interval", "Sub-Saharan average score",
                         "Global rank (of N)", "Sub-Saharan Africa rank (of N)", "Number of sources"],
             "rows": rows},
    "sources": [src_cpi, src_reg],
    "note": ("Ranks are computed from the score, 1 = least corrupt, ties share the better rank, and equal TI's published ranks. "
             "N = countries scored that year. "
             f"Sub-Saharan Africa = World Bank Sub-Saharan economies scored that year. Overlapping confidence intervals mean two scores are "
             "not clearly different. The Sub-Saharan average is an unweighted mean, our calculation."),
    "takeaway": (f"Senegal's global rank went from {g[C0]} of {gn[C0]} in {C0} to {g[C1]} of {gn[C1]} in {C1}, and its Sub-Saharan rank from "
                 f"{r[C0]} of {rn[C0]} to {r[C1]} of {rn[C1]}. Its best regional rank was {best_r_txt}."),
    "rubric_rows": ["2.5", "2.7", "G2"],
    "script": SCRIPT,
    "rank": {"global": g[C1], "global_n": gn[C1], "regional": r[C1], "regional_n": rn[C1], "year": C1, "index": "CPI"},
})
facts["cpi"]["best_regional_years"] = best_r

c.write_facts("governance", facts)
print("WGI", Y, "regional", reg_rank, "of", reg_n, "global", glob_rank, "of", glob_n, "score mismatches", score_rank_mismatch)
print("WGI above SSA avg", above_avg, "above all peers", above_all_peers, "improved", improved)
print("RL by year", {yr: (rl_by_year[yr]["regional"], rl_by_year[yr]["regional_n"]) for yr in YRS})
print("CPI", {yr: (sen[yr], g[yr], gn[yr], r[yr], rn[yr]) for yr in CY}, "TI mismatches", ti_mismatch)
