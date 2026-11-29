"""Rubric 7.1 (WTO membership, MFN applied tariff, peaks) and the market-access side of 7.2.

Inputs: data/clean/policy_tariffs.csv, policy_tariffs_freqdist.csv, policy_tariffs_duties_faced.csv
(WTO, ITC and UNCTAD World Tariff Profiles 2026), policy_blocs.csv (WTO membership row),
regions.csv, config/peers.json, analysis/s7/facts/brief.json (CET bands, 2017 WTO review facts).
Charts: s7-tariff-peers, s7-bound-applied, s7-cet-bands, s7-tariff-ranks, s7-market-access.
Facts: analysis/s7/facts/tariffs.json
Run: .venv/bin/python analysis/s7/tariffs.py   (after brief_facts.py)
"""
from __future__ import annotations

import pandas as pd

import common as c

SCRIPT = "analysis/s7/tariffs.py"
NAMES = c.names()
PEERS = c.peer_isos()  # SEN first
BRIEF = c.read_facts("brief")
BF = BRIEF["facts"]

t = c.load("policy_tariffs.csv")
fq = c.load("policy_tariffs_freqdist.csv")
df_faced = c.load("policy_tariffs_duties_faced.csv")
blocs = c.load("policy_blocs.csv", dtype=str)

SUMMARY = t["source"].str.contains("summary", case=False)
WTP = sorted(set(t["source"].str.extract(r"(World Tariff Profiles \d{4})")[0].dropna()))
assert len(WTP) == 1, WTP
WTP = WTP[0]  # publication name, read from the clean file
PEAK = int(pd.Series(["mfn_applied_share_above_15pct"]).str.extract(r"above_(\d+)pct")[0].iloc[0])
assert str(PEAK) == BF["intl_peak_def"]["values"]["peak"], "WTO peak line and measure name disagree"


def bin_edges(name: str) -> tuple[float, float]:
    """WTO duty range from the bin name in the clean file: 'duty_free', '0_to_5', 'over_100'."""
    if name == "duty_free":
        return (0.0, 0.0)
    if name.startswith("over_"):
        return (float(name.split("_")[1]), float("inf"))
    lo, hi = name.split("_to_")
    return (float(lo), float(hi))


def bin_label(name: str) -> str:
    lo, hi = bin_edges(name)
    if name == "duty_free":
        return "duty-free"
    if hi == float("inf"):
        return f"over {lo:g}%"
    return f"{lo:g} to {hi:g}%"


def one_per_economy(scope: str, measure: str) -> pd.DataFrame:
    """iso3, value, year for one summary measure. Summary-table rows win over country-profile rows."""
    d = t[(t["scope"] == scope) & (t["measure"] == measure) & t["product_group"].isna()].copy()
    d["_summary"] = d["source"].str.contains("summary", case=False)
    d = d.sort_values(["iso3", "_summary"], ascending=[True, False])
    keep = d.groupby("iso3").head(1)
    dup = d.groupby("iso3").filter(lambda g: g["_summary"].sum() > 1)
    if not dup.empty:
        raise ValueError(f"{scope}/{measure}: several summary rows for {sorted(dup['iso3'].unique())}")
    return keep.set_index("iso3")[["value", "year", "source", "source_url", "retrieved", "flag"]]


def val(iso: str, scope: str, measure: str) -> float:
    return float(one_per_economy(scope, measure).loc[iso, "value"])


def year_of(iso: str, scope: str, measure: str) -> int:
    return int(one_per_economy(scope, measure).loc[iso, "year"])


# The WTO's summary trade table has one year column, its "Trade year", so the clean file dates the trade-weighted
# average by the year of its import weights. The country profiles print the same figure with the tariff year, on the
# "Trade weighted average" line, and the import year on the "Imports in billion US$" line. Checked on 28 Nov 2026
# against the saved profiles of Senegal, Cote d'Ivoire, Ghana and Mali (data/raw/wto_tariff_profiles/): the tariff year
# printed is the simple average's year. So the label names both years, as the page's claim check asked.
def tw_years_of(iso: str) -> tuple[int, int]:
    """(tariff year, import-weight year) of one economy's trade-weighted MFN applied average."""
    imp = year_of(iso, "all", "mfn_applied_trade_weighted_avg")
    if imp != year_of(iso, "all", "imports_bn_usd"):
        raise ValueError(f"{iso}: the trade-weighted average is no longer dated by its import year")
    return year_of(iso, "all", "mfn_applied_simple_avg"), imp


def tw_label(iso: str) -> str:
    """Year label of the trade-weighted average, '<tariff year> tariffs weighted by <import year> imports'."""
    tar, imp = tw_years_of(iso)
    return f"{tar} tariffs weighted by {imp} imports"


# ------------------------------------------------------------------ sources
src_summary = c.clean_source(t[t["source"].str.contains("summary tariff tables")],
                             f"WTO, ITC and UNCTAD, {WTP}, summary tariff tables (all WTO members)")
src_trade = c.clean_source(t[t["source"].str.contains("summary trade tables")],
                           f"WTO, ITC and UNCTAD, {WTP}, summary trade tables")
prof = {}
for iso in PEERS:
    rows = fq[fq["iso3"] == iso]
    prof[iso] = c.clean_source(rows, f"WTO, ITC and UNCTAD, {WTP}, country profile of {NAMES[iso]}")
wto_row = blocs[(blocs["iso3"] == c.FOCUS) & (blocs["bloc"] == "WTO")].iloc[0]
src_wto_member = c.row_source(wto_row, "WTO, Senegal and the WTO (member page)")
src_regions = {"name": "World Bank country metadata via data/clean/regions.csv (Sub-Saharan Africa list)",
               **{k: v for k, v in c.manifest_source("data/raw/wdi/country_metadata.json", "x").items() if k != "name"}}
src_w3 = BRIEF["sources"]["W3"]
src_w2 = BRIEF["sources"]["W2"]

# ------------------------------------------------------------------ WTO membership
wto_quote = wto_row["quote"]
wto_joined = wto_row["date_joined"]  # "1995-01-01 (GATT since 1963-09-27)"
wto_date = wto_joined.split(" ")[0]
gatt_date = wto_joined.split("GATT since ")[1].rstrip(")")
member_since_profile = int(val(c.FOCUS, "all", "wto_member_since"))
assert member_since_profile == pd.Timestamp(wto_date).year, "WTO profile year and member page disagree"

# ------------------------------------------------------------------ ranks (1 = best as stated)
RANKED = [
    # key, scope, measure, label, lower_is_better, rank-1 meaning
    ("applied_all", "all", "mfn_applied_simple_avg", "MFN applied tariff, simple average, all products", True,
     "lowest average tariff"),
    ("applied_ag", "ag", "mfn_applied_simple_avg", "MFN applied tariff, simple average, agricultural products", True,
     "lowest average tariff"),
    ("applied_nonag", "nonag", "mfn_applied_simple_avg",
     "MFN applied tariff, simple average, non-agricultural products", True, "lowest average tariff"),
    ("applied_tw", "all", "mfn_applied_trade_weighted_avg", "MFN applied tariff, trade-weighted average, all products",
     True, "lowest average tariff"),
    ("peaks", "all", "mfn_applied_share_above_15pct",
     f"Share of subheadings with an applied duty above {PEAK}% (international peaks)", True, "fewest peaks"),
    ("binding", "all", "binding_coverage", "Share of subheadings with a WTO binding", False,
     "most subheadings bound"),
]
ranks = {}
for key, scope, measure, label, lower, meaning in RANKED:
    d = one_per_economy(scope, measure)
    info = c.rank_info(d["value"], c.FOCUS, lower_is_better=lower)
    yrs = d["year"].dropna().astype(int).value_counts().sort_index()
    info.update({"label": label, "meaning": meaning, "lower_is_better": lower, "scope": scope, "measure": measure,
                 "sen_year": None if pd.isna(d.loc[c.FOCUS, "year"]) else int(d.loc[c.FOCUS, "year"]),
                 "years": {str(k): int(v) for k, v in yrs.items()},
                 "peers": {p: float(d.loc[p, "value"]) for p in PEERS if p in d.index}})
    if key == "applied_all":
        tied = d[d["value"].round(6) == round(info["value"], 6)].index.tolist()
        info["tied_isos"] = sorted(tied)
        info["tied_names"] = [NAMES.get(i, i) for i in sorted(tied, key=lambda i: NAMES.get(i, i))]
        info["n_eun"] = int("EUN" in d.index)
        bound = one_per_economy("all", "binding_coverage")
        info["no_binding_isos"] = sorted(set(d.index) - set(bound.index))
        info["n_no_binding"] = len(info["no_binding_isos"])
        info["missing_ssa"] = sorted(c.ssa_isos() - set(d.index))
    if key == "applied_tw":
        # dated as the WTO profile dates it (the tariff year), with the import-weight year beside it (tw_years_of)
        info["sen_year"], info["import_year"] = tw_years_of(c.FOCUS)
        info["year_label"] = tw_label(c.FOCUS)
        info["import_years"] = info.pop("years")
    ranks[key] = info

ra = ranks["applied_all"]
ecowas_like = [i for i in ra["tied_isos"] if i in c.ssa_isos()]
non_ssa_tied = [i for i in ra["tied_isos"] if i not in c.ssa_isos()]

# economies of the 15 ECOWAS/WAEMU profiles that are NOT at the common rate
fq_isos = sorted(fq["iso3"].unique())
appl = one_per_economy("all", "mfn_applied_simple_avg")
off_cet = [i for i in fq_isos if round(float(appl.loc[i, "value"]), 6) != round(ra["value"], 6)]

# ------------------------------------------------------------------ chart: s7-tariff-peers
CID = "s7-tariff-peers"
cats = [("all", "mfn_applied_simple_avg", "Simple average, all products"),
        ("ag", "mfn_applied_simple_avg", "Simple average, agricultural products"),
        ("nonag", "mfn_applied_simple_avg", "Simple average, non-agricultural products"),
        ("all", "mfn_applied_trade_weighted_avg", "Trade-weighted average, all products")]
series, peer_vals = [], {}
for iso in PEERS:
    ys = [val(iso, s, m) for s, m, _ in cats]
    peer_vals[iso] = ys
    series.append({"name": NAMES[iso], "iso3": iso, "x": [x for _, _, x in cats], "y": ys})
ssa_med, ssa_n = [], []
for s, m, _ in cats:
    d = one_per_economy(s, m)["value"]
    d = d[d.index.isin(c.ssa_isos())]
    ssa_med.append(float(d.median()))
    ssa_n.append(int(len(d)))
series.append({"name": "Sub-Saharan Africa, median (our calculation)", "iso3": c.SSA_CODE,
               "x": [x for _, _, x in cats], "y": ssa_med})
ap_year = year_of(c.FOCUS, "all", "mfn_applied_simple_avg")
tw_tariff_years = {iso: tw_years_of(iso)[0] for iso in PEERS}
tw_import_years = {iso: tw_years_of(iso)[1] for iso in PEERS}
assert set(tw_tariff_years.values()) == {ap_year}, f"peers' weighted-average tariff years {tw_tariff_years} are not {ap_year}"
_by_imp: dict[int, list[str]] = {}
for iso in PEERS:  # Senegal first, so its group leads and its label reads as on the other charts and pages
    _by_imp.setdefault(tw_import_years[iso], []).append(NAMES[iso])
_imp_groups = list(_by_imp.items())
tw_years_txt = (f"{tw_label(c.FOCUS)} for {c.names_list(_imp_groups[0][1])}"
                + "".join(f", and by {y} imports for {c.names_list(n)}" for y, n in _imp_groups[1:]))
tw = {iso: peer_vals[iso][3] for iso in PEERS}
same_simple = all(peer_vals[i][:3] == peer_vals[c.FOCUS][:3] for i in PEERS)
assert same_simple, "peers no longer share the same applied simple averages"
peers_txt = c.names_list([NAMES[i] for i in PEERS[1:]])
c.write_chart({
    "id": CID,
    "title": f"Average MFN applied tariff, Senegal and peers, {ap_year}",
    "subtitle": f"Simple averages are identical because all {c.word(len(PEERS))} apply the ECOWAS common external tariff",
    "type": "bar",
    "x_label": "Tariff measure",
    "y_label": "MFN applied tariff, % (average over tariff subheadings)",
    "units": "percent",
    "data": {"series": series},
    "sources": [src_summary, src_trade, src_regions],
    "note": (f"MFN applied duties from the WTO {WTP}. Simple average = unweighted mean over HS "
             f"six-digit subheadings, {ap_year}. Trade-weighted average = HS six-digit averages weighted by import "
             f"values: {tw_years_txt}. The WTO's country profiles date it by the tariff year and give the import year "
             f"on a separate line. Agricultural products follow "
             f"the WTO Agreement on Agriculture definition. Sub-Saharan Africa = median of the World Bank's Sub-Saharan "
             f"economies with a value ({ssa_n[0]} for simple averages, {ssa_n[3]} for the trade-weighted average), our "
             f"calculation, because the WTO publishes no regional figure. Rank: 1 = lowest simple average. Economies "
             f"with the same average share the best rank of their group. N = {ra['global_n']} economies with an applied "
             f"average in the {WTP}, the European Union counted once as the WTO does."),
    "takeaway": (f"Senegal, {peers_txt} all charge the same {c.pct(ra['value'])} average MFN tariff because they apply "
                 f"one common ECOWAS tariff. Only the trade-weighted averages differ ({c.names_list([f'{NAMES[i]} {c.pct(tw[i])}' for i in PEERS])}), "
                 f"because each country imports a different mix of goods."),
    "rubric_rows": ["7.1"],
    "script": SCRIPT,
    "peer_switcher": False,
    "rank": {"global": ra["global"], "global_n": ra["global_n"], "regional": ra["regional"],
             "regional_n": ra["regional_n"], "year": ra["sen_year"],
             "index": "MFN applied simple average tariff, all products (1 = lowest)"},
})

# ------------------------------------------------------------------ chart: s7-bound-applied
CID = "s7-bound-applied"
band = {}
for scope in ("ag", "nonag"):
    a = fq[(fq["iso3"] == c.FOCUS) & (fq["scope"] == scope) & (fq["series"] == "applied_lines")]
    b = fq[(fq["iso3"] == c.FOCUS) & (fq["scope"] == scope) & (fq["series"] == "bound_lines")]
    m = fq[(fq["iso3"] == c.FOCUS) & (fq["scope"] == scope) & (fq["series"] == "imports")]
    band[scope] = {"applied": a.set_index("bin")["value"].to_dict(), "bound": b.set_index("bin")["value"].to_dict(),
                   "imports": m.set_index("bin")["value"].to_dict(),
                   "applied_year": int(a["year"].dropna().iloc[0]), "imports_year": int(m["year"].dropna().iloc[0])}
sen_bound_max = val(c.FOCUS, "all", "bound_max_duty")
sen_applied_max = val(c.FOCUS, "all", "mfn_applied_max_duty")
sen_cov = val(c.FOCUS, "all", "binding_coverage")
assert sen_cov == 100 and sen_applied_max > sen_bound_max, "the applied-above-bound logic no longer holds"

# CET bands (from the WTO review via the brief) mapped to the WTO duty ranges of the profile. The mapping is
# only used if it is exact: one band per range, the same number of distinct applied rates, the same maximum,
# and nothing in the ranges between bands.
bands = BF["cet_bands_block"]["values"]["bands"]
rates = [b["rate"] for b in bands]
RANGES = [b for b in band["ag"]["applied"] if b != "nav"]


def wto_bin(rate: float) -> str:
    if rate == 0:
        return "duty_free"
    hits = [b for b in RANGES if b != "duty_free" and bin_edges(b)[0] < rate <= bin_edges(b)[1]]
    if len(hits) != 1:
        raise ValueError(f"rate {rate} falls in {hits}")
    return hits[0]


band_bins = [wto_bin(r) for r in rates]
assert len(set(band_bins)) == len(rates), "two CET bands fall in one WTO duty range"
assert int(val(c.FOCUS, "all", "mfn_applied_n_distinct_rates")) == len(rates), "applied rates no longer match the CET bands"
assert val(c.FOCUS, "all", "mfn_applied_max_duty") == max(rates)
for s in ("ag", "nonag"):
    stray = {b: v for b, v in band[s]["applied"].items() if b not in band_bins and v not in (0, 0.0)}
    assert not stray, f"{s}: applied subheadings outside the CET bands {stray}"
    assert abs(sum(band[s]["applied"].values()) - 100) < 0.5, f"{s}: applied shares do not add to 100"
# Every subheading is bound at or below sen_bound_max, so a subheading in a band above it is above its binding.
above_bins = [wto_bin(r) for r in rates if r > sen_bound_max]
top_range = above_bins[0]
above = {s: sum(band[s]["applied"].get(b, 0) for b in above_bins) for s in band}
above_imp = {s: sum(band[s]["imports"].get(b, 0) for b in above_bins) for s in band}
rows = []
for iso in PEERS:
    cov = val(iso, "all", "binding_coverage")
    bavg, bmax = val(iso, "all", "bound_simple_avg"), val(iso, "all", "bound_max_duty")
    aavg, amax = val(iso, "all", "mfn_applied_simple_avg"), val(iso, "all", "mfn_applied_max_duty")
    peaks = val(iso, "all", "mfn_applied_share_above_15pct")
    if cov >= 100 and iso == c.FOCUS:
        what = (f"Every subheading has a WTO ceiling, at most {c.pct(bmax, 0)}. The common tariff's {c.pct(amax, 0)} "
                f"band breaks it on {c.pct(above['ag'])} of agricultural and {c.pct(above['nonag'])} of "
                f"non-agricultural subheadings.")
    else:
        what = f"{c.pct(100 - cov)} of subheadings have no WTO ceiling at all."
    rows.append([NAMES[iso], iso, cov, bavg, bmax, aavg, amax, peaks, what])
c.write_chart({
    "id": CID,
    "title": "Bound versus applied tariffs, Senegal and peers",
    "type": "table",
    "units": "percent (shares of HS six-digit subheadings, or duty rates)",
    "data": {"columns": ["Economy", "ISO3", "Subheadings with a WTO binding (%)", "Bound duty, simple average (%)",
                         "Highest bound duty (%)", f"MFN applied duty, simple average {ap_year} (%)",
                         "Highest applied duty (%)", f"Applied subheadings above {PEAK}% (%)", "What the binding means"],
             "rows": rows},
    "sources": [src_summary] + [prof[i] for i in PEERS] + [src_w2, src_w3],
    "note": (f"Bound duty = the ceiling a country promised in the WTO. Applied = what it charges today. Bound averages "
             f"cover bound subheadings only, so they compare poorly across countries with different binding coverage. "
             f"Applied rates above {PEAK}% are what the WTO calls international peaks "
             f"({BF['intl_peak_def']['cite_text'][0]}). The {c.pct(sen_applied_max, 0)} "
             f"subheadings sit in the WTO's {bin_label(top_range)} applied range ({band['ag']['applied_year']}), which "
             f"in Senegal holds only the common tariff's top rate (see s7-cet-bands). Shares are pro rata shares of HS six-digit "
             f"subheadings, and the WTO warns that bound and applied schedules use different nomenclatures. The WTO's "
             f"last review counted {BF['bound_range']['values']['lines']} tariff lines applied above the binding "
             f"({BF['bound_range']['cite_text'][0]})."),
    "takeaway": (f"Senegal is the only one of the {c.word(len(PEERS))} with every tariff line bound, at no more than "
                 f"{c.pct(sen_bound_max, 0)}. The common tariff's {c.pct(sen_applied_max, 0)} top band therefore puts "
                 f"{c.pct(above['ag'])} of its agricultural and {c.pct(above['nonag'])} of its non-agricultural "
                 f"subheadings above its own WTO ceiling."),
    "rubric_rows": ["7.1"],
    "script": SCRIPT,
})

# ------------------------------------------------------------------ chart: s7-cet-bands
CID = "s7-cet-bands"
xs = [f"{b['rate']}% ({b['goods']})" for b in bands]
yr_a, yr_m = band["ag"]["applied_year"], band["ag"]["imports_year"]
cet_series = [
    {"name": f"Agricultural subheadings, {yr_a} (% of subheadings)", "iso3": c.FOCUS, "x": xs,
     "y": [band["ag"]["applied"].get(b, 0.0) for b in band_bins]},
    {"name": f"Non-agricultural subheadings, {yr_a} (% of subheadings)", "iso3": c.FOCUS, "x": xs,
     "y": [band["nonag"]["applied"].get(b, 0.0) for b in band_bins]},
    {"name": f"Agricultural imports, {yr_m} (% of import value)", "iso3": c.FOCUS, "x": xs,
     "y": [band["ag"]["imports"].get(b, 0.0) for b in band_bins]},
    {"name": f"Non-agricultural imports, {yr_m} (% of import value)", "iso3": c.FOCUS, "x": xs,
     "y": [band["nonag"]["imports"].get(b, 0.0) for b in band_bins]},
]
top = max(rates)
top_bin = wto_bin(top)
cet_start = BF["cet_start"]["values"]["date"]
mode_ag = xs[max(range(len(bands)), key=lambda i: band["ag"]["applied"].get(band_bins[i], 0))]
c.write_chart({
    "id": CID,
    "title": f"Senegal's tariff by ECOWAS common external tariff band, {yr_a}",
    "subtitle": f"The top band ({top}%) is above Senegal's {c.pct(sen_bound_max, 0)} WTO ceiling",
    "type": "bar",
    "x_label": "Common external tariff band (duty rate and the goods it covers)",
    "y_label": "Share, % of subheadings or of import value",
    "units": "percent",
    "data": {"series": cet_series},
    "sources": [prof[c.FOCUS], src_w3, src_summary],
    "note": (f"The ECOWAS common external tariff took effect on {cet_start} with {len(rates)} bands "
             f"({c.names_list([f'{r}%' for r in rates])}) ({BF['cet_bands_block']['cite_text'][0]}, and "
             f"{BF['cet_start']['cite_text'][0]} for the start date). The WTO profile reports shares "
             f"by duty range ({c.names_list([bin_label(b) for b in band_bins])}). Senegal has exactly "
             f"{len(rates)} distinct applied rates and a maximum of {top}%, and the ranges between bands are empty, so "
             f"each range holds one band and we label it with that band. Shares of subheadings are pro rata shares of "
             f"HS six-digit subheadings ({yr_a}). Import shares use {yr_m} import values. Every subheading is bound at "
             f"no more than {c.pct(sen_bound_max, 0)}, so all of the {top}% band is above the binding."),
    "takeaway": (f"The largest group of agricultural subheadings "
                 f"({c.pct(max(band['ag']['applied'].get(b, 0) for b in band_bins))}) is in the "
                 f"{mode_ag.split(' (')[0]} band. The {top}% top band, which "
                 f"breaks Senegal's {c.pct(sen_bound_max, 0)} WTO ceiling, covers {c.pct(above['ag'])} of agricultural "
                 f"subheadings and {c.pct(above_imp['ag'])} of agricultural import value, but only "
                 f"{c.pct(above['nonag'])} of non-agricultural subheadings."),
    "rubric_rows": ["7.1", "7.3"],
    "script": SCRIPT,
})

# ------------------------------------------------------------------ chart: s7-tariff-ranks
CID = "s7-tariff-ranks"
rk_rows = []
for key, *_ in RANKED:
    r = ranks[key]
    yr = r.get("year_label") or (r["sen_year"] if r["sen_year"] else "WTO schedule (no year)")
    rk_rows.append([r["label"], str(yr), c.pct(r["value"]), c.of(r["global"], r["global_n"]),
                    c.of(r["regional"], r["regional_n"]),
                    f"{r['global_tie']} worldwide, {r['regional_tie']} in the region",
                    f"1 = {r['meaning']}", c.pct(r["median_all"]), c.pct(r["median_ssa"])])
yrs_all = ra["years"]
c.write_chart({
    "id": CID,
    "title": "Senegal's tariff ranks, worldwide and in Sub-Saharan Africa",
    "type": "table",
    "units": "percent and rank (1 = best as stated in each row)",
    "data": {"columns": ["Measure", "Year", "Senegal", "Global rank (of N)", "Sub-Saharan Africa rank (of N)",
                         "Economies with Senegal's exact value", "Rank 1 means", "Median, all economies",
                         "Median, Sub-Saharan Africa"],
             "rows": rk_rows},
    "sources": [src_summary, src_trade, src_regions],
    "note": (f"Ranks over every economy in the WTO {WTP} with a value. For the simple average that "
             f"is {ra['global_n']} economies, with the latest year {c.names_list([f'{v} in {k}' for k, v in sorted(yrs_all.items(), reverse=True)])}. "
             f"The European Union is one WTO member, so it counts once and its member states are not listed. "
             f"{ra['n_no_binding']} of the {ra['global_n']} have no WTO bound schedule in the file. Sub-Saharan Africa = "
             f"the World Bank's Sub-Saharan economies with a value ({ra['regional_n']} of {ra['n_ssa_region']}). Values "
             f"are published to one decimal. Economies with the same value share the best rank of their group, and the "
             f"group's size is shown. Every ECOWAS member on the common tariff has the same simple averages, so ties are "
             f"large. Medians are our calculation."),
    "takeaway": (f"Senegal's {c.pct(ra['value'])} average tariff ranks {c.of(ra['global'], ra['global_n'])} worldwide "
                 f"and {c.of(ra['regional'], ra['regional_n'])} in Sub-Saharan Africa (1 = lowest), a rank it shares "
                 f"with {ra['global_tie'] - 1} other economies that apply the same rate. It is "
                 f"{'above' if ra['value'] > ra['median_all'] else 'at or below'} the global median of "
                 f"{c.pct(ra['median_all'])} and "
                 f"{'equal to' if round(ra['value'], 6) == round(ra['median_ssa'], 6) else ('above' if ra['value'] > ra['median_ssa'] else 'below')} "
                 f"the Sub-Saharan median. Weighted by what it imports, its tariff is "
                 f"{c.pct(ranks['applied_tw']['value'])}, "
                 f"{'below' if ranks['applied_tw']['value'] < ranks['applied_tw']['median_ssa'] else 'above'} the "
                 f"regional median of {c.pct(ranks['applied_tw']['median_ssa'])} "
                 f"({c.of(ranks['applied_tw']['regional'], ranks['applied_tw']['regional_n'])} in the region)."),
    "rubric_rows": ["7.1"],
    "script": SCRIPT,
    "rank": {"global": ra["global"], "global_n": ra["global_n"], "regional": ra["regional"],
             "regional_n": ra["regional_n"], "year": ra["sen_year"],
             "index": "MFN applied simple average tariff, all products (1 = lowest)"},
})

# ------------------------------------------------------------------ chart: s7-market-access
CID = "s7-market-access"
fa = df_faced[df_faced["iso3"] == c.FOCUS].copy()
fa["after_pref"] = fa["mfn_avg_weighted"] - fa["pref_margin_weighted"]
fa = fa.sort_values(["scope", "rank"])
scope_name = {"ag": "Agricultural", "nonag": "Non-agricultural"}
ma_rows = []
for _, r in fa.iterrows():
    ma_rows.append([r["market"], scope_name[r["scope"]], str(int(r["year"])), c.fmt(r["bilateral_imports_musd"], 0),
                    c.fmt(r["mfn_avg_weighted"]), c.fmt(r["pref_margin_weighted"]), c.fmt(r["after_pref"]),
                    c.fmt(r["duty_free_value_pct"])])
w = fa["bilateral_imports_musd"]
mfn_w = float((fa["mfn_avg_weighted"] * w).sum() / w.sum())
after_w = float((fa["after_pref"] * w).sum() / w.sum())
df_w = float((fa["duty_free_value_pct"] * w).sum() / w.sum())
total_m = float(w.sum())
n_pairs = len(fa)
n_top = int(fa["rank"].max())
ma_rows.append([f"All {n_pairs} market and product pairs", "Weighted by Senegal's exports", "", c.fmt(total_m, 0),
                c.fmt(mfn_w), c.fmt(mfn_w - after_w), c.fmt(after_w), c.fmt(df_w)])
faced_top5 = val(c.FOCUS, "all", "tariff_faced_weighted_top5")
top_nonag = fa[(fa["scope"] == "nonag")].iloc[0]
top_ag = fa[(fa["scope"] == "ag")].iloc[0]
c.write_chart({
    "id": CID,
    "title": f"Duties Senegal's exports face in its top {n_top} markets for each product group",
    "type": "table",
    "units": "US$ million and percent",
    "data": {"columns": ["Market", "Products", "Year", "Senegal's exports to it (US$ million)",
                         "Market's MFN duty, trade-weighted (%)", "Preference margin (points)",
                         "Duty after preferences (%)", "Export value entering duty-free (%)"],
             "rows": ma_rows},
    "sources": [prof[c.FOCUS], src_trade],
    "note": (f"WTO {WTP}, part B (exports to major markets, as reported by each importing market, "
             "latest year available). MFN duty = the market's normal duty on these goods, weighted by Senegal's "
             "exports. Preference margin = how much lower the best duty Senegal can use is, for example under ECOWAS, "
             "the EU's Everything But Arms scheme or other schemes for least developed countries. Duty after preferences "
             f"= MFN duty minus the margin, our calculation. The last row weights the {n_pairs} market and product "
             f"pairs by export value, our calculation. The WTO's own figure for the duty faced in the top {n_top} "
             f"markets, all products, is {c.pct(faced_top5)}."),
    "takeaway": (f"Preferences do most of the work for Senegal's exporters. In its top markets the normal MFN duty would "
                 f"average about {c.pct(mfn_w)}, but after preferences Senegal pays about {c.pct(after_w)}, and "
                 f"{c.pct(df_w, 0)} of the value enters duty-free. {top_nonag['market']}, the top non-agricultural "
                 f"market, takes everything duty-free under regional free trade."),
    "rubric_rows": ["7.2", "7.1"],
    "script": SCRIPT,
})

# ------------------------------------------------------------------ facts
facts = {
    "wto": {"member_since": wto_date, "gatt_since": gatt_date, "quote": wto_quote, "profile_year": member_since_profile,
            "ldc_quote": BF["ldc"]["quote"], "source": src_wto_member},
    "applied_year": ap_year, "peak_line": PEAK, "n_cet_bands": len(rates),
    "ranks": ranks,
    "ecowas_tied": ecowas_like, "non_ssa_tied": non_ssa_tied, "off_cet": off_cet,
    "off_cet_values": {i: float(appl.loc[i, "value"]) for i in off_cet},
    "off_cet_years": {i: int(appl.loc[i, "year"]) for i in off_cet},
    "peers": {iso: dict(zip(["all", "ag", "nonag", "tw"], peer_vals[iso])) for iso in PEERS},
    "tw_tariff_years": tw_tariff_years, "tw_import_years": tw_import_years,
    "tw_labels": {iso: tw_label(iso) for iso in PEERS},
    "ssa_median": dict(zip(["all", "ag", "nonag", "tw"], ssa_med)), "ssa_median_n": dict(zip(["all", "ag", "nonag", "tw"], ssa_n)),
    "bound": {"coverage": sen_cov, "max": sen_bound_max, "avg": val(c.FOCUS, "all", "bound_simple_avg"),
              "applied_max": sen_applied_max, "gap_avg": val(c.FOCUS, "all", "bound_simple_avg") - ra["value"]},
    "above_binding": {"ag": above["ag"], "nonag": above["nonag"], "imports_ag": above_imp["ag"],
                      "imports_nonag": above_imp["nonag"], "year": yr_a, "imports_year": yr_m,
                      "lines_2017": int(BF["bound_range"]["values"]["lines"])},
    "peaks": {"all": val(c.FOCUS, "all", "mfn_applied_share_above_15pct"),
              "ag": val(c.FOCUS, "ag", "mfn_applied_share_above_15pct"),
              "nonag": val(c.FOCUS, "nonag", "mfn_applied_share_above_15pct"),
              "national_nonag": val(c.FOCUS, "nonag", "mfn_applied_share_above_3x_avg"),
              "duty_free_lines": val(c.FOCUS, "all", "mfn_applied_duty_free_share")},
    "cet": {"bands": bands, "start": cet_start, "mode_ag": mode_ag},
    "market_access": {"mfn_weighted": mfn_w, "after_pref": after_w, "duty_free_value": df_w, "total_musd": total_m,
                      "faced_top5_wto": faced_top5, "top_nonag": top_nonag["market"],
                      "top_nonag_musd": float(top_nonag["bilateral_imports_musd"]), "top_nonag_year": int(top_nonag["year"]),
                      "top_ag": top_ag["market"], "top_ag_musd": float(top_ag["bilateral_imports_musd"]),
                      "top_ag_mfn": float(top_ag["mfn_avg_weighted"]), "top_ag_df": float(top_ag["duty_free_value_pct"])},
}
c.write_facts("tariffs", facts)
c.write_pending("tariffs", SCRIPT)
print(f"tariffs: applied {ra['value']} rank {ra['global']}/{ra['global_n']} (tie {ra['global_tie']}), "
      f"SSA {ra['regional']}/{ra['regional_n']} (tie {ra['regional_tie']}), off-CET {off_cet}")
