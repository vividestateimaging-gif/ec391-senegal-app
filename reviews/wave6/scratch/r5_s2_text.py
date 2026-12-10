"""r5 s2 text: page and takeaway claims in content/s2.md and analysis/s2/takeaways.md not covered by the chart checks.
Everything recomputed from data/raw."""
import json
import statistics
from r5_lib import *

L = Log("s2_text")
ECON, SSA = economies(), ssa()

# SSA count
L.add("s2.md L3 / all 48 Sub-Saharan economies", "48", len(SSA - {"TWN"}), "data/clean/regions.csv (World Bank region list)", len(SSA) == 48)

# WGI peers and 2005 comparison, from raw estimates
dims = {"VA": "Voice and Accountability", "PV": "Political Stability", "GE": "Government Effectiveness", "RQ": "Regulatory Quality",
        "RL": "Rule of Law", "CC": "Control of Corruption"}
reg = {}
for dm in dims:
    e25 = {k: v for k, v in wdi_year_dict(f"GOV_WGI_{dm}.EST", 2025).items() if k in ECON}
    e05 = {k: v for k, v in wdi_year_dict(f"GOV_WGI_{dm}.EST", 2005).items() if k in ECON}
    reg[dm] = {p: rank_of(e25, p, True, SSA)[0] for p in ("SEN", "CIV", "GHA", "MLI")}
    reg[dm]["SEN05"] = rank_of(e05, "SEN", True, SSA)[0]
    reg[dm]["above"] = wdi_val(f"GOV_WGI_{dm}.SC", "SEN", 2025) > statistics.mean([v for k, v in wdi_year_dict(f"GOV_WGI_{dm}.SC", 2025).items() if k in SSA])
above_all_peers = [dm for dm in dims if all(reg[dm]["SEN"] < reg[dm][p] for p in ("CIV", "GHA", "MLI"))]
ghana_above = [dm for dm in dims if reg[dm]["GHA"] < reg[dm]["SEN"]]
civ_above = [dm for dm in dims if reg[dm]["CIV"] < reg[dm]["SEN"]]
L.add("s2.md L92 / above all three peers on GE and CC", "GE, CC", above_all_peers, "wgi/GOV_WGI_*.EST", above_all_peers == ["GE", "CC"])
L.add("s2.md L92 / Ghana above on the other four, CIV above on RQ (8 of 48), Mali 48 of 48 on PV", "VA, PV, RQ, RL; RQ 8; Mali PV 48",
      f"Ghana above on {ghana_above}; CIV above on {civ_above} (RQ {reg['RQ']['CIV']}); Mali PV {reg['PV']['MLI']}", "wgi",
      ghana_above == ["VA", "PV", "RQ", "RL"] and civ_above == ["RQ"] and reg["RQ"]["CIV"] == 8 and reg["PV"]["MLI"] == 48)
imp = [dm for dm in dims if reg[dm]["SEN"] < reg[dm]["SEN05"]]
slip = [dm for dm in dims if reg[dm]["SEN"] > reg[dm]["SEN05"]]
L.add("s2.md L94 + s2-wgi-ranks takeaway / regional rank improved since 2005 on 4 (VA, PV, GE, CC), slipped on 2 (RQ, RL)", "4 and 2",
      f"improved {imp}, slipped {slip}", "wgi", imp == ["VA", "PV", "GE", "CC"] and slip == ["RQ", "RL"])
L.add("s2.md L80 / above the Sub-Saharan average on all six (2025 score)", "6 of 6", sum(reg[d]["above"] for d in dims), "wgi/GOV_WGI_*.SC", all(reg[d]["above"] for d in dims))
best = min(reg[d]["SEN"] for d in dims)
worst = max(reg[d]["SEN"] for d in dims)
L.add("s2.md L80 / best regional ranks GE and CC (6 of 48), weakest PV (16 of 48)", "GE, CC 6; PV 16",
      f"best {best} on {[d for d in dims if reg[d]['SEN'] == best]}, worst {worst} on {[d for d in dims if reg[d]['SEN'] == worst]}", "wgi",
      best == 6 and [d for d in dims if reg[d]["SEN"] == best] == ["GE", "CC"] and worst == 16 and [d for d in dims if reg[d]["SEN"] == worst] == ["PV"])

# B-READY claims
bcodes = {"RF": "IC.BRE.P1.RF", "PS": "IC.BRE.P2.PS", "OE": "IC.BRE.P3.OE"}
tcodes = {"Business Entry": "IC.BRE.BE.OS", "Business Location": "IC.BRE.BL.OS", "Utility Services": "IC.BRE.US.OS", "Labor": "IC.BRE.LB.OS",
          "Financial Services": "IC.BRE.FS.OS", "International Trade": "IC.BRE.IT.OS", "Taxation": "IC.BRE.TX.OS", "Dispute Resolution": "IC.BRE.DR.OS",
          "Market Competition": "IC.BRE.MC.OS", "Business Insolvency": "IC.BRE.BI.OS"}


def latest(code):
    d = wdi(code)
    d = d[d.year == d.year.max()]
    return {k: x for k, x in zip(d.iso3, d.value) if k in ECON}


gaps = {}
for k, code in bcodes.items():
    v = latest(code)
    gaps[k] = v["SEN"] - statistics.mean(v.values())
furthest = min(gaps, key=gaps.get)
L.add("s2.md L61 / Public Services is the pillar furthest below the 100-economy average (53.8)", "PS, 53.8",
      f"{furthest}; gaps {dict((k, round(x, 1)) for k, x in gaps.items())}; PS mean {statistics.mean(latest('IC.BRE.P2.PS').values()):.2f}", "wdi/IC.BRE.P*",
      furthest == "PS" and close(53.8, statistics.mean(latest("IC.BRE.P2.PS").values()), dec=1))
tr = {}
for nm, code in tcodes.items():
    v = latest(code)
    tr[nm] = rank_of(v, "SEN", True, SSA)[0]
bt = min(tr.values()); wt = max(tr.values())
L.add("s2.md L64 / best topic Labor (4 of 27), worst Business Entry (14 of 27)", "Labor 4, Business Entry 14",
      f"best {[k for k in tr if tr[k] == bt]} {bt}, worst {[k for k in tr if tr[k] == wt]} {wt}", "wdi/IC.BRE.*.OS",
      [k for k in tr if tr[k] == bt] == ["Labor"] and bt == 4 and [k for k in tr if tr[k] == wt] == ["Business Entry"] and wt == 14)
v = latest("IC.BRE.P1.RF")
nssa = len([k for k in v if k in SSA])
L.add("s2.md L70 / B-READY covers 27 of the 48 Sub-Saharan economies, 100 economies", "27 of 48, 100", f"{nssa} of {len(SSA)}, {len(v)}", "wdi/IC.BRE.P1.RF", nssa == 27 and len(v) == 100)


# Doing Business: 191 scored, 190 ranked, Liechtenstein scored not ranked, all-score rank 124
def db(fn):
    j = json.load(open(os.path.join(RAW, "doing_business", fn)))
    return [(e["countryiso3code"] or e["country"]["id"], e["country"]["value"], int(e["date"]), e["value"]) for e in j[1]]


rk = [r for r in db("IC.BUS.EASE.XQ.json") if r[2] == 2019 and r[3] is not None]
sc = [r for r in db("IC.BUS.EASE.DFRN.XQ.DB1719.json") if r[2] == 2019 and r[3] is not None]
rk_names = {r[0]: r[1] for r in rk}
from collections import Counter
cnt = Counter(r[0] for r in sc)
nat = {}
for r in sc:
    if cnt[r[0]] == 1 or rk_names.get(r[0]) == r[1]:
        nat[r[0]] = (r[1], r[3])
scored_not_ranked = [nat[k][0] for k in nat if k not in rk_names]
allrank = 1 + sum(1 for k, (n, v) in nat.items() if v > nat["SEN"][1])
L.add("s2 takeaways L40 / DB score file 191 economies, 190 ranked, Liechtenstein scored not ranked, all-score rank 124",
      "191, 190, Liechtenstein, 124", f"{len(nat)}, {len(rk)}, {scored_not_ranked}, {allrank}", "doing_business/IC.BUS.EASE*.json",
      len(nat) == 191 and len(rk) == 190 and scored_not_ranked == ["Liechtenstein"] and allrank == 124)
# DB peers
off = {r[0]: r[3] for r in rk}
L.add("s2.md L74 / DB 2020 ranks CIV 110, GHA 118, MLI 148 of 190", "110, 118, 148", [off["CIV"], off["GHA"], off["MLI"]], "doing_business/IC.BUS.EASE.XQ.json",
      [off["CIV"], off["GHA"], off["MLI"]] == [110, 118, 148])

# LPI: overall official ranks = computed ranks in every edition Senegal is in, and 4 component ties differ in 2018
lpi_rk_codes = ["OVRL", "CUST", "INFR", "ITRN", "LOGS", "TRAC", "TIME"]
diffs_overall = []
for y in (2007, 2010, 2012, 2014, 2016, 2018):
    v = {k: x for k, x in lpi66_year("LP.LPI.OVRL.XQ", y).items() if k in ECON}
    offr = wdi("LP.LPI.OVRL.RK")
    offr = {r.iso3: r.value for r in offr[offr.year == y].itertuples()}
    for k in v:
        if k in offr and rank_of(v, k)[0] != int(offr[k]):
            diffs_overall.append((y, k))
L.add("s2 takeaways L43 / LPI overall ranks equal official in every edition Senegal is in", "0 differences", f"{len(diffs_overall)} differences {diffs_overall[:6]}", "lpi source66 scores vs LP.LPI.OVRL.RK csv", not diffs_overall,
      "official ranks only for economies with an iso3 in the bulk CSV")
comp_diff = []
for cd in lpi_rk_codes[1:]:
    v = {k: x for k, x in lpi66_year(f"LP.LPI.{cd}.XQ", 2018).items() if k in ECON}
    offr = wdi(f"LP.LPI.{cd}.RK")
    offr = {r.iso3: r.value for r in offr[offr.year == 2018].itertuples()}
    for k in v:
        if k in offr and rank_of(v, k)[0] != int(offr[k]):
            comp_diff.append((cd, k, rank_of(v, k)[0], int(offr[k])))
L.add("s2 takeaways L43 / LPI 2018: 4 component ranks differ (exact ties), Senegal not among them", "4, not SEN", f"{len(comp_diff)}: {comp_diff}", "lpi", len(comp_diff) == 4 and not any(k == "SEN" for _, k, _, _ in comp_diff))
L.dump()
