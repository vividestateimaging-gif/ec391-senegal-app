"""Section 2.3: business climate.

B-READY 2025 is the main measure (DECISIONS G1.7). The World Bank publishes no overall B-READY score or
rank, so each of the 3 pillars and 10 topics is ranked on its own among the economies scored, and the
pillars are never averaged into an overall score. Doing Business 2020 (data year 2019) is shown only as
old context, with the note that the World Bank discontinued the report in 2021 after data irregularities.

Inputs: data/clean/gov_bready.csv, data/clean/gov_doing_business.csv, data/clean/regions.csv,
config/peers.json, data/raw/doing_business/README.md (statement URL, date and quote, via common.db_statement).
The statement itself is saved under data/raw/doing_business/ with its own manifest row, which gives the chart
source (name, URL, retrieved date), and common.db_statement stops the build unless the saved page shows the
date, the quote and the decision to discontinue.
Writes: charts/s2-bready-pillars.json, charts/s2-bready-topics.json, charts/s2-doing-business.json,
analysis/s2/facts/business.json
Run: .venv/bin/python analysis/s2/business.py
"""
from __future__ import annotations

import datetime as dt
import re

import pandas as pd

import common as c

SCRIPT = "analysis/s2/business.py"
NAMES = c.names()
F, SSF = c.FOCUS, c.SSA_CODE
PEERS = c.peer_isos()[1:]
SSA = c.ssa_isos()
f = c.fmt
facts: dict = {}

# ----------------------------------------------------------------------------
# B-READY 2025
# ----------------------------------------------------------------------------
br = c.load("gov_bready.csv")
BY = int(br["year"].max())
W = br[br["year"] == BY].pivot(index="iso3", columns="indicator_code", values="value")
FULL = br.drop_duplicates("indicator_code").set_index("indicator_code")["indicator_name"]

PILLARS = ["IC.BRE.P1.RF", "IC.BRE.P2.PS", "IC.BRE.P3.OE"]
# Topic order as B-READY lists them, from starting a firm to closing it.
TOPICS = ["IC.BRE.BE.OS", "IC.BRE.BL.OS", "IC.BRE.US.OS", "IC.BRE.LB.OS", "IC.BRE.FS.OS",
          "IC.BRE.IT.OS", "IC.BRE.TX.OS", "IC.BRE.DR.OS", "IC.BRE.MC.OS", "IC.BRE.BI.OS"]
TRADE = ["IC.BRE.IT.P1", "IC.BRE.IT.P2", "IC.BRE.IT.P3"]
# Short plain-English tails for the three International Trade pillars (the full names are in the data).
TRADE_TAIL = {"IC.BRE.IT.P1": "regulations", "IC.BRE.IT.P2": "public services",
              "IC.BRE.IT.P3": "efficiency of importing and exporting"}
TRADE_TOPIC = "IC.BRE.IT.OS"
ALL = PILLARS + TOPICS + TRADE
if set(W.columns) != set(ALL):
    raise ValueError(f"unexpected B-READY codes: {sorted(set(W.columns) ^ set(ALL))}")
if W.index.isin(c.aggregate_isos()).any():
    raise ValueError("B-READY file holds a World Bank aggregate, drop it before ranking")


def short(code: str) -> str:
    """Display label read from the indicator name."""
    name = FULL[code].replace("B-READY: ", "")
    if code in PILLARS:
        return name.split(": ", 1)[1]                     # 'Pillar 1: Regulatory Framework'
    if code in TOPICS:
        return name.split(": ", 1)[0]                     # 'Business Entry: Overall Score'
    head = name.split(": ", 1)[0]                         # 'International Trade Pillar 1: Quality of ...'
    return f"{head.replace(' Pillar', ', pillar')}: {TRADE_TAIL[code]}"


def table_label(code: str) -> str:
    name = FULL[code].replace("B-READY: ", "")
    if code in TOPICS:
        return f"Topic: {short(code)}"
    return short(code) if code in TRADE else name


stats: dict = {}
for code in ALL:
    rf = c.rank_frame(W[code])
    m, n = c.ssa_mean(W[code])
    stats[code] = {
        "label": short(code), "sen": float(W.loc[F, code]), "ssa_avg": m, "ssa_n": n,
        "all_avg": float(W[code].mean()), "all_n": int(W[code].notna().sum()),
        "global": int(rf.loc[F, "global"]), "global_n": int(rf.loc[F, "global_n"]),
        "regional": int(rf.loc[F, "regional"]), "regional_n": int(rf.loc[F, "regional_n"]),
        "peers": {p: {"score": float(W.loc[p, code]), "global": int(rf.loc[p, "global"]),
                      "regional": int(rf.loc[p, "regional"])} for p in PEERS},
    }
S = stats
N_ALL = S[PILLARS[0]]["global_n"]
N_SSA = S[PILLARS[0]]["regional_n"]
N_SSA_ALL = len(SSA)


def ssa_share(code: str):
    """Regional rank / N, the key for every best and worst pick below."""
    return c.share(S[code]["regional"], S[code]["regional_n"])


# Each best or worst pick keeps every tied measure (lists, in list order), so the text names ties.
p_best = c.ties_min(PILLARS, ssa_share)
p_worst = c.ties_max(PILLARS, ssa_share)
p_above = [p for p in PILLARS if S[p]["sen"] > S[p]["ssa_avg"]]
p_gap = {p: S[p]["sen"] - S[p]["all_avg"] for p in PILLARS}     # gap to the average of all economies covered
p_most_below = c.only(c.ties_min(PILLARS, lambda p: p_gap[p]), "the B-READY pillar furthest below the all-economy average")
t_best = c.ties_min(TOPICS, ssa_share)
t_worst = c.ties_max(TOPICS, ssa_share)
t_above = [t for t in TOPICS if S[t]["sen"] > S[t]["ssa_avg"]]
t_top_quarter = [t for t in TOPICS if c.standing(S[t]["regional"], S[t]["regional_n"]) == c.PLACES[0]]   # rank / N <= 0.25
tr_best = c.ties_min(TRADE, ssa_share)
tr_worst = c.ties_max(TRADE, ssa_share)
facts["bready"] = {
    "year": BY, "n": N_ALL, "n_ssa": N_SSA, "n_ssa_region": N_SSA_ALL, "stats": S,
    "pillar_best": p_best, "pillar_worst": p_worst, "pillars_above_ssa_avg": p_above,
    "pillar_gap_to_all_avg": p_gap, "pillar_most_below_all_avg": p_most_below,
    "topic_best": t_best, "topic_worst": t_worst, "topics_above_ssa_avg": t_above,
    "topics_top_quarter_ssa": t_top_quarter, "trade_pillar_best": tr_best, "trade_pillar_worst": tr_worst,
    "trade_topic": TRADE_TOPIC,
}

src_b = [c.bready_source(code, FULL[code].replace("B-READY: ", "")) for code in PILLARS]
src_reg = c.regions_source()
BSWITCH = [i for i in c.switcher_isos() if i in W.index]
xcat = [short(p) for p in PILLARS]
series = [{"name": NAMES[i], "iso3": i, "x": xcat, "y": [float(W.loc[i, p]) for p in PILLARS]} for i in BSWITCH]
series.append({"name": f"{NAMES[SSF]}, average of the {N_SSA} economies covered", "iso3": SSF,
               "x": xcat, "y": [S[p]["ssa_avg"] for p in PILLARS]})


def names_list(items: list[str]) -> str:
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def ranked_on(codes: list[str]) -> str:
    """'5 of 27 on Regulatory Framework', or for a tie '7 of 27 on A and B' (each with its own rank if they differ)."""
    pairs = {(S[k]["regional"], S[k]["regional_n"]) for k in codes}
    if len(pairs) == 1:
        rr, nn = next(iter(pairs))
        return f"{rr} of {nn} on {c.and_list([short(k) for k in codes])}"
    return c.and_list([f"{S[k]['regional']} of {S[k]['regional_n']} on {short(k)}" for k in codes])


def topics_ranked(codes: list[str]) -> str:
    """'Labor (4 of 27)', or for a tie 'A and B (both 7 of 27)'."""
    return c.tied_ranks([short(k) for k in codes], [(S[k]["regional"], S[k]["regional_n"]) for k in codes])


above_clause = ("above the Sub-Saharan average on all three" if len(p_above) == len(PILLARS) else
                "below the Sub-Saharan average on all three" if not p_above else
                f"above the Sub-Saharan average on {names_list([short(p) for p in p_above])} only")
gap_clause = (f", the pillar where it falls furthest below the average of all {N_ALL} economies"
              if p_worst == [p_most_below] and p_gap[p_most_below] < 0 else "")
c.write_chart({
    "id": "s2-bready-pillars",
    "title": f"B-READY {BY}: the three pillars of the business environment",
    "type": "bar",
    "x_label": "B-READY pillar",
    "y_label": "Pillar score, 0 to 100 (100 = best)",
    "units": "B-READY score, 0 to 100",
    "data": {"series": series},
    "sources": src_b + [src_reg],
    "note": (f"B-READY {BY} scores {N_ALL} economies on three pillars: the rules firms must follow (Regulatory Framework), "
             "the services and institutions the government provides to support them (Public Services), and how easily firms "
             "comply and use those services in practice (Operational Efficiency). The World Bank publishes no overall B-READY score "
             "or rank, so we rank each pillar on its own and do not average them. B-READY covers "
             f"{N_SSA} of the {N_SSA_ALL} Sub-Saharan economies, so the Sub-Saharan average is the unweighted mean of those {N_SSA}, "
             "our calculation. Use the country menu to add other WAEMU or ECOWAS members that B-READY covers."),
    "takeaway": (f"Senegal scores {f(S[PILLARS[0]]['sen'])} on {short(PILLARS[0])}, {f(S[PILLARS[1]]['sen'])} on {short(PILLARS[1])} "
                 f"and {f(S[PILLARS[2]]['sen'])} on {short(PILLARS[2])}, {above_clause}. In Sub-Saharan Africa it ranks "
                 f"{ranked_on(p_best)} but {ranked_on(p_worst)}{gap_clause}."),
    "rubric_rows": ["2.3", "2.7", "G2"],
    "script": SCRIPT,
    "peer_switcher": True,
    # No "rank" badge: B-READY has no overall rank, and a single-pillar badge would pick one pillar.
})

rows = []
for code in ALL:
    s = S[code]
    rows.append([table_label(code), f(s["sen"]), f(s["ssa_avg"]), f(s["all_avg"]),
                 c.of(s["global"], s["global_n"]), c.of(s["regional"], s["regional_n"])]
                + [f(s["peers"][p]["score"]) for p in PEERS])
# One source per B-READY series the table shows (one row each). International Trade comes first because the rank badge
# uses it, then its three pillars and the three main pillars as before, then the other nine topics in table order. The
# nine were missing until the Gate 3 fixes (reviews/verify-report.md F4). Stop if a row's series has no source entry.
TOPIC_SRC = [TRADE_TOPIC] + TRADE + PILLARS + [t for t in TOPICS if t != TRADE_TOPIC]
if sorted(TOPIC_SRC) != sorted(ALL):
    raise ValueError(f"s2-bready-topics must cite every B-READY series it shows, once: {sorted(set(ALL) ^ set(TOPIC_SRC))}")
c.write_chart({
    "id": "s2-bready-topics",
    "title": f"B-READY {BY}: Senegal's scores and ranks on every pillar and topic",
    "type": "table",
    "units": "B-READY score 0 to 100 (100 = best), ranks with 1 = best",
    "data": {"columns": ["B-READY measure", "Senegal score", f"Sub-Saharan average ({N_SSA} economies)",
                         f"Average of all {N_ALL} economies", "Global rank (of N)", "Sub-Saharan Africa rank (of N)"]
             + [f"{NAMES[p]} score" for p in PEERS],
             "rows": rows},
    "sources": [c.bready_source(code, FULL[code].replace("B-READY: ", "")) for code in TOPIC_SRC] + [src_reg],
    "note": (f"Ranks are ours, computed from each score among the {N_ALL} economies B-READY {BY} covers (global) and the {N_SSA} "
             f"Sub-Saharan economies among them (regional), 1 = best, ties share the better rank. The World Bank gives no overall "
             f"score or rank. The ten topics follow a firm from entry to insolvency. International Trade is the topic closest to this "
             f"course, so its three pillars are shown too. Averages are unweighted means, our calculation. B-READY is new, so there "
             f"is no trend yet."),
    "takeaway": (f"Of the ten topics, Senegal ranks best in Sub-Saharan Africa on {topics_ranked(t_best)} "
                 f"and worst on {topics_ranked(t_worst)}. On International Trade it ranks "
                 f"{S[TRADE_TOPIC]['global']} of {N_ALL} worldwide and {S[TRADE_TOPIC]['regional']} of {N_SSA} in the region."),
    "rubric_rows": ["2.3", "2.7", "G2"],
    "script": SCRIPT,
    "rank": {"global": S[TRADE_TOPIC]["global"], "global_n": N_ALL, "regional": S[TRADE_TOPIC]["regional"], "regional_n": N_SSA,
             "year": BY, "index": f"B-READY {short(TRADE_TOPIC)}"},
})

# ----------------------------------------------------------------------------
# Doing Business 2020 (legacy context)
# ----------------------------------------------------------------------------
db = c.load("gov_doing_business.csv")
EDITION_STEP = int(re.search(r"edition = year \+ (\d+)", db["source"].iloc[0]).group(1))
RANK = c.wide(db, "IC.BUS.EASE.XQ")
SCORE = c.wide(db, "IC.BUS.EASE.DFRN.XQ.DB1719")
TAB_RANK = c.wide(db, "TRD.ACRS.BRDR.RK.DB19")
TAB_SCORE = c.wide(db, "TRD.ACRS.BRDR.DB1619.DFRN")
DY = int(max(RANK.columns))
EDITION = DY + EDITION_STEP
stmt = c.db_statement()
d = dt.date.fromisoformat(stmt["date"])
stmt_day = f"{d.day} {d.strftime('%B')} {d.year}"


def official(rank_w: pd.DataFrame, score_w: pd.DataFrame, extra: tuple = ()) -> dict:
    """Official global rank, our Sub-Saharan order of it, and checks against the score."""
    r = rank_w[DY].dropna()
    r = r[~r.index.isin(c.aggregate_isos())]
    s = score_w[DY].dropna()
    s = s[~s.index.isin(c.aggregate_isos())]
    unranked = sorted(set(s.index) - set(r.index))
    rerank = s[s.index.isin(r.index)].rank(ascending=False, method="min")
    mismatch = int((rerank.reindex(r.index) != r).sum())
    naive = s.rank(ascending=False, method="min")           # wrongly keeps scored-but-unranked economies
    rs = r[r.index.isin(SSA)].rank(method="min")
    best = sorted(rs[rs == rs.min()].index)         # every Sub-Saharan economy tied for the best official rank
    out = {"n": int(len(r)), "n_ssa": int(len(rs)), "unranked_scored": unranked, "rerank_mismatches": mismatch,
           "ssa_avg_score": float(s[s.index.isin(SSA)].mean()), "ssa_avg_n": int(s.index.isin(SSA).sum()),
           "ssa_best": best, "by_iso": {}}
    for i in dict.fromkeys([F] + PEERS + best + list(extra)):
        out["by_iso"][i] = {"rank": int(r[i]), "ssa_rank": int(rs[i]), "score": float(s[i]),
                            "naive_rank_with_unranked": int(naive[i])}
    return out


ease = official(RANK, SCORE)
tab = official(TAB_RANK, TAB_SCORE, extra=tuple(ease["ssa_best"]))
sen_scores = {int(y): float(v) for y, v in SCORE.loc[F].dropna().items()}
facts["doing_business"] = {
    "data_year": DY, "edition": EDITION, "ease": ease, "trading_across_borders": tab,
    "sen_score_by_data_year": sen_scores,
    "statement": {k: stmt[k] for k in ("url", "quote", "date")},
}

rows = []
best_word = "best" if len(ease["ssa_best"]) == 1 else "tied best"
for i in [F] + PEERS + ease["ssa_best"]:
    e, t = ease["by_iso"][i], tab["by_iso"][i]
    label = NAMES[i] if i not in ease["ssa_best"] else f"{NAMES[i]} ({best_word} in Sub-Saharan Africa)"
    rows.append([label, f(e["score"]), c.of(e["rank"], ease["n"]), c.of(e["ssa_rank"], ease["n_ssa"]),
                 f(t["score"]), c.of(t["rank"], tab["n"]), c.of(t["ssa_rank"], tab["n_ssa"])])
rows.append([f"Sub-Saharan average ({ease['ssa_avg_n']} economies)", f(ease["ssa_avg_score"]), "not ranked", "not ranked",
             f(tab["ssa_avg_score"]), "not ranked", "not ranked"])
unranked_names = names_list([NAMES[i] for i in ease["unranked_scored"]]) if ease["unranked_scored"] else ""
unranked_clause = (f"{unranked_names} has a score but no rank, so it is left out. " if len(ease["unranked_scored"]) == 1 else
                   f"{unranked_names} have scores but no rank, so they are left out. " if ease["unranked_scored"] else "")
sen_e, sen_t = ease["by_iso"][F], tab["by_iso"][F]
c.write_chart({
    "id": "s2-doing-business",
    "title": f"Old context: Doing Business {EDITION} ranks and scores (data year {DY})",
    "type": "table",
    "units": "score 0 to 100 (100 = best), ranks with 1 = most business-friendly rules",
    "data": {"columns": ["Economy", "Ease of doing business score", "Global rank (of N)", "Sub-Saharan Africa rank (of N)",
                         "Trading across borders score", "Trading across borders, global rank (of N)",
                         "Trading across borders, Sub-Saharan rank (of N)"],
             "rows": rows},
    "sources": [c.db_source("IC.BUS.EASE.XQ", "ease of doing business rank"),
                c.db_source("IC.BUS.EASE.DFRN.XQ.DB1719", "ease of doing business score"),
                c.db_source("TRD.ACRS.BRDR.RK.DB19", "trading across borders rank"),
                c.db_source("TRD.ACRS.BRDR.DB1619.DFRN", "trading across borders score"),
                stmt["source"], src_reg],
    "note": (f"Doing Business {EDITION} was the last edition. The World Bank discontinued the report on {stmt_day}, "
             f"\"{stmt['quote']}\" (World Bank statement). It is shown only as old context, and B-READY {BY} is the current measure. "
             f"Global ranks are the official ranks of the {ease['n']} economies ranked, 1 = most business-friendly rules. "
             f"{unranked_clause}"
             f"Sub-Saharan ranks order the official ranks of the {ease['n_ssa']} Sub-Saharan economies, our calculation. "
             f"Re-ranking the scores of the ranked economies gives the official ranks ({ease['rerank_mismatches']} differences "
             f"for the overall rank, {tab['rerank_mismatches']} for trading across borders). The Sub-Saharan average is an "
             f"unweighted mean, our calculation."),
    "takeaway": (f"In Doing Business {EDITION}, the last edition before the World Bank dropped the report, Senegal ranked "
                 f"{sen_e['rank']} of {ease['n']} worldwide and {sen_e['ssa_rank']} of {ease['n_ssa']} in Sub-Saharan Africa. "
                 f"On trading across borders it ranked {sen_t['rank']} of {tab['n']} worldwide and {sen_t['ssa_rank']} of "
                 f"{tab['n_ssa']} in the region."),
    "rubric_rows": ["2.3", "2.7"],
    "script": SCRIPT,
    "rank": {"global": sen_e["rank"], "global_n": ease["n"], "regional": sen_e["ssa_rank"], "regional_n": ease["n_ssa"],
             "year": DY, "index": f"Doing Business {EDITION} (discontinued)"},
})

c.write_facts("business", facts)
print("B-READY", BY, "N", N_ALL, "SSA N", N_SSA)
for code in ALL:
    s = S[code]
    print(f"  {s['label'][:60]:60s} SEN {s['sen']:.1f} SSA avg {s['ssa_avg']:.1f} all {s['all_avg']:.1f} "
          f"global {s['global']}/{s['global_n']} SSA {s['regional']}/{s['regional_n']} "
          + " ".join(f"{p} {s['peers'][p]['score']:.1f} ({s['peers'][p]['regional']})" for p in PEERS))
print("pillar best/worst", p_best, p_worst, "above", p_above)
print("topic best/worst", t_best, t_worst, "above", len(t_above), "top quarter", t_top_quarter)
print("trade pillar best/worst", tr_best, tr_worst, "DB Sub-Saharan best: ease", ease["ssa_best"], "trading", tab["ssa_best"])
print("DB", EDITION, "ease", {k: v for k, v in ease.items() if k != "by_iso"}, ease["by_iso"])
print("DB TAB", {k: v for k, v in tab.items() if k != "by_iso"}, tab["by_iso"])
print("SEN DB score by data year", sen_scores)
