"""r5 s2 poverty and Gini: re-derive from raw WDI (SI.POV.DDAY, SI.POV.GINI) and WDI archive 202504."""
import json
import statistics
from r5_lib import *

L = Log("s2_poverty")
ECON, SSA = economies(), ssa()


def latest_from(d_long, y0=2015):
    d = d_long[(d_long.year >= y0)]
    d = d.sort_values("year").groupby("iso3").tail(1)
    return dict(zip(d.iso3, d.value)), dict(zip(d.iso3, d.year))


# $3.00 current WDI
p3 = wdi("SI.POV.DDAY")
c = chart("s2-poverty-300")
for s in c["data"]["series"]:
    r = {x.year: x.value for x in p3[p3.iso3 == s["iso3"]].itertuples()}
    s2 = {"name": s["name"], "x": [x for x, y in zip(s["x"], s["y"]) if y is not None], "y": [y for y in s["y"] if y is not None]}
    compare_series(L, "s2-poverty-300", s2, r, 1, raw="wdi/SI.POV.DDAY")
v, yrs = latest_from(p3)
rk = ranks(v, higher_better=False)
L.add("s2-poverty-300 rank (latest from 2015)", "114/151, 11/44", rk, "wdi/SI.POV.DDAY", (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]) == (114, 151, 11, 44), f"SEN year used {yrs.get('SEN')}")
L.add("s2-poverty-300 / SEN 2011, 2018, 2021; SSA 2021", "53.3, 19.1, 17.9; 46.2",
      [wdi_val("SI.POV.DDAY", "SEN", y) for y in (2011, 2018, 2021)] + [wdi_val("SI.POV.DDAY", "SSF", 2021)], "wdi/SI.POV.DDAY",
      [wdi_val("SI.POV.DDAY", "SEN", y) for y in (2011, 2018, 2021)] + [wdi_val("SI.POV.DDAY", "SSF", 2021)] == [53.3, 19.1, 17.9, 46.2])

# $2.15 from April 2025 archive
j = json.load(open(os.path.join(RAW, "wdi_archive", "SI.POV.DDAY_v202504_all.json")))
rows = []
for e in j["source"]["data"]:
    if e["value"] is None:
        continue
    var = {x["concept"]: x["id"] for x in e["variable"]}
    rows.append((var["Country"], int(var["Time"][2:]), float(e["value"])))
p2 = pd.DataFrame(rows, columns=["iso3", "year", "value"])
c = chart("s2-poverty-215")
for s in c["data"]["series"]:
    r = {x.year: x.value for x in p2[p2.iso3 == s["iso3"]].itertuples()}
    s2 = {"name": s["name"], "x": [x for x, y in zip(s["x"], s["y"]) if y is not None], "y": [y for y in s["y"] if y is not None]}
    compare_series(L, "s2-poverty-215", s2, r, 1, raw="wdi_archive/SI.POV.DDAY_v202504_all.json")
v, yrs = latest_from(p2)
rk = ranks(v, higher_better=False)
L.add("s2-poverty-215 rank (latest from 2015)", "102/140, 7/40", rk, "wdi_archive/SI.POV.DDAY_v202504_all.json", (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]) == (102, 140, 7, 40))
ssf = p2[p2.iso3 == "SSF"].sort_values("year")
L.add("s2-poverty-215 / SSA latest year and value", "36.7 in 2019", f"{ssf.value.iloc[-1]} in {ssf.year.iloc[-1]}", "wdi_archive", ssf.value.iloc[-1] == 36.7 and ssf.year.iloc[-1] == 2019)
vals = [p2[(p2.iso3 == "SEN") & (p2.year == y)].value.iloc[0] for y in (2011, 2018, 2021)]
L.add("s2-poverty-215 / SEN 2011, 2018, 2021", "41.0, 9.2, 9.9", vals, "wdi_archive", vals == [41.0, 9.2, 9.9])

# Gini
gi = wdi("SI.POV.GINI")
c = chart("s2-gini")
for s in c["data"]["series"]:
    r = {x.year: x.value for x in gi[gi.iso3 == s["iso3"]].itertuples()}
    s2 = {"name": s["name"], "x": [x for x, y in zip(s["x"], s["y"]) if y is not None], "y": [y for y in s["y"] if y is not None]}
    compare_series(L, "s2-gini", s2, r, 1, raw="wdi/SI.POV.GINI")
v, yrs = latest_from(gi)
rk = ranks(v, higher_better=False)
L.add("s2-gini rank (latest from 2015)", "90/151, 14/44", rk, "wdi/SI.POV.GINI", (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]) == (90, 151, 14, 44))
med = statistics.median([x for k, x in v.items() if k in SSA])
n = len([k for k in v if k in SSA])
L.add("s2-gini / SSA median of latest from 2015", "38.4 (44 economies)", f"{med} ({n})", "wdi/SI.POV.GINI", close(38.4, med, dec=1) and n == 44)
L.add("s2-gini / SEN 2018, 2021", "38.3, 36.2", [wdi_val("SI.POV.GINI", "SEN", 2018), wdi_val("SI.POV.GINI", "SEN", 2021)], "wdi/SI.POV.GINI", [wdi_val("SI.POV.GINI", "SEN", 2018), wdi_val("SI.POV.GINI", "SEN", 2021)] == [38.3, 36.2])
L.dump()
