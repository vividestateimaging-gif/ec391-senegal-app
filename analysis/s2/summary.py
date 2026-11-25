"""Section 2.7: every index in one table, with the global and Sub-Saharan Africa rank and one line on what it
means for trade and investment.

Reads only the facts written by governance.py, business.py and lpi.py, so run those first (run_all.py does).
Inputs: analysis/s2/facts/governance.json, business.json, lpi.json (all computed from data/clean/).
Writes: charts/s2-index-ranks.json, analysis/s2/facts/summary.json
Run: .venv/bin/python analysis/s2/summary.py
"""
from __future__ import annotations

import common as c

SCRIPT = "analysis/s2/summary.py"
f = c.fmt
gov, bus, lp = c.read_facts("governance"), c.read_facts("business"), c.read_facts("lpi")
wgi, cpi = gov["wgi"], gov["cpi"]
br, db = bus["bready"], bus["doing_business"]
DIMS = ["VA", "PV", "GE", "RQ", "RL", "CC"]

# What each index means for trade and investment. Plain economics, no numbers.
MEANS = {
    "VA": "Accountable government makes policy more predictable, which long-term investors value.",
    "PV": "Political risk raises the return investors demand on long-lived projects such as oil, gas and ports.",
    "GE": "Effective public services, such as customs and permits, cut the fixed cost of exporting and of opening a foreign-owned plant.",
    "RQ": "Rules that let private firms enter and compete make it easier for foreign investors and exporters to operate.",
    "RL": ("Contract enforcement matters most for goods made with relationship-specific inputs, so it shapes which industries "
           "can export (Nunn 2007, used in Problem Set 1)."),
    "CC": "Corruption works like a hidden tax on importers, exporters and investors, for example at customs.",
    "CPI": "Lower perceived corruption lowers the hidden cost of clearing goods and getting permits, and the risk investors price in.",
    "LPI": ("Poor logistics is a trade barrier beyond distance. Slow, unpredictable shipping raises the cost of every export "
            "and import, most of all for time-sensitive goods."),
    "IC.BRE.P1.RF": "Clear rules for entry, trade, tax and disputes lower the legal risk for new and foreign firms.",
    "IC.BRE.P2.PS": "Public services such as digital customs and one-stop shops are what turn rules into practice.",
    "IC.BRE.P3.OE": "The time and cost firms actually face is what investors compare across locations.",
    "IC.BRE.IT.OS": "Measures trade directly: the rules, the border services and the time and cost of moving goods in and out.",
    "DB": "Old context only. The World Bank discontinued the report after data irregularities, so do not compare it with B-READY.",
    "TAB": "Old context only. It measured the time and cost of exporting and importing a standard shipment.",
}
PS_EXTRA = " It is Senegal's weakest pillar, so firms face more friction than its rules suggest."

rows, items = [], []


def add(key: str, name: str, year: str, value: str, g: int, gn: int, r: int, rn: int, means: str) -> None:
    place = c.standing(r, rn)
    rows.append([name, year, value, c.of(g, gn), c.of(r, rn), place, means])
    items.append({"key": key, "name": name, "year": year, "value": value, "global": g, "global_n": gn,
                  "regional": r, "regional_n": rn, "regional_standing": place, "global_standing": c.standing(g, gn)})


for d in DIMS:
    add(d, f"WGI {wgi['dim_names'][d]}", str(wgi["year"]), f"{f(wgi['sen_score'][d])} of 100",
        wgi["global_rank"][d], wgi["global_n"][d], wgi["regional_rank"][d], wgi["regional_n"][d], MEANS[d])
CY = str(max(int(y) for y in cpi["sen"]))
add("CPI", "Corruption Perceptions Index", CY, f"{f(cpi['sen'][CY], 0)} of 100",
    cpi["global_rank"][CY], cpi["global_n"][CY], cpi["regional_rank"][CY], cpi["regional_n"][CY], MEANS["CPI"])
LY = str(lp["latest_edition_sen"])
o = lp["components"]["OVRL"]
add("LPI", f"Logistics Performance Index (not in the {lp['latest_edition']} edition)", LY, f"{f(o['sen'], 2)} of 5",
    o["global"], o["global_n"], o["regional"], o["regional_n"], MEANS["LPI"])
for code in ["IC.BRE.P1.RF", "IC.BRE.P2.PS", "IC.BRE.P3.OE", br["trade_topic"]]:
    s = br["stats"][code]
    kind = "topic" if code == br["trade_topic"] else "pillar"
    means = MEANS[code] + (PS_EXTRA if code == "IC.BRE.P2.PS" and br["pillar_worst"] == [code] else "")
    add(code, f"B-READY {s['label']} ({kind})", str(br["year"]), f"{f(s['sen'])} of 100",
        s["global"], s["global_n"], s["regional"], s["regional_n"], means)
e, t = db["ease"], db["trading_across_borders"]
add("DB", f"Doing Business {db['edition']}, ease of doing business (discontinued)", str(db["data_year"]),
    f"{f(e['by_iso'][c.FOCUS]['score'])} of 100", e["by_iso"][c.FOCUS]["rank"], e["n"],
    e["by_iso"][c.FOCUS]["ssa_rank"], e["n_ssa"], MEANS["DB"])
add("TAB", f"Doing Business {db['edition']}, trading across borders (discontinued)", str(db["data_year"]),
    f"{f(t['by_iso'][c.FOCUS]['score'])} of 100", t["by_iso"][c.FOCUS]["rank"], t["n"],
    t["by_iso"][c.FOCUS]["ssa_rank"], t["n_ssa"], MEANS["TAB"])

# Counting rule (DECISIONS.md, Gate 2, D10): a rank is in the top quarter when rank / N is 0.25 or less.
# c.standing() applies it, and the takeaway and note state it, so the page can cite the count and the rule.
TOP, HALF = c.PLACES[0], c.PLACES[:2]
current = [i for i in items if i["key"] not in ("DB", "TAB")]       # discontinued measures left out of the counts
top_q = [i for i in current if i["regional_standing"] == TOP]
# Weakest regional place: the lowest quarter, then the largest rank / N. Every tied measure is kept.
worst = c.ties_max(current, key=lambda i: (c.PLACES.index(i["regional_standing"]), c.share(i["regional"], i["regional_n"])))
gov_items = [i for i in current if i["key"] in DIMS + ["CPI"]]
gov_top = [i for i in gov_items if i["regional_standing"] == TOP]
glob_half = [i for i in gov_items if i["global_standing"] in HALF]   # rank / N of 0.5 or less worldwide
summary = {"items": items, "n_current": len(current), "n_top_quarter_region": len(top_q),
           "top_quarter_keys": [i["key"] for i in top_q], "top_quarter_cut": c.QUARTER_CUTS[0],
           "worst_keys": [i["key"] for i in worst],
           "governance_n": len(gov_items), "governance_top_quarter_region": len(gov_top),
           "governance_global_top_half": len(glob_half)}
c.write_facts("summary", summary)


def weakest_txt(ws: list[dict]) -> str:
    """'Logistics Performance Index (28 of 39, 2018)', or every tied measure."""
    return c.and_list([f"{i['name'].split(' (')[0]} ({i['regional']} of {i['regional_n']}, {i['year']})" for i in ws])


count_txt = (f"Senegal is in the top quarter of Sub-Saharan Africa (rank / N of {c.QUARTER_CUTS[0]} or less) on {len(top_q)} of "
             f"{len(current)} current index measures, including {len(gov_top)} of {len(gov_items)} governance measures")
if [i["key"] for i in worst] == ["LPI"]:
    takeaway = (f"{count_txt}, but {worst[0]['regional_standing']} on the {weakest_txt(worst)}. "
                f"For trade and investment, institutions are a regional strength and moving goods is the weak link.")
else:
    takeaway = (f"{count_txt}, and its weakest regional {'place is' if len(worst) == 1 else 'places are'} "
                f"{weakest_txt(worst)}.")

srcs = [c.wgi_source(), c.cpi_source(), c.lpi_score_source("LP.LPI.OVRL.XQ", "Overall LPI score")]
srcs += [c.bready_source(code, br["stats"][code]["label"]) for code in ["IC.BRE.P1.RF", "IC.BRE.P2.PS", "IC.BRE.P3.OE",
                                                                         br["trade_topic"]]]
srcs += [c.db_source("IC.BUS.EASE.XQ", "ease of doing business rank"), c.db_source("IC.BUS.EASE.DFRN.XQ.DB1719", "ease of doing business score"),
         c.db_source("TRD.ACRS.BRDR.RK.DB19", "trading across borders rank"),
         c.db_source("TRD.ACRS.BRDR.DB1619.DFRN", "trading across borders score"),
         c.db_statement()["source"], c.regions_source()]
c.write_chart({
    "id": "s2-index-ranks",
    "title": "Senegal on every governance, business and logistics index: global and Sub-Saharan Africa ranks",
    "type": "table",
    "units": "each index on its own scale, ranks with 1 = best",
    "data": {"columns": ["Index", "Year", "Senegal", "Global rank (of N)", "Sub-Saharan Africa rank (of N)",
                         "Place in Sub-Saharan Africa", "What it means for trade and investment"],
             "rows": rows},
    "sources": srcs,
    "note": ("Ranks: 1 = best, ties share the better rank, N = economies the index covers that year. Sub-Saharan Africa = World Bank "
             "Sub-Saharan economies the index covers. WGI and CPI cover all of them, the LPI and B-READY only some, so their N "
             f"is smaller. {c.quarter_rule()} All ranks are our calculation from the "
             "scores, except Doing Business, which uses the official global rank. B-READY has no overall rank, so its three pillars "
             "and its International Trade topic are shown. Doing Business is old context and is left out of the counts in the takeaway. "
             "Detail: s2-wgi-ranks, s2-cpi-ranks, s2-lpi-ranks, s2-bready-topics, s2-doing-business."),
    "takeaway": takeaway,
    "rubric_rows": ["2.7", "G2", "2.3", "2.4", "2.5", "2.6"],
    "script": SCRIPT,
})
for i in items:
    print(f"{i['name'][:70]:70s} {i['year']} {i['value']:12s} {i['global']}/{i['global_n']} {i['regional']}/{i['regional_n']} "
          f"{i['regional_standing']} | global {i['global_standing']}")
print("top quarter (rank / N <=", c.QUARTER_CUTS[0] + ")", len(top_q), "of", len(current), [i["key"] for i in top_q],
      "worst", [i["key"] for i in worst], "gov top quarter", len(gov_top), "of", len(gov_items), "gov global top half", len(glob_half))
