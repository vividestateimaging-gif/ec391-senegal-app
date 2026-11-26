"""Rubric 7.5 (BITs in force: how many, which partners).

Inputs: data/clean/policy_bits.csv (UNCTAD IIA Navigator, saved 2026-11-08 from Cayden's browser, MANIFEST row
task A3-cayden-browser, 44 rows: 29 BITs and 15 treaties with investment provisions), policy_agreements.csv
(AfCFTA member list, DESTA), fdi_by_source.csv (read only: Senegal's official inward FDI positions by source, to
check which investors have a BIT), regions.csv, analysis/s7/facts/brief.json (2017 WTO count, UNCTAD WIR notes).
Charts: s7-bits-table, s7-bits-timeline, s7-bits-fdi-sources, s7-investment-provisions.
Facts: analysis/s7/facts/investment.json
Run: .venv/bin/python analysis/s7/investment.py   (after brief_facts.py)
"""
from __future__ import annotations

import re

import pandas as pd

import common as c

SCRIPT = "analysis/s7/investment.py"
NAMES = c.names()
BRIEF = c.read_facts("brief")
BF = BRIEF["facts"]
BS = BRIEF["sources"]

b = c.load("policy_bits.csv", dtype=str)
SRC_IIA = c.clean_source(b, "UNCTAD Investment Policy Hub, International Investment Agreements Navigator, Senegal")

# the manifest must hold the real row for this file (A3-cayden-browser, 44 rows), not only the stale T1.5 header row
mrows = c.manifest_rows("data/clean/policy_bits.csv")
real = mrows[(mrows["url"] == SRC_IIA["url"]) & (mrows["rows"] == str(len(b)))]
assert len(real) == 1, f"no manifest row with {len(b)} rows and the IIA Navigator URL for policy_bits.csv"
stale = mrows[mrows["rows"] == "0"]
MANIFEST_NOTE = {"real_task": real.iloc[0]["task"], "real_retrieved": real.iloc[0]["retrieved"],
                 "stale_rows": int(len(stale)), "stale_task": stale.iloc[0]["task"] if len(stale) else None}

reg = c.regions()
REGION = dict(zip(reg["iso3"], reg["region"]))
ALIAS = {"Egypt": "EGY", "Korea, Republic of": "KOR", "Taiwan Province of China": "TWN", "Türkiye": "TUR",
         "United States of America": "USA"}
BY_NAME = dict(zip(reg["country"], reg["iso3"]))


def iso_of(partner: str) -> str:
    if partner in ALIAS:
        return ALIAS[partner]
    if partner in BY_NAME:
        return BY_NAME[partner]
    raise KeyError(f"no ISO3 for BIT partner {partner!r}")


bits = b[b["agreement_type"] == "BIT"].copy()
tips = b[b["agreement_type"] == "TIP"].copy()
bits["iso3"] = bits["partner"].map(iso_of)
bits["signed"] = pd.to_datetime(bits["date_signed"])
bits["in_force"] = pd.to_datetime(bits["date_in_force"], errors="coerce")
bits["in_force_flag"] = bits["status"] == "In force"
assert set(bits["status"]) <= {"In force", "Signed (not in force)"}, set(bits["status"])
assert bits["date_terminated"].isna().all(), "a BIT has a termination date, the counts below assume none"
assert (bits["in_force_flag"] == bits["in_force"].notna()).all(), "status and in-force date disagree"
n_bits = len(bits)
n_in = int(bits["in_force_flag"].sum())
n_signed_only = n_bits - n_in
n_partners = bits["iso3"].nunique()
multi = bits.groupby("iso3").size()
multi = {NAMES.get(i, i): int(v) for i, v in multi[multi > 1].items()}
n_tips = len(tips)
tip_status = tips["status"].value_counts().to_dict()

# AfCFTA parties (DESTA's latest AfCFTA member list) among BIT partners
ag = c.load("policy_agreements.csv", dtype={"desta_number": str, "base_treaty": str})
afc = ag[ag["base_treaty"] == "988"].sort_values("n_members").iloc[-1]
afc_members = set(str(afc["members_iso3"]).split(";"))
bits["afcfta"] = bits["iso3"].isin(afc_members)
afc_in = bits[bits["afcfta"] & bits["in_force_flag"]]
afc_all = bits[bits["afcfta"]]
inv_protocol = tips[tips["short_title"].str.startswith("AfCFTA Protocol on Investment")].iloc[0]

# ------------------------------------------------------------------ chart: s7-bits-table
CID = "s7-bits-table"
t = bits.sort_values(["in_force_flag", "signed"], ascending=[False, False])
rows = []
for _, r in t.iterrows():
    lag = None if pd.isna(r["in_force"]) else round((r["in_force"] - r["signed"]).days / 365.25, 1)
    region = REGION.get(r["iso3"]) or "No World Bank region"
    rows.append([NAMES.get(r["iso3"], r["partner"]), r["iso3"], region, c.iso_date(r["date_signed"]),
                 c.iso_date(r["date_in_force"]) if pd.notna(r["date_in_force"]) else "Not in force",
                 r["status"].replace("Signed (not in force)", "Signed, not in force"),
                 c.fmt(lag) if lag is not None else "n/a"])
inf = bits[bits["in_force_flag"]]
by_region = inf.assign(region=inf["iso3"].map(lambda i: REGION.get(i) or "No World Bank region"))["region"].value_counts()
top_region, top_region_n = by_region.index[0], int(by_region.iloc[0])
top_region_txt = top_region.replace("&", "and")
median_signed = int(inf["signed"].dt.year.median())
n_old = int((inf["signed"].dt.year <= median_signed).sum())
last_signed = bits.sort_values("signed").iloc[-1]
last_in = inf.sort_values("in_force").iloc[-1]
lags = (inf["in_force"] - inf["signed"]).dt.days / 365.25
c.write_chart({
    "id": CID,
    "title": f"Senegal's bilateral investment treaties: {n_bits} signed, {n_in} in force",
    "type": "table",
    "units": "dates and years",
    "data": {"columns": ["Partner", "ISO3", "World Bank region", "Signed", "In force since", "Status",
                         "Years from signing to entry into force"],
             "rows": rows},
    "sources": [SRC_IIA, c.manifest_source("data/raw/wdi/country_metadata.json",
                                           "World Bank country metadata (regions) via data/clean/regions.csv")],
    "note": (f"Every bilateral investment treaty (BIT) the UNCTAD IIA Navigator lists for Senegal, saved on "
             f"{c.iso_date(SRC_IIA['retrieved'])}. {c.names_list([f'{k} has {v} treaties' for k, v in multi.items()])}, "
             f"so the {n_bits} BITs cover {n_partners} partners. None has been terminated. Taiwan, China "
             f"has no World Bank region. The WTO's last review counted {BF['bits_2017']['values']['signed']} BITs "
             f"signed and {BF['bits_2017']['values']['in_force']} in force in {BF['bits_2017']['values']['asof']} "
             f"({BF['bits_2017']['cite_text'][0]}), but UNCTAD's current list dates all {n_in} entries into force to "
             f"{last_in['in_force'].year} or earlier, so the gap reflects UNCTAD updating its records, not new treaties."),
    "takeaway": (f"Senegal has {n_in} BITs in force out of {n_bits} signed. {top_region_n} of the {n_in} in force are "
                 f"with countries in the World Bank's {top_region_txt} region, {n_old} were signed in {median_signed} or "
                 f"earlier, and Senegal has not signed a new BIT since {last_signed['signed'].year} "
                 f"({NAMES.get(last_signed['iso3'])}, not in force)."),
    "rubric_rows": ["7.5"],
    "script": SCRIPT,
})

# ------------------------------------------------------------------ chart: s7-bits-timeline
CID = "s7-bits-timeline"
end_year = int(str(SRC_IIA["retrieved"])[:4])
start_year = int(bits["signed"].dt.year.min())
years = list(range(start_year, end_year + 1))
cum_signed = [int((bits["signed"].dt.year <= y).sum()) for y in years]
cum_in = [int((bits["in_force"].dt.year <= y).sum()) for y in years]
by_decade = bits.assign(dec=(bits["signed"].dt.year // 10) * 10)["dec"].value_counts().sort_index()
busiest = int(by_decade.idxmax())
busiest_n = int(by_decade.max())
c.write_chart({
    "id": CID,
    "title": f"Bilateral investment treaties signed and in force, {start_year} to {end_year}",
    "type": "line",
    "x_label": "Year",
    "y_label": "Number of BITs (cumulative)",
    "units": "count of treaties",
    "data": {"series": [
        {"name": "Signed (cumulative)", "iso3": c.FOCUS, "x": years, "y": cum_signed},
        {"name": "In force (cumulative, by year of entry into force)", "iso3": c.FOCUS, "x": years, "y": cum_in},
    ]},
    "sources": [SRC_IIA],
    "note": (f"Counts of BITs by year of signature and by year of entry into force, from the UNCTAD IIA Navigator "
             f"list saved on {c.iso_date(SRC_IIA['retrieved'])}. No BIT has been terminated, so in-force counts never "
             f"fall. The gap between the lines is treaties signed but never ratified ({n_signed_only} today). The "
             f"median BIT in force took {c.fmt(float(lags.median()))} years to go from signature to entry into force."),
    "takeaway": (f"Senegal signed more BITs in the {busiest}s than in any other decade ({busiest_n} of {n_bits}) and has "
                 f"signed none since {last_signed['signed'].year}. The last one to enter into force was with "
                 f"{NAMES.get(last_in['iso3'])} in {last_in['in_force'].year}."),
    "rubric_rows": ["7.5"],
    "script": SCRIPT,
})

# ------------------------------------------------------------------ chart: s7-bits-fdi-sources
CID = "s7-bits-fdi-sources"
f = c.load("fdi_by_source.csv")
off = f[(f["iso3"] == c.FOCUS) & (f["measure"] == "inward_position")
        & (f["data_type"] == "official (reported by the economy itself)")]
fy = int(off["year"].max())
off = off[off["year"] == fy]
world = float(off[off["counterpart_type"] == "world total"]["value"].iloc[0])
unspec = off[off["counterpart_type"].str.startswith("not specified")]
unspec_share = 100 * float(unspec["value"].sum()) / world
eco = off[off["counterpart_type"] == "economy"].copy()
assert not eco["counterpart_iso3"].duplicated().any(), "duplicate source economies in the official positions"
eco = eco.sort_values("value", ascending=False)
TOPN = 10
top = eco.head(TOPN).copy()
top["share"] = 100 * top["value"] / world


def bit_status(iso: str) -> str:
    d = bits[bits["iso3"] == iso]
    if d.empty:
        return "No BIT"
    if d["in_force_flag"].any():
        r = d[d["in_force_flag"]].iloc[0]
        return f"In force since {r['in_force'].year}"
    yrs = c.names_list([str(y) for y in sorted(d["signed"].dt.year)])
    return f"Signed in {yrs}, not in force"


rows = []
for _, r in top.iterrows():
    iso = r["counterpart_iso3"]
    rows.append([NAMES.get(iso, r["counterpart"]), iso, c.fmt(r["value"], 0), c.fmt(r["share"]), bit_status(iso)])
top["bit_in"] = top["counterpart_iso3"].map(lambda i: bits[(bits["iso3"] == i) & bits["in_force_flag"]].shape[0] > 0)
n_cov = int(top["bit_in"].sum())
share_cov = float(top.loc[top["bit_in"], "share"].sum())
share_top = float(top["share"].sum())
no_bit = [NAMES.get(i, i) for i in top.loc[top["counterpart_iso3"].map(lambda i: bits[bits["iso3"] == i].empty), "counterpart_iso3"]]
second = top.iloc[1]
second_name = NAMES.get(second["counterpart_iso3"], second["counterpart"])
others_no_bit = [x for x in no_bit if x != second_name]
SRC_FDI = c.manifest_source("data/raw/imf/imf_dip_SEN_all_indicators.csv",
                            "IMF Direct Investment Positions (formerly CDIS), Senegal's inward positions by source economy")
c.write_chart({
    "id": CID,
    "title": f"Do Senegal's biggest investors have a BIT? Top {TOPN} sources of FDI stock, {fy}",
    "type": "table",
    "units": "US$ million, percent and treaty status",
    "data": {"columns": ["Source economy", "ISO3", f"Inward FDI stock from it, end {fy} (US$ million)",
                         "Share of Senegal's inward FDI stock (%)", "BIT with Senegal"],
             "rows": rows},
    "sources": [s for s in (SRC_FDI, SRC_IIA) if s],
    "note": (f"FDI stock by source economy as reported by Senegal itself to the IMF (official data, end {fy}), from "
             f"data/clean/fdi_by_source.csv, the file section 6 uses. Shares are of the total of "
             f"{c.fmt(world, 0)} million US dollars, our calculation. {c.pct(unspec_share, 0)} of the stock has no "
             f"source economy (not specified or confidential). Sources are immediate investors, so a holding company "
             f"in one country can channel money from another. BIT status from the UNCTAD IIA Navigator. Section 6 "
             f"covers FDI itself, this table only asks whether the main investors are covered by a treaty."),
    "takeaway": (f"Only {n_cov} of Senegal's top {TOPN} investor economies, holding {c.pct(share_cov, 0)} of its FDI "
                 f"stock, have a BIT in force. "
                 + (f"{second_name}, the second-largest source in {fy} with {c.pct(second['share'], 0)} of the stock, "
                    f"has no BIT, and neither do {c.names_list(others_no_bit)}."
                    if second_name in no_bit else f"{c.names_list(no_bit)} have no BIT at all.")),
    "rubric_rows": ["7.5", "7.6"],
    "script": SCRIPT,
})

# ------------------------------------------------------------------ chart: s7-investment-provisions
CID = "s7-investment-provisions"
tips["signed"] = pd.to_datetime(tips["date_signed"])
ORDER = {"In force": 0, "Signed (not in force)": 1, "Terminated": 2}
tt = tips.assign(o=tips["status"].map(ORDER)).sort_values(["o", "signed"], ascending=[True, False])
rows = []
for _, r in tt.iterrows():
    partner = r["partner"] if pd.notna(r["partner"]) else "Regional or plurilateral"
    partner = partner.replace("EU (European Union)", "European Union")
    status = r["status"].replace("Signed (not in force)", "Signed, not in force")
    if r["status"] == "Terminated":
        status += f" on {c.iso_date(r['date_terminated'])}"
    rows.append([r["short_title"], partner, c.iso_date(r["date_signed"]),
                 c.iso_date(r["date_in_force"]) if pd.notna(r["date_in_force"]) else "Not in force", status])
yrs = BF["afcfta_protocol_bits"]["values"]["years"]
# A treaty comes "through ECOWAS, WAEMU or the African Union" when one of those blocs (or the AU's AfCFTA) is named in
# its UNCTAD title. The first version counted only titles that start with a bloc name (7) and so missed the United
# States - WAEMU TIFA (2002), in force, which Senegal is party to through WAEMU (verification report, 25 Nov 2026).
# The bloc treaties with no outside partner are the African regional ones. The rest of the in-force list is named too.
BLOC = re.compile(r"\b(?:ECOWAS|WAEMU|AU|AfCFTA)\b")
tips_in = tips[tips["status"] == "In force"].sort_values("signed")
via_bloc = tips_in[tips_in["short_title"].str.contains(BLOC)]
n_via_bloc = len(via_bloc)
african = via_bloc[via_bloc["partner"].isna()]
n_regional_in = len(african)
outside = via_bloc[via_bloc["partner"].notna()]
other_in = tips_in[~tips_in["short_title"].str.contains(BLOC)]
assert n_via_bloc + len(other_in) == len(tips_in)


def with_partner(r: pd.Series) -> str:
    """'United States - WAEMU TIFA (2002)' -> "WAEMU's 2002 trade and investment framework agreement with the United
    States"."""
    bloc = BLOC.search(r["short_title"]).group(0)
    kind = "trade and investment framework agreement" if "TIFA" in r["short_title"] else "agreement"
    try:
        partner = NAMES.get(iso_of(r["partner"]), r["partner"])
    except KeyError:
        partner = str(r["partner"]).replace("EU (European Union)", "European Union")
    the = "the " if partner.startswith(("United", "European", "Netherlands")) else ""
    return f"{bloc}'s {r['signed'].year} {kind} with {the}{partner}"


outside_txt = c.names_list([with_partner(r) for _, r in outside.iterrows()])
other_txt = c.names_list([f"the {r['short_title']}" for _, r in other_in.iterrows()])
assert tip_status.get("In force", 0) == len(tips_in)
c.write_chart({
    "id": CID,
    "title": f"Other treaties with investment provisions: {n_tips} listed by UNCTAD",
    "type": "table",
    "units": "dates and status",
    "data": {"columns": ["Treaty", "Partner", "Signed", "In force since", "Status"], "rows": rows},
    "sources": [SRC_IIA, BS["U1"]],
    "note": ("Treaties with investment provisions (TIPs) are trade or economic treaties that also contain rules on "
             "investment, as listed by the UNCTAD IIA Navigator. We count a treaty in force as coming through ECOWAS, "
             "WAEMU or the African Union when one of them, or the African Union's AfCFTA, is named in its title: "
             f"{n_regional_in} African regional treaties"
             + (f" and {outside_txt}, which Senegal is party to as a member of the bloc" if len(outside) else "")
             + f". The other {c.word(len(other_in))} in force are {other_txt}. The AfCFTA Investment Protocol, signed "
             f"but not in force, says existing BITs between its parties are to be ended within {yrs} years of the "
             f"Protocol entering into force ({BF['afcfta_protocol_bits']['cite_text'][0]})."),
    "takeaway": (f"Beyond its BITs, Senegal is party to {len(tips_in)} treaties in force with investment rules, "
                 f"{n_via_bloc} of them through ECOWAS, WAEMU or the African Union"
                 + (f", including {outside_txt}" if len(outside) else "")
                 + f". If the AfCFTA Investment Protocol takes effect, its {len(afc_in)} BITs in force with other AfCFTA "
                 f"parties ({c.names_list([NAMES.get(i, i) for i in afc_in['iso3']])}) would be phased out within {yrs} "
                 f"years."),
    "rubric_rows": ["7.5"],
    "script": SCRIPT,
})

# ------------------------------------------------------------------ facts
facts = {
    "n_bits": n_bits, "n_in_force": n_in, "n_signed_only": n_signed_only, "n_partners": n_partners, "multi": multi,
    "n_tips": n_tips, "tip_status": tip_status,
    "in_force_partners": [NAMES.get(i, i) for i in inf.sort_values("in_force")["iso3"]],
    "signed_only_partners": [NAMES.get(i, i) for i in bits[~bits["in_force_flag"]].sort_values("signed")["iso3"]],
    "in_force_list": c.list_counted([NAMES.get(i, i) for i in inf.sort_values("in_force")["iso3"]]),
    "signed_only_list": c.list_counted([NAMES.get(i, i) for i in bits[~bits["in_force_flag"]].sort_values("signed")["iso3"]]),
    "by_region_in_force": {k: int(v) for k, v in by_region.items()},
    "median_signed_in_force": median_signed, "n_signed_by_median": n_old, "top_region": top_region_txt,
    "top_region_n": top_region_n, "n_tips_regional_in_force": n_regional_in, "n_tips_via_bloc_in_force": n_via_bloc,
    "tips_via_bloc_with_outside_partner": list(outside["short_title"]), "tips_via_bloc_outside_text": outside_txt,
    "tips_other_in_force": list(other_in["short_title"]),
    "last_signed": {"partner": NAMES.get(last_signed["iso3"]), "year": int(last_signed["signed"].year)},
    "last_in_force": {"partner": NAMES.get(last_in["iso3"]), "year": int(last_in["in_force"].year)},
    "median_lag_years": float(lags.median()), "busiest_decade": busiest, "busiest_n": busiest_n,
    "wto_2017": {k: BF["bits_2017"]["values"][k] for k in ("asof", "signed", "in_force")},
    "in_force_by_2016_now": int((inf["in_force"].dt.year <= int(BF["bits_2017"]["values"]["asof"]) - 1).sum()),
    "afcfta": {"in_force_with_parties": [NAMES.get(i, i) for i in afc_in["iso3"]],
               "all_with_parties": [NAMES.get(i, i) for i in afc_all["iso3"]], "phase_out_years": yrs,
               "protocol_signed": inv_protocol["date_signed"], "protocol_status": inv_protocol["status"]},
    "fdi": {"year": fy, "world_musd": world, "top_n": TOPN, "n_covered": n_cov, "share_covered": share_cov,
            "share_top": share_top, "no_bit": no_bit, "unspecified_share": unspec_share,
            "second": NAMES.get(second["counterpart_iso3"], second["counterpart"]), "second_share": float(second["share"])},
    "manifest": MANIFEST_NOTE,
    "isds": {"year": BF["isds_2025"]["values"]["year"], "n_ldcs": BF["isds_2025"]["values"]["n"],
             "cite": BF["isds_2025"]["cite_text"]},
}
c.write_facts("investment", facts)
c.write_pending("investment", SCRIPT)
print(f"investment: {n_bits} BITs, {n_in} in force, {n_partners} partners, {n_tips} TIPs {tip_status}, "
      f"top-{TOPN} FDI with BIT in force {n_cov} ({share_cov:.1f}%), AfCFTA BITs in force {list(afc_in['iso3'])}")
