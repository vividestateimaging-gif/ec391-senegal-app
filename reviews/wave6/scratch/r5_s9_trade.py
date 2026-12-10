"""r5 s9 (trade): BACI (data/clean trade_sen_hs6 / trade_world_hs2 / trade_world_hs4; raw zip git-ignored, manifest has URL+hash)
and UN Comtrade public previews (data/raw/comtrade). Independent code, read-only. Run: .venv/bin/python -I reviews/wave6/scratch/r5_s9_trade.py"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403

L = Log("s9_trade")
REG = regions().set_index("iso3")
SSA = ssa()
sen = pd.read_parquet(os.path.join(CLEAN, "trade_sen_hs6.parquet"))
sx = sen[sen.flow == "export"]
w2 = pd.read_parquet(os.path.join(CLEAN, "trade_world_hs2.parquet"))
w4 = pd.read_parquet(os.path.join(CLEAN, "trade_world_hs4.parquet"))


def ct(name):
    j = json.load(open(os.path.join(RAW, "comtrade", name)))
    return j.get("data", j) if isinstance(j, dict) else j


def ctx(year):
    """Comtrade (Senegal's own report) exports: total, HS2 chapters, 2709/2710/2711 (USD)."""
    tot = sum(e["primaryValue"] for e in ct(f"T1.2_comtrade_preview_SEN_{year}_TOTAL.json") if e["flowCode"] == "X")
    hs4 = {e["cmdCode"]: e["primaryValue"] for e in ct(f"T1.2_comtrade_preview_SEN_{year}_HS2709-2711_X.json") if e["flowCode"] == "X"}
    try:
        hs2 = {e["cmdCode"]: e["primaryValue"] for e in ct(f"T1.2_comtrade_preview_SEN_{year}_AG2.json") if e["flowCode"] == "X"}
    except FileNotFoundError:
        hs2 = {}
    return tot, hs2, hs4


def baci_mix(y):
    d = sx[sx.year == y]
    tot = d.value_kusd.sum()
    crude = d[d.hs4 == "2709"].value_kusd.sum()
    gas = d[d.hs4 == "2711"].value_kusd.sum()
    ref = d[d.hs4 == "2710"].value_kusd.sum()
    f27 = d[d.hs2 == "27"].value_kusd.sum()
    fish = d[d.hs2 == "03"].value_kusd.sum()
    gold = d[d.hs2 == "71"].value_kusd.sum()
    return {"crude": crude, "gas": gas, "ref": ref, "oth": f27 - crude - gas - ref, "fish": fish, "gold": gold, "else": tot - f27 - fish - gold, "tot": tot}


c = chart("s9-export-mix")
keys = ["crude", "gas", "ref", "oth", "fish", "gold", "else"]
ref = {k: {} for k in keys}
for y in range(2019, 2025):
    m = baci_mix(y)
    for k in keys:
        ref[k][y] = m[k] / 1e6  # chart x '2019' is matched as int 2019 by compare_series
tot25, hs2_25, hs4_25 = ctx(2025)
c25 = {"crude": hs4_25["2709"], "gas": hs4_25["2711"], "ref": hs4_25["2710"], "oth": hs2_25["27"] - hs4_25["2709"] - hs4_25["2710"] - hs4_25["2711"], "fish": hs2_25["03"], "gold": hs2_25["71"]}
c25["else"] = tot25 - hs2_25["27"] - hs2_25["03"] - hs2_25["71"]
for k in keys:
    ref[k]["2025 (Senegal's report)"] = c25[k] / 1e9
for s, k in zip(c["data"]["series"], keys):
    compare_series(L, "s9-export-mix", s, ref[k], 3, raw="BACI clean trade_sen_hs6 (2019-2024) + comtrade previews SEN 2025 (TOTAL, AG2, HS2709-2711)")
b23, b24 = baci_mix(2023), baci_mix(2024)
tot23, _, h23 = ctx(2023)
tot24, _, h24 = ctx(2024)
non = lambda t, h: (t - h["2709"] - h["2710"] - h["2711"]) / 1e9  # noqa: E731
L.add("s9-export-mix takeaway / crude+gas 0.4% (2023), 13.6% (2024) BACI, 28.5% (2025, Senegal's report); total 10.0bn (2025); non-oil 4.2, 4.3, 5.7bn (2023-25, Senegal's report)",
      "0.4, 13.6, 28.5, 10.0, 4.2, 4.3, 5.7", f"{100*(b23['crude']+b23['gas'])/b23['tot']:.2f}, {100*(b24['crude']+b24['gas'])/b24['tot']:.2f}, {100*(hs4_25['2709']+hs4_25['2711'])/tot25:.2f}, {tot25/1e9:.3f}, {non(tot23,h23):.3f}, {non(tot24,h24):.3f}, {non(tot25,hs4_25):.3f}",
      "BACI clean + comtrade previews", close(0.4, 100 * (b23["crude"] + b23["gas"]) / b23["tot"], dec=1) and close(13.6, 100 * (b24["crude"] + b24["gas"]) / b24["tot"], dec=1)
      and close(28.5, 100 * (hs4_25["2709"] + hs4_25["2711"]) / tot25, dec=1) and close(10.0, tot25 / 1e9, dec=1) and close(4.2, non(tot23, h23), dec=1) and close(4.3, non(tot24, h24), dec=1) and close(5.7, non(tot25, hs4_25), dec=1))
d27 = sx[(sx.hs4 == "2711") & sx.year.between(2019, 2024)]
sh_271113 = d27.groupby("year").apply(lambda g: g[g.hs6 == "271113"].value_kusd.sum() / g.value_kusd.sum())
L.add("s9-export-mix note / BACI 2024 total 6.83bn, crude 0.92bn; Senegal's report 6.31, 0.76bn; crude alone 13.5% (2024 BACI), 26.4% (2025 report); HS 271113 >= 98.7% of HS 2711 every year 2019-2024",
      "6.83, 0.92, 6.31, 0.76, 13.5, 26.4, 98.7", f"{b24['tot']/1e6:.3f}, {b24['crude']/1e6:.3f}, {tot24/1e9:.3f}, {h24['2709']/1e9:.3f}, {100*b24['crude']/b24['tot']:.2f}, {100*hs4_25['2709']/tot25:.2f}, min {100*sh_271113.min():.2f}",
      "BACI clean HS6 + comtrade", close(6.83, b24["tot"] / 1e6, dec=2) and close(0.92, b24["crude"] / 1e6, dec=2) and close(6.31, tot24 / 1e9, dec=2) and close(0.76, h24["2709"] / 1e9, dec=2)
      and close(13.5, 100 * b24["crude"] / b24["tot"], dec=1) and close(26.4, 100 * hs4_25["2709"] / tot25, dec=1) and close(98.7, 100 * sh_271113.min(), dec=1))

# ---------------- Ghana and Senegal HS27 shares (BACI hs2 world file)


def hs27_share(iso, y):
    d = w2[(w2.exporter_iso3 == iso) & (w2.year == y)]
    return 100 * d[d.hs2 == "27"].export_value_kusd.sum() / d.export_value_kusd.sum()


def nonfuel(iso, y):
    """exports other than HS 27, billion US$ (BACI values are thousand US$)"""
    d = w2[(w2.exporter_iso3 == iso) & (w2.year == y)]
    return (d.export_value_kusd.sum() - d[d.hs2 == "27"].export_value_kusd.sum()) / 1e6


c = chart("s9-ghana-oil-exports")
gha = {y - 2011: hs27_share("GHA", y) for y in range(2005, 2025)}
senr = {y - 2025: hs27_share("SEN", y) for y in range(2019, 2025)}
senr[0] = 100 * hs2_25["27"] / tot25
compare_series(L, "s9-ghana-oil-exports", c["data"]["series"][0], gha, 2, raw="BACI clean trade_world_hs2 (GHA)")
compare_series(L, "s9-ghana-oil-exports", c["data"]["series"][1], senr, 2, raw="BACI clean trade_world_hs2 (SEN 2019-2024) + comtrade 2025 (AG2 27 / TOTAL)")
gy = range(2011, 2025)
top = {y: w2[(w2.exporter_iso3 == "GHA") & (w2.year == y)].sort_values("export_value_kusd", ascending=False).hs2.iloc[0] for y in gy}
g4 = w4[w4.exporter_iso3 == "GHA"]
gold_share = {y: g4[(g4.year == y) & (g4.hs4 == "7108")].export_value_kusd.sum() / w2[(w2.exporter_iso3 == "GHA") & (w2.year == y) & (w2.hs2 == "71")].export_value_kusd.sum() for y in gy}
gc = {y: (w2[(w2.exporter_iso3 == "GHA") & (w2.year == y) & (w2.hs2.isin(["71", "18"]))].export_value_kusd.sum() / 1e6) / nonfuel("GHA", y) for y in gy}  # both in billions
pre = np.mean([nonfuel("GHA", y) for y in range(2005, 2010)])
post = np.mean([nonfuel("GHA", y) for y in range(2012, 2016)])
rng = [gha[y - 2011] for y in gy]
L.add("s9-ghana-oil-exports takeaway+note / GHA 2.0 (2010) -> 21.9 (2011); 9.3-26.5 over 2011-2024; gold top chapter 14 of 14 years, fuels none; non-fuel 5.1bn (2005-09) -> 14.0bn (2012-15); HS 7108 >= 98.2% of ch.71; gold+cocoa 66.9-83.3%; SEN 18.7 (2023), 31.0 (2024), 43.2 (2025)",
      "2.0, 21.9, 9.3-26.5, 14/14, 5.1, 14.0, 98.2, 66.9-83.3, 18.7, 31.0, 43.2",
      f"{gha[-1]:.2f}, {gha[0]:.2f}, {min(rng):.2f}-{max(rng):.2f}, gold top {sum(1 for t in top.values() if t == '71')}/14 (fuel top {sum(1 for t in top.values() if t == '27')}), {pre:.3f}, {post:.3f}, min 7108 share {100*min(gold_share.values()):.2f}, "
      f"{100*min(gc.values()):.2f}-{100*max(gc.values()):.2f}, {senr[-2]:.2f}, {senr[-1]:.2f}, {senr[0]:.2f}", "BACI clean hs2/hs4 + comtrade",
      close(2.0, gha[-1], dec=1) and close(21.9, gha[0], dec=1) and close(9.3, min(rng), dec=1) and close(26.5, max(rng), dec=1) and sum(1 for t in top.values() if t == "71") == 14 and close(5.1, pre, dec=1)
      and close(14.0, post, dec=1) and close(98.2, 100 * min(gold_share.values()), dec=1) and close(66.9, 100 * min(gc.values()), dec=1) and close(83.3, 100 * max(gc.values()), dec=1)
      and close(18.7, senr[-2], dec=1) and close(31.0, senr[-1], dec=1) and close(43.2, senr[0], dec=1), "non-fuel values in billion US$")
# Ghana before/after rows 1-2
c = chart("s9-ghana-before-after")
r1, r2 = c["data"]["rows"][0], c["data"]["rows"][1]
der1 = [np.mean([hs27_share("GHA", y) for y in range(2005, 2010)]), hs27_share("GHA", 2011), np.mean([hs27_share("GHA", y) for y in range(2012, 2016)]), np.mean([hs27_share("SEN", y) for y in range(2019, 2024)]), senr[0]]
der2 = [pre, nonfuel("GHA", 2011), post, np.mean([nonfuel("SEN", y) for y in range(2019, 2024)]), (tot25 - hs2_25["27"]) / 1e9]
ok = all(close(float(a), b, dec=1) for a, b in zip(r1[1:], der1)) and all(close(float(a), b, dec=1) for a, b in zip(r2[1:], der2))
L.add("s9-ghana-before-after / rows 1-2 (HS27 share of goods exports; exports other than fuels, bn US$), 10 cells", f"{r1[1:]} / {r2[1:]}", f"{[round(x, 2) for x in der1]} / {[round(x, 2) for x in der2]}",
      "BACI clean + comtrade 2025", ok, "window averages of yearly values")

# ---------------- oil destinations (BACI 2024, Senegal exports by partner)
c = chart("s9-oil-destinations")


def by_partner(cond):
    d = sx[(sx.year == 2024) & cond].groupby(["partner_iso3", "partner_name"]).value_kusd.sum().reset_index()
    d["usd_m"] = d.value_kusd / 1e3
    return d.sort_values("usd_m", ascending=False)


cr = by_partner(sx.hs4 == "2709")
fi = by_partner(sx.hs2 == "03")
crt, fit = cr.usd_m.sum(), fi.usd_m.sum()
bad = []
s0 = c["data"]["series"][0]
cr_small = cr[cr.usd_m / crt < 0.005].usd_m.sum()
cmap = {r.partner_name: r.usd_m for r in cr.itertuples()}
ciso = {r.partner_iso3: r.usd_m for r in cr.itertuples()}
NAME2ISO = {"China": "CHN", "Netherlands": "NLD", "Spain": "ESP", "United States": "USA", "Germany": "DEU", "Italy": "ITA", "Gibraltar": "GIB", "Mali": "MLI"}
for x, y in zip(s0["x"], s0["y"]):
    r = cr_small if x == "All others" else ciso.get(NAME2ISO.get(x))
    if r is None or not close(y, r, dec=3):
        bad.append((x, y, r))
s1 = c["data"]["series"][1]
fmap = {r.partner_name: r.usd_m for r in fi.itertuples()}
shown_named = [x for x in s1["x"] if x != "All others"]
for x, y in zip(s1["x"], s1["y"]):
    r = (fit - sum(next((v for k, v in fmap.items() if k.startswith(n.split(" (")[0]) or n.startswith(k)), 0) for n in shown_named)) if x == "All others" else next((v for k, v in fmap.items() if k.startswith(x) or x.startswith(k) or (x == "Côte d'Ivoire" and "Ivoire" in k)), None)
    if r is None or not close(y, r, dec=3):
        bad.append((x, y, r))
L.add("s9-oil-destinations / crude (9 bars) and fish (7 bars) by partner, million US$ (BACI 2024)", "16 bars", bad or "all equal", "BACI clean trade_sen_hs6 (2024, exports)", not bad,
      "crude 'All others' = partners below 0.5% of crude; fish 'All others' = rest of fish total")
EUROPE = {"NLD", "ESP", "DEU", "ITA", "GIB", "GBR", "FRA", "PRT", "BEL", "GRC", "POL", "IRL", "DNK", "SWE", "FIN", "AUT", "HRV", "CYP", "MLT", "LTU", "LVA", "EST", "SVN", "SVK", "CZE", "HUN", "ROU", "BGR",
          "LUX", "NOR", "CHE", "ISL", "ALB", "MNE", "SRB", "MKD", "BIH", "UKR", "BLR", "MDA", "RUS", "AND", "MCO", "SMR", "FRO", "XKX"}
sh = lambda d, isos: 100 * d[d.partner_iso3.isin(isos)].usd_m.sum() / d.usd_m.sum()  # noqa: E731
ECA = set(REG.index[REG.region_code == "ECS"])
print("fish Europe: geographic", round(sh(fi, EUROPE), 2), "| WB ECA", round(sh(fi, ECA), 2), "| WB ECA + GIB", round(sh(fi, ECA | {"GIB"}), 2))
print("crude Europe: geographic", round(sh(cr, EUROPE), 2), "| WB ECA", round(sh(cr, ECA), 2), "| WB ECA + GIB", round(sh(cr, ECA | {"GIB"}), 2))
print("fish partners in ECA not in my list:", sorted((set(fi.partner_iso3) & ECA) - EUROPE), "| in my list not ECA:", sorted((set(fi.partner_iso3) & EUROPE) - ECA))
print(fi[fi.partner_iso3.isin((ECA | EUROPE) - (ECA & EUROPE))][["partner_iso3", "usd_m"]].to_string())
L.add("s9-oil-destinations takeaway+note / crude: total 919m, 13 partners; China 63.5, Europe 27.6, US 8.2, SSA 0.7, NLD 9.4, ESP 8.3, ITA 3.5; fish: total 422m, Europe 40.2, SSA 38.5, CIV 23.9",
      "919, 13, 63.5, 27.6, 8.2, 0.7, 9.4, 8.3, 3.5; 422, 40.2, 38.5, 23.9",
      f"{crt:.1f}, {len(cr[cr.usd_m > 0])}, {sh(cr,['CHN']):.2f}, {sh(cr,ECA):.2f}, {sh(cr,['USA']):.2f}, {sh(cr,SSA):.2f}, {sh(cr,['NLD']):.2f}, {sh(cr,['ESP']):.2f}, {sh(cr,['ITA']):.2f}; {fit:.1f}, {sh(fi,ECA):.2f}, {sh(fi,SSA):.2f}, {sh(fi,['CIV']):.2f}",
      "BACI clean (Europe = World Bank Europe & Central Asia region; SSA = World Bank region)", close(919, crt, dec=0) and len(cr[cr.usd_m > 0]) == 13 and close(63.5, sh(cr, ["CHN"]), dec=1) and close(27.6, sh(cr, ECA), dec=1)
      and close(8.2, sh(cr, ["USA"]), dec=1) and close(0.7, sh(cr, SSA), dec=1) and close(9.4, sh(cr, ["NLD"]), dec=1) and close(8.3, sh(cr, ["ESP"]), dec=1) and close(3.5, sh(cr, ["ITA"]), dec=1)
      and close(422, fit, dec=0) and close(40.2, sh(fi, ECA), dec=1) and close(38.5, sh(fi, SSA), dec=1) and close(23.9, sh(fi, ["CIV"]), dec=1),
      "'Europe' for fish is the World Bank Europe & Central Asia region (includes Turkey 3.2m and Georgia 0.2m, excludes Malta); a geographic Europe gives 39.4% instead of 40.2%")
L.dump()
