"""r5 s2 macro: re-derive GDP, per-capita, growth numbers and ranks from raw WDI bulk CSVs."""
import numpy as np
from r5_lib import *

L = Log("s2_macro")
ECON, SSA = economies(), ssa()

# --- series checks
c = chart("s2-gdp-levels")
gdp = wdi("NY.GDP.MKTP.CD"); ppp = wdi("NY.GDP.MKTP.PP.CD")
ref = {r.year: r.value / 1e9 for r in gdp[gdp.iso3 == "SEN"].itertuples()}
compare_series(L, "s2-gdp-levels", series(c, name="GDP, current US$"), ref, 4, raw="wdi/NY.GDP.MKTP.CD")
refp = {r.year: r.value / 1e9 for r in ppp[ppp.iso3 == "SEN"].itertuples()}
compare_series(L, "s2-gdp-levels", series(c, name="GDP, PPP (current international $)"), refp, 4, raw="wdi/NY.GDP.MKTP.PP.CD")
g25, g05, p25 = ref[2025], ref[2005], refp[2025]
L.add("s2-gdp-levels takeaway / 2025 GDP bn", "37.0", round(g25, 1), "wdi/NY.GDP.MKTP.CD", close(37.0, g25, dec=1))
L.add("s2-gdp-levels takeaway / 2025 PPP bn", "103.4", round(p25, 1), "wdi/NY.GDP.MKTP.PP.CD", close(103.4, p25, dec=1))
L.add("s2-gdp-levels takeaway / 2025 vs 2005 multiple", "3.4", round(g25 / g05, 2), "wdi/NY.GDP.MKTP.CD", close(3.4, g25 / g05, dec=1))
L.add("s2-gdp-levels takeaway / PPP over USD", "2.8", round(p25 / g25, 3), "wdi", close(2.8, p25 / g25, dec=1))
# years dollar GDP fell while real GDP grew, and CFA lost value vs USD
kd = wdi("NY.GDP.MKTP.KD.ZG"); fx = wdi("PA.NUS.FCRF")
kdz = {r.year: r.value for r in kd[kd.iso3 == "SEN"].itertuples()}
fxs = {r.year: r.value for r in fx[fx.iso3 == "SEN"].itertuples()}
yrs = [y for y in range(2006, 2026) if ref[y] < ref[y - 1] and kdz.get(y, -1) > 0]
dep = [y for y in yrs if fxs.get(y) and fxs.get(y - 1) and fxs[y] > fxs[y - 1]]
L.add("s2-gdp-levels note / years USD GDP fell while real grew", "2009, 2010, 2012, 2015", f"{yrs}; CFA weaker in {dep}", "wdi/NY.GDP.MKTP.CD, KD.ZG, PA.NUS.FCRF", yrs == [2009, 2010, 2012, 2015] and dep == yrs)

c = chart("s2-gdp-peers")
for s in c["data"]["series"]:
    r = {x.year: x.value / 1e9 for x in gdp[gdp.iso3 == s["iso3"]].itertuples()}
    compare_series(L, "s2-gdp-peers", s, r, 4, raw="wdi/NY.GDP.MKTP.CD")
civ = wdi_val("NY.GDP.MKTP.CD", "CIV", 2025); gha = wdi_val("NY.GDP.MKTP.CD", "GHA", 2025); mli = wdi_val("NY.GDP.MKTP.CD", "MLI", 2025)
sen = g25 * 1e9
L.add("s2-gdp-peers takeaway / % of CIV", "37%", round(100 * sen / civ, 2), "wdi", close(37, 100 * sen / civ, dec=0))
L.add("s2-gdp-peers takeaway / % of GHA", "32%", round(100 * sen / gha, 2), "wdi", close(32, 100 * sen / gha, dec=0))
L.add("s2-gdp-peers takeaway / x Mali", "1.2", round(sen / mli, 3), "wdi", close(1.2, sen / mli, dec=1))
rk = ranks(wdi_year_dict("NY.GDP.MKTP.CD", 2024))
L.add("s2-gdp-peers rank 2024", "109/200, 14/46", rk, "wdi/NY.GDP.MKTP.CD", (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]) == (109, 200, 14, 46))
n25 = len([k for k in wdi_year_dict("NY.GDP.MKTP.CD", 2025) if k in ECON])
L.add("s2-gdp-peers note / N economies 2025", "186", n25, "wdi", n25 == 186)

c = chart("s2-gdp-per-capita-ppp")
pc = wdi("NY.GDP.PCAP.PP.CD")
for s in c["data"]["series"]:
    r = {x.year: x.value for x in pc[pc.iso3 == s["iso3"]].itertuples()}
    compare_series(L, "s2-gdp-per-capita-ppp", s, r, 4, raw="wdi/NY.GDP.PCAP.PP.CD")
sen25 = wdi_val("NY.GDP.PCAP.PP.CD", "SEN", 2025); ssf25 = wdi_val("NY.GDP.PCAP.PP.CD", "SSF", 2025)
L.add("s2-gdp-per-capita-ppp / 2025 value", "5,463", round(sen25), "wdi", close(5463, sen25, dec=0))
L.add("s2-gdp-per-capita-ppp / % of SSA", "94%", round(100 * sen25 / ssf25, 2), "wdi", close(94, 100 * sen25 / ssf25, dec=0))
rk = ranks(wdi_year_dict("NY.GDP.PCAP.PP.CD", 2024))
L.add("s2-gdp-per-capita-ppp rank 2024", "160/195, 20/46", rk, "wdi/NY.GDP.PCAP.PP.CD", (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]) == (160, 195, 20, 46))
d24 = {k: v for k, v in wdi_year_dict("NY.GDP.PCAP.PP.CD", 2024).items() if k in ECON}
d25 = {k: v for k, v in wdi_year_dict("NY.GDP.PCAP.PP.CD", 2025).items() if k in ECON}
missing = [k for k in d24 if k not in d25]
richer = [k for k in missing if d24[k] > d24["SEN"]]
L.add("s2-gdp-per-capita-ppp note / N 2025 and missing richer", "185 in 2025; 9 of 10 missing richer", f"N25={len(d25)}, missing={len(missing)}, richer={len(richer)}", "wdi", len(d25) == 185 and len(missing) == 10 and len(richer) == 9)
# check PPP rank on GDP levels row in macro-ranks
rk = ranks(wdi_year_dict("NY.GDP.MKTP.PP.CD", 2024))
L.add("s2-macro-ranks / GDP PPP rank 2024", "102/195, 14/46", rk, "wdi/NY.GDP.MKTP.PP.CD", (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]) == (102, 195, 14, 46))

c = chart("s2-gdp-per-capita-usd")
pu = wdi("NY.GDP.PCAP.CD")
for s in c["data"]["series"]:
    r = {x.year: x.value for x in pu[pu.iso3 == s["iso3"]].itertuples()}
    compare_series(L, "s2-gdp-per-capita-usd", s, r, 4, raw="wdi/NY.GDP.PCAP.CD")
s25 = wdi_val("NY.GDP.PCAP.CD", "SEN", 2025); f25 = wdi_val("NY.GDP.PCAP.CD", "SSF", 2025)
L.add("s2-gdp-per-capita-usd / 2025 SEN and SSA", "1,955 vs 1,673", f"{s25:.1f} vs {f25:.1f}", "wdi", close(1955, s25, dec=0) and close(1673, f25, dec=0))
above = [y for y in range(2005, 2026) if wdi_val("NY.GDP.PCAP.CD", "SEN", y) > wdi_val("NY.GDP.PCAP.CD", "SSF", y)]
L.add("s2-gdp-per-capita-usd / above SSA every year since 2023", "2023-2025", above, "wdi", above == [2023, 2024, 2025])
rk = ranks(wdi_year_dict("NY.GDP.PCAP.CD", 2024))
L.add("s2-gdp-per-capita-usd rank 2024", "168/200, 20/46", rk, "wdi/NY.GDP.PCAP.CD", (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]) == (168, 200, 20, 46))

# --- growth
c = chart("s2-real-growth")
for s in c["data"]["series"]:
    r = {x.year: x.value for x in kd[kd.iso3 == s["iso3"]].itertuples()}
    compare_series(L, "s2-real-growth", s, r, 4, raw="wdi/NY.GDP.MKTP.KD.ZG")
kdl = wdi("NY.GDP.MKTP.KD")
def cagr(code, iso, y0, y1):
    a, b = wdi_val(code, iso, y0), wdi_val(code, iso, y1)
    if a is None or b is None:
        return None
    return 100 * ((b / a) ** (1 / (y1 - y0)) - 1)
g = cagr("NY.GDP.MKTP.KD", "SEN", 2005, 2025); gs = cagr("NY.GDP.MKTP.KD", "SSF", 2005, 2025)
L.add("s2-real-growth / CAGR 2005-2025 SEN, SSA", "4.4, 3.5", f"{g:.3f}, {gs:.3f}", "wdi/NY.GDP.MKTP.KD", close(4.4, g, dec=1) and close(3.5, gs, dec=1))
a, b = cagr("NY.GDP.MKTP.KD", "SEN", 2005, 2015), cagr("NY.GDP.MKTP.KD", "SEN", 2015, 2025)
L.add("s2-real-growth / CAGR 2005-15, 2015-25", "3.5, 5.4", f"{a:.3f}, {b:.3f}", "wdi/NY.GDP.MKTP.KD", close(3.5, a, dec=1) and close(5.4, b, dec=1))
pcg = cagr("NY.GDP.PCAP.KD", "SEN", 2005, 2025); pcs = cagr("NY.GDP.PCAP.KD", "SSF", 2005, 2025)
pop = cagr("SP.POP.TOTL", "SEN", 2005, 2025)
L.add("s2-real-growth / per person CAGR, SSA per person, pop", "1.7, 0.8, about 2.6", f"{pcg:.3f}, {pcs:.3f}, {pop:.3f}", "wdi/NY.GDP.PCAP.KD, SP.POP.TOTL", close(1.7, pcg, dec=1) and close(0.8, pcs, dec=1) and close(2.6, pop, dec=1))
vals = {}
for iso in ECON:
    v = cagr("NY.GDP.MKTP.KD", iso, 2005, 2025)
    if v is not None:
        vals[iso] = v
rk = ranks(vals)
L.add("s2-real-growth rank CAGR 2005-2025", "45/183, 17/46", rk, "wdi/NY.GDP.MKTP.KD", (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]) == (45, 183, 17, 46))
vals = {}
for iso in ECON:
    v = cagr("NY.GDP.PCAP.KD", iso, 2005, 2025)
    if v is not None:
        vals[iso] = v
rk = ranks(vals)
L.add("s2-macro-ranks / per-capita growth rank", "89/183, 21/46", rk, "wdi/NY.GDP.PCAP.KD", (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]) == (89, 183, 21, 46))
g25 = wdi_val("NY.GDP.MKTP.KD.ZG", "SEN", 2025); s25 = wdi_val("NY.GDP.MKTP.KD.ZG", "SSF", 2025)
rk = ranks(wdi_year_dict("NY.GDP.MKTP.KD.ZG", 2025))
L.add("s2-macro-ranks / 2025 growth and rank", "6.7 (SSA 4.1), 20/186, 7/46", f"{g25:.3f} ({s25:.3f}), {rk}", "wdi/NY.GDP.MKTP.KD.ZG", close(6.7, g25, dec=1) and close(4.1, s25, dec=1) and (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]) == (20, 186, 7, 46))
# macro-ranks table level values
row = {"GDP": (wdi_val("NY.GDP.MKTP.CD", "SEN", 2024) / 1e9, wdi_val("NY.GDP.MKTP.CD", "SSF", 2024) / 1e9),
       "PPP": (wdi_val("NY.GDP.MKTP.PP.CD", "SEN", 2024) / 1e9, wdi_val("NY.GDP.MKTP.PP.CD", "SSF", 2024) / 1e9),
       "PCUSD": (wdi_val("NY.GDP.PCAP.CD", "SEN", 2024), wdi_val("NY.GDP.PCAP.CD", "SSF", 2024)),
       "PCPPP": (wdi_val("NY.GDP.PCAP.PP.CD", "SEN", 2024), wdi_val("NY.GDP.PCAP.PP.CD", "SSF", 2024))}
ok = close(32.2, row["GDP"][0], dec=1) and close(1989.9, row["GDP"][1], dec=1) and close(94.3, row["PPP"][0], dec=1) and close(7127.9, row["PPP"][1], dec=1) and close(1739, row["PCUSD"][0], dec=0) and close(1543, row["PCUSD"][1], dec=0) and close(5097, row["PCPPP"][0], dec=0) and close(5526, row["PCPPP"][1], dec=0)
L.add("s2-macro-ranks / 2024 levels SEN and SSA (4 rows)", "32.2/1989.9, 94.3/7127.9, 1739/1543, 5097/5526", {k: (round(a, 1), round(b, 1)) for k, (a, b) in row.items()}, "wdi", ok)
L.dump()
