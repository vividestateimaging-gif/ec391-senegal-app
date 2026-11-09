"""Rubric 7.4 (non-tariff measures from UNCTAD TRAINS: SPS, TBT, licensing).

Inputs: data/clean/policy_ntm.csv (UNCTAD TRAINS via the World Bank WITS NTM pages: Senegal 2012, Cote d'Ivoire
2012, Ghana 2014, no data for Mali), analysis/s7/facts/brief.json (2017 WTO review on licensing, freezes, bans).
Charts: s7-ntm-chapters, s7-ntm-coverage, s7-ntm-sectors. Facts: analysis/s7/facts/ntm.json
Run: .venv/bin/python analysis/s7/ntm.py   (after brief_facts.py)
"""
from __future__ import annotations

import common as c

SCRIPT = "analysis/s7/ntm.py"
NAMES = c.names()
PEERS = c.peer_isos()
BRIEF = c.read_facts("brief")
BF = BRIEF["facts"]

n = c.load("policy_ntm.csv", dtype={"ntm_year": int})
have = [i for i in PEERS if i in set(n["iso3"])]
missing = [i for i in PEERS if i not in set(n["iso3"])]
year = {i: int(n.loc[n["iso3"] == i, "ntm_year"].iloc[0]) for i in have}
label = {i: f"{NAMES[i]} ({year[i]})" for i in have}
newest = max(year.values())

# ------------------------------------------------------------------ sources
avail = n[n["table"] == "counts_by_chapter"]
SRC_AVAIL = c.clean_source(avail, "UNCTAD TRAINS non-tariff measures via World Bank WITS, data availability page (counts by chapter)")
SRC_COUNTRY = {i: c.clean_source(n[(n["iso3"] == i) & (n["table"] != "counts_by_chapter")],
                                 f"UNCTAD TRAINS non-tariff measures via World Bank WITS, country page for {NAMES[i]}")
               for i in have}
pulled = int(str(n["retrieved"].iloc[0])[:4])
age = pulled - year[c.FOCUS]
OLD_NOTE = (f"These are the latest inventories WITS shows: {c.names_list([label[i] for i in have])}. Senegal's was "
            f"{age} years old when we pulled it in {pulled}, so it shows the kind of rules Senegal uses, not today's "
            f"list." + (f" WITS has no NTM data for {c.names_list([NAMES[i] for i in missing])}." if missing else ""))
PLAIN = {"Animal": "animal", "Fuels": "fuel", "Vegetable": "vegetable", "Textiles and Clothing": "textiles and clothing",
         "Mach and Elec": "machinery and electrical goods", "Chemicals": "chemicals", "Metals": "metals",
         "Food Products": "processed food", "Transportation": "transport equipment"}
AXIS = {"Mach and Elec": "Machinery and electrical"}

# ------------------------------------------------------------------ chart: s7-ntm-chapters
CID = "s7-ntm-chapters"
ch = avail.copy()
order = sorted(ch["ntm_code"].unique())
chap_label = dict(zip(ch["ntm_code"], ch["label"]))
xs = [f"{chap_label[k]} ({k})" for k in order]
series = []
counts = {}
for iso in have:
    d = ch[ch["iso3"] == iso].set_index("ntm_code")["value"]
    counts[iso] = {k: float(d.get(k, 0.0)) for k in order}
    series.append({"name": label[iso], "iso3": iso, "x": xs, "y": [counts[iso][k] for k in order]})
sen = counts[c.FOCUS]
sen_total = sum(sen.values())
sen_share = {k: 100 * v / sen_total for k, v in sen.items()}
top_chap = max(sen, key=sen.get)
lic = "E"
c.write_chart({
    "id": CID,
    "title": "Non-tariff measures by type, Senegal and peers (latest UNCTAD inventory)",
    "subtitle": f"Old data: Senegal's latest inventory is {year[c.FOCUS]}",
    "type": "bar",
    "x_label": "Type of measure (UNCTAD chapter)",
    "y_label": "Number of NTM records (one per product and measure)",
    "units": "count of records",
    "data": {"series": series},
    "sources": [SRC_AVAIL],
    "note": ("Counts as listed on the WITS NTM data availability page. A record is one measure applied to one HS "
             "six-digit product, so one rule that covers many products counts many times. Countries code their "
             "inventories differently, so compare the mix within a country more than the totals across countries. "
             "SPS = sanitary and phytosanitary (food safety, animal and plant health). TBT = technical barriers to "
             "trade (standards, labels, testing). Chapter E covers licences, quotas and prohibitions. Chapter P covers "
             "measures on exports. " + OLD_NOTE),
    "takeaway": (f"In {year[c.FOCUS]} the largest group of Senegal's recorded non-tariff measures was food-safety (SPS) "
                 f"rules, {c.pct(sen_share['A'], 0)} of {c.fmt(sen_total, 0)} records, against {c.pct(sen_share['B'], 0)} for "
                 f"product standards (TBT) and only {c.fmt(sen[lic], 0)} records ({c.pct(sen_share[lic])}) of "
                 f"licences, quotas or bans. The data are old, so they show the type of measure Senegal relies on, "
                 f"not today's count."
                 if top_chap == "A" else
                 f"In {year[c.FOCUS]} Senegal's largest NTM chapter was {chap_label[top_chap]}."),
    "rubric_rows": ["7.4"],
    "script": SCRIPT,
})

# ------------------------------------------------------------------ chart: s7-ntm-coverage
CID = "s7-ntm-coverage"
sumtab = n[n["table"].isin(["summary_imports", "summary_exports"])]
cats = [("summary_imports", "coverage_ratio", "Imports: share of import value covered"),
        ("summary_imports", "frequency_ratio", "Imports: share of products covered"),
        ("summary_exports", "coverage_ratio", "Exports: share of export value covered"),
        ("summary_exports", "frequency_ratio", "Exports: share of products covered")]
cov = {}
series = []
for iso in have:
    d = sumtab[sumtab["iso3"] == iso]
    ys = [float(d[(d["table"] == t) & (d["metric"] == m)]["value"].iloc[0]) for t, m, _ in cats]
    cov[iso] = dict(zip(["imp_cov", "imp_freq", "exp_cov", "exp_freq"], ys))
    series.append({"name": label[iso], "iso3": iso, "x": [x for _, _, x in cats], "y": ys})
s = cov[c.FOCUS]
peer_cov = {i: cov[i]["imp_cov"] for i in have if i != c.FOCUS}
c.write_chart({
    "id": CID,
    "title": "How much trade non-tariff measures touch, Senegal and peers (latest UNCTAD inventory)",
    "subtitle": f"Old data: Senegal {year[c.FOCUS]}",
    "type": "bar",
    "x_label": "Trade flow and measure",
    "y_label": "Share covered by at least one NTM, %",
    "units": "percent",
    "data": {"series": series},
    "sources": [SRC_COUNTRY[i] for i in have],
    "note": ("Coverage ratio = share of the value of trade in products that face at least one non-tariff measure. "
             "Frequency ratio = share of products (HS six-digit lines) that face at least one. Both as published on the "
             "WITS country NTM pages, from UNCTAD TRAINS. Each country's ratios use its own inventory year, and "
             "inventories are coded with different detail across countries. " + OLD_NOTE),
    "takeaway": (f"In {year[c.FOCUS]}, {c.pct(s['imp_cov'], 0)} of Senegal's import value and {c.pct(s['imp_freq'], 0)} of "
                 f"its imported products faced at least one non-tariff measure, more than "
                 f"{c.names_list([f'{NAMES[i]} ({c.pct(v, 0)}, {year[i]})' for i, v in peer_cov.items() if v < s['imp_cov']])} "
                 f"but less than {c.names_list([f'{NAMES[i]} ({c.pct(v, 0)}, {year[i]})' for i, v in peer_cov.items() if v >= s['imp_cov']])}. "
                 f"Measures touch value more than product count because they target big import lines such as food "
                 f"and fuel (see s7-ntm-sectors)."),
    "rubric_rows": ["7.4"],
    "script": SCRIPT,
})

# ------------------------------------------------------------------ chart: s7-ntm-sectors
CID = "s7-ntm-sectors"
sec = n[(n["table"] == "import_measures_by_sector") & (n["iso3"] == c.FOCUS)]
sec = sec[sec["label"] != "All Import Products"]
cv = sec[sec["metric"] == "coverage_ratio"].set_index("label")["value"]
fr = sec[sec["metric"] == "frequency_ratio"].set_index("label")["value"]
cv = cv.sort_values(ascending=False)
keys = list(cv.index)
xs = [AXIS.get(k, k) for k in keys]
full = [k for k, v in cv.items() if v >= 99.5]
low = [k for k in ("Chemicals", "Mach and Elec", "Metals") if k in cv.index]
tex = "Textiles and Clothing"
c.write_chart({
    "id": CID,
    "title": f"Where Senegal's non-tariff measures bite: imports by sector, {year[c.FOCUS]}",
    "type": "bar",
    "x_label": "Product sector (WITS grouping)",
    "y_label": "Share of sector imports covered by at least one NTM, %",
    "units": "percent",
    "data": {"series": [
        {"name": f"Share of import value covered ({year[c.FOCUS]})", "iso3": c.FOCUS, "x": xs,
         "y": [float(cv[k]) for k in keys]},
        {"name": f"Share of products covered ({year[c.FOCUS]})", "iso3": c.FOCUS, "x": xs,
         "y": [float(fr[k]) for k in keys]},
    ]},
    "sources": [SRC_COUNTRY[c.FOCUS]],
    "note": ("Sectors as grouped on the WITS country NTM page. Coverage ratio = share of the sector's import value in "
             "products facing at least one NTM. Frequency ratio = share of the sector's products facing at least one. "
             + OLD_NOTE),
    "takeaway": (f"Non-tariff measures cover essentially all of Senegal's imports of "
                 f"{c.names_list([PLAIN[k] for k in full])} products (at least 99.5% of value) and "
                 f"{c.pct(cv[tex], 0)} of textiles and clothing, while "
                 f"{c.names_list([f'{PLAIN[k]} ({c.pct(cv[k])})' for k in low])} are barely touched."),
    "rubric_rows": ["7.4"],
    "script": SCRIPT,
})

# ------------------------------------------------------------------ facts
fz = BF["freezes"]["values"]
facts = {
    "years": year, "missing": missing, "newest": newest, "age_sen": age, "pulled": pulled,
    "counts": counts, "sen_total": sen_total, "sen_share": sen_share,
    "coverage": cov,
    "sectors_full": full,
    "sector_coverage": {k: float(v) for k, v in cv.items()},
    "wto_2017": {
        "no_licensing": BF["no_licensing"]["quote"],
        "freezes": fz, "poultry_since": BF["poultry_ban"]["values"]["year"],
        "sps_not_notified_asof": BF["sps_not_notified"]["values"]["asof"],
        "cites": {k: BF[k]["cite_text"] for k in ("no_licensing", "freezes", "poultry_ban", "sps_not_notified", "tci")},
    },
}
c.write_facts("ntm", facts)
c.write_pending("ntm", SCRIPT)
print(f"ntm: {have} years {year}, SEN total {sen_total}, shares A {sen_share['A']:.1f} B {sen_share['B']:.1f} E {sen_share['E']:.1f}")
