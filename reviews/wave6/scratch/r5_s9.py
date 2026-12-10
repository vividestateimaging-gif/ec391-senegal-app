"""r5 s9 (macro): IMF DataMapper WEO/REO (data/raw/imf/datamapper), WDI JSON (data/raw/worldbank/wdi_*.json),
World Bank MPO Senegal April 2026 (PDF text), BCEAO 2024 Tableau 1 (read from the rendered page image, r5_bceao24_p21_tab1.png).
Independent code, read-only. Run: .venv/bin/python -I reviews/wave6/scratch/r5_s9.py"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403
from r5_quote import text_of  # noqa: E402

L = Log("s9")
REG = regions()
WB = set(REG.loc[(REG.is_aggregate.astype(str) == "0") & (REG.region_code != ""), "iso3"])
SSA = ssa()
MAPC = {"UVK": "XKX", "WBG": "PSE"}


def imf(code):
    j = json.load(open(os.path.join(RAW, "imf", "datamapper", f"imf_datamapper_{code}.json")))
    out = {}
    for k, d in j["values"][code].items():
        out[MAPC.get(k, k)] = {int(y): v for y, v in d.items() if v is not None}
    return out


def yearvals(d, y, uni):
    return {k: s[y] for k, s in d.items() if k in uni and y in s}


def rk(d, y, higher_better, uni=WB):
    v = yearvals(d, y, uni)
    return rank_of(v, "SEN", higher_better), rank_of(v, "SEN", higher_better, SSA)


BCA, DEBT, BAL, GRO, CPI = imf("BCA_NGDPD"), imf("GGXWDG_NGDP"), imf("GGXCNL_NGDP"), imf("NGDP_RPCH"), imf("PCPIPCH")
BT, BX, TTT, BFD, REV, REER, NEER, NOG = imf("BT_GDP"), imf("BX_GDP"), imf("TTT"), imf("BFD_GDP"), imf("GGRXG_GDP"), imf("EREER"), imf("ENEER"), imf("NGDPXO_RPCH")
YR = range(2010, 2026)

# ---- World Bank MPO Senegal April 2026 table (2023, 2024, 2025e, 2026f, 2027f, 2028f)
mpo = re.sub(r"\s+", " ", text_of(os.path.join(RAW, "worldbank", "docs", "WB_MPO_Senegal_April2026.pdf")))


def mrow(label):
    m = re.search(re.escape(label) + r" (-?\d+\.\d) (-?\d+\.\d) (-?\d+\.\d) (-?\d+\.\d) (-?\d+\.\d) (-?\d+\.\d)", mpo)
    return dict(zip(range(2023, 2029), [float(x) for x in m.groups()])) if m else {}


MPO_CA, MPO_FB, MPO_DEBT = mrow("Current account balance (% of GDP)"), mrow("Fiscal balance (% of GDP)"), mrow("Debt (% of GDP)")
MPO_G = mrow("Real GDP growth, at constant market prices")
L.add("WB MPO Senegal April 2026 / table rows parsed (CA, fiscal balance, debt, real GDP growth at market prices)", "4 rows x 6 years", {"CA": MPO_CA, "FB": MPO_FB, "DEBT": MPO_DEBT, "G": MPO_G},
      "worldbank/docs/WB_MPO_Senegal_April2026.pdf p.2", all(len(x) == 6 for x in (MPO_CA, MPO_FB, MPO_DEBT, MPO_G)))
# BCEAO Tableau 1 (2019-2024), transcribed from the rendered page image (not the project's OCR file)
BCEAO_CA = {2019: -8.1, 2020: -10.9, 2021: -12.1, 2022: -19.9, 2023: -19.8, 2024: -11.3}
BCEAO_PI = {2023: -690.1, 2024: -1096.8}
BCEAO_GDP = {2023: 18619.5, 2024: 19893.0}

# ---------------- s9-current-account
c = chart("s9-current-account")
for s in c["data"]["series"]:
    n = s["name"]
    if "BCEAO" in n:
        ref = BCEAO_CA
        src = "BCEAO 2024 report Tableau 1 (PDF p.21, read from the page image)"
    elif "World Bank" in n:
        ref = MPO_CA
        src = "WB MPO Senegal April 2026"
    elif "Trade balance" in n:
        ref = BT[s["iso3"]]
        src = "imf_datamapper_BT_GDP.json"
    else:
        ref = BCA[s["iso3"]]
        src = "imf_datamapper_BCA_NGDPD.json"
    compare_series(L, "s9-current-account", s, ref, 1, raw=src)
r25, r23 = rk(BCA, 2025, True), rk(BCA, 2023, True)
L.add("s9-current-account takeaway+note+rank / 19.8 (2023), 11.5 (2024), 1.2 (2025) deficits; WB 2025 5.5; ranks 2025 95/193, 15/47 and 2023 184/193, 46/47 (1 = largest surplus); BCEAO 2024 -11.3; WB 2024 -12.5",
      "19.8, 11.5, 1.2, 5.5, 95/193, 15/47, 184/193, 46/47", f"{BCA['SEN'][2023]}, {BCA['SEN'][2024]}, {BCA['SEN'][2025]}, {MPO_CA[2025]}; 2025 {r25}; 2023 {r23}", "imf BCA_NGDPD + WB MPO + BCEAO",
      BCA["SEN"][2023] == -19.8 and BCA["SEN"][2024] == -11.5 and BCA["SEN"][2025] == -1.2 and MPO_CA[2025] == -5.5 and r25 == ((95, 193), (15, 47)) and r23 == ((184, 193), (46, 47)) and MPO_CA[2024] == -12.5)
L.add("s9-current-account note / exports 22.8% (2023), 32.4% (2025) of GDP; terms of trade 93 (2022) -> 121 (2025); net FDI 15.4% (2023) -> 3.3% (2025) (IMF REO)", "22.8, 32.4, 93, 121, 15.4, 3.3",
      f"{BX['SEN'][2023]:.2f}, {BX['SEN'][2025]:.2f}, {TTT['SEN'][2022]:.1f}, {TTT['SEN'][2025]:.1f}, {BFD['SEN'][2023]:.2f}, {BFD['SEN'][2025]:.2f}", "imf BX_GDP, TTT, BFD_GDP",
      close(22.8, BX["SEN"][2023], dec=1) and close(32.4, BX["SEN"][2025], dec=1) and close(93, TTT["SEN"][2022], dec=0) and close(121, TTT["SEN"][2025], dec=0) and close(15.4, BFD["SEN"][2023], dec=1) and close(3.3, BFD["SEN"][2025], dec=1),
      "the TTT file's base: check stated '2010 = 100'")
L.add("s9-current-account note / TTT index is 2010 = 100", "2010 = 100", f"TTT SEN 2010 = {TTT['SEN'].get(2010)}", "imf_datamapper_TTT.json", close(100, TTT["SEN"].get(2010), dec=0))

# ---------------- s9-debt
c = chart("s9-debt")
for s in c["data"]["series"]:
    if "World Bank" in s["name"]:
        compare_series(L, "s9-debt", s, MPO_DEBT, 1, raw="WB MPO Senegal April 2026")
    else:
        key = "SSA" if s["iso3"] == "SSF" else s["iso3"]
        compare_series(L, "s9-debt", s, DEBT[key], 1, raw="imf_datamapper_GGXWDG_NGDP.json" + (" (group SSA)" if key == "SSA" else ""))
d25, d23 = rk(DEBT, 2025, False), rk(DEBT, 2023, False)
L.add("s9-debt takeaway+note+rank / 128% (2025) vs 80% (2019); 120.6, 136.1, 127.7 (2023-25); WB 111.0, 122.7, 118.9; rise about 48 points; ranks 2025 182/191, 45/46; 2023 180/191, 43/46 (1 = lowest)",
      "128, 80, 120.6/136.1/127.7, 111.0/122.7/118.9, 48, 182/191, 45/46, 180/191, 43/46", f"{DEBT['SEN'][2025]}, {DEBT['SEN'][2019]}, {DEBT['SEN'][2023]}/{DEBT['SEN'][2024]}/{DEBT['SEN'][2025]}, {MPO_DEBT[2023]}/{MPO_DEBT[2024]}/{MPO_DEBT[2025]}, "
      f"{DEBT['SEN'][2025]-DEBT['SEN'][2019]:.1f}; 2025 {d25}; 2023 {d23}", "imf GGXWDG_NGDP + WB MPO",
      close(128, DEBT["SEN"][2025], dec=0) and close(80, DEBT["SEN"][2019], dec=0) and (DEBT["SEN"][2023], DEBT["SEN"][2024], DEBT["SEN"][2025]) == (120.6, 136.1, 127.7)
      and (MPO_DEBT[2023], MPO_DEBT[2024], MPO_DEBT[2025]) == (111.0, 122.7, 118.9) and close(48, DEBT["SEN"][2025] - DEBT["SEN"][2019], dec=0) and d25 == ((182, 191), (45, 46)) and d23 == ((180, 191), (43, 46)))

# ---------------- s9-fiscal-balance
c = chart("s9-fiscal-balance")
for s in c["data"]["series"]:
    if "World Bank" in s["name"]:
        compare_series(L, "s9-fiscal-balance", s, MPO_FB, 1, raw="WB MPO Senegal April 2026")
    elif "Revenue" in s["name"]:
        compare_series(L, "s9-fiscal-balance", s, REV["SEN"], 2, raw="imf_datamapper_GGRXG_GDP.json")
    else:
        compare_series(L, "s9-fiscal-balance", s, BAL["SEN"], 1, raw="imf_datamapper_GGXCNL_NGDP.json")
L.add("s9-fiscal-balance takeaway+note / revenue 19.7 (2023), 19.9 (2024), 20.3 (2025); deficit 13.7 (2024) -> 6.4 (2025) WEO", "19.7, 19.9, 20.3, 13.7, 6.4",
      f"{REV['SEN'][2023]:.2f}, {REV['SEN'][2024]:.2f}, {REV['SEN'][2025]:.2f}, {BAL['SEN'][2024]}, {BAL['SEN'][2025]}", "imf GGRXG_GDP + GGXCNL_NGDP",
      close(19.7, REV["SEN"][2023], dec=1) and close(19.9, REV["SEN"][2024], dec=1) and close(20.3, REV["SEN"][2025], dec=1) and BAL["SEN"][2024] == -13.7 and BAL["SEN"][2025] == -6.4)

# ---------------- s9-growth-split
c = chart("s9-growth-split")
for s in c["data"]["series"]:
    if "World Bank" in s["name"]:
        compare_series(L, "s9-growth-split", s, MPO_G, 1, raw="WB MPO Senegal April 2026 (constant market prices)")
    elif "Non-oil" in s["name"]:
        compare_series(L, "s9-growth-split", s, NOG["SEN"], 2, raw="imf_datamapper_NGDPXO_RPCH.json")
    else:
        compare_series(L, "s9-growth-split", s, GRO["SEN"], 1, raw="imf_datamapper_NGDP_RPCH.json")
g25 = rk(GRO, 2025, True)
reo_ssa = {k for k in NOG if k in SSA}
nog_r = rank_of({k: NOG[k][2025] for k in reo_ssa if 2025 in NOG[k]}, "SEN", True)
avg1519 = np.mean([NOG["SEN"][y] for y in range(2015, 2020)])
L.add("s9-growth-split takeaway+note+rank / 6.7 (2025), 6.5 (2024); non-oil 3.0 (2024), 2.2 (2025), avg 6.2 (2015-19); oil added 3.5 and 4.5 points; ranks 21/194, 8/47; non-oil 34 of 43 SSA in REO; WB 2024 6.1",
      "6.7, 6.5, 3.0, 2.2, 6.2, 3.5, 4.5, 21/194, 8/47, 34/43, 6.1", f"{GRO['SEN'][2025]}, {GRO['SEN'][2024]}, {NOG['SEN'][2024]:.2f}, {NOG['SEN'][2025]:.2f}, {avg1519:.2f}, {GRO['SEN'][2024]-NOG['SEN'][2024]:.2f}, {GRO['SEN'][2025]-NOG['SEN'][2025]:.2f}, {g25}, {nog_r}, {MPO_G.get(2024)}",
      "imf NGDP_RPCH + NGDPXO_RPCH + WB MPO", GRO["SEN"][2025] == 6.7 and GRO["SEN"][2024] == 6.5 and close(3.0, NOG["SEN"][2024], dec=1) and close(2.2, NOG["SEN"][2025], dec=1) and close(6.2, avg1519, dec=1)
      and close(3.5, GRO["SEN"][2024] - NOG["SEN"][2024], dec=1) and close(4.5, GRO["SEN"][2025] - NOG["SEN"][2025], dec=1) and g25 == ((21, 194), (8, 47)) and nog_r == (34, 43) and MPO_G.get(2024) == 6.1)

# ---------------- WDI JSON (inflation, CPI index, sector shares, oil rents, fuel share)


def wj(code):
    j = json.load(open(os.path.join(RAW, "worldbank", f"wdi_{code}_2000-2025.json")))
    out = {}
    for e in j[1]:
        if e["value"] is not None:
            out.setdefault(e["countryiso3code"], {})[int(e["date"])] = e["value"]
    return out


INF, CPIX = wj("FP.CPI.TOTL.ZG"), wj("FP.CPI.TOTL")
c = chart("s9-inflation-gap")
for s in c["data"]["series"]:
    compare_series(L, "s9-inflation-gap", s, {y: INF[s["iso3"]][y] - INF["EMU"][y] for y in YR}, 2, raw="worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json (country minus EMU)")
i25, i24 = rk(CPI, 2025, False), rk(CPI, 2024, False)
L.add("s9-inflation-gap takeaway+note+rank / gap 0.0 (2023), -1.5 (2024), -1.0 (2025); SEN 1.5% vs euro area 2.5% (2025, WDI); IMF 2025 inflation 1.4%, ranks 46/194, 11/47; 2024 16/194, 2/47 (1 = lowest)",
      "0.0, -1.5, -1.0, 1.5, 2.5, 1.4, 46/194, 11/47, 16/194, 2/47", f"{INF['SEN'][2023]-INF['EMU'][2023]:.3f}, {INF['SEN'][2024]-INF['EMU'][2024]:.3f}, {INF['SEN'][2025]-INF['EMU'][2025]:.3f}, {INF['SEN'][2025]:.2f}, {INF['EMU'][2025]:.2f}, {CPI['SEN'][2025]}, {i25}, {i24}",
      "wdi JSON + imf PCPIPCH", close(0.0, INF["SEN"][2023] - INF["EMU"][2023], dec=1) and close(-1.5, INF["SEN"][2024] - INF["EMU"][2024], dec=1) and close(-1.0, INF["SEN"][2025] - INF["EMU"][2025], dec=1)
      and close(1.5, INF["SEN"][2025], dec=1) and close(2.5, INF["EMU"][2025], dec=1) and CPI["SEN"][2025] == 1.4 and i25 == ((46, 194), (11, 47)) and i24 == ((16, 194), (2, 47)))
# RER under peg
c = chart("s9-rer-under-peg")
bil = {2010: 100.0}
for y in range(2011, 2026):
    bil[y] = bil[y - 1] * (1 + INF["SEN"][y] / 100) / (1 + INF["EMU"][y] / 100)
fra = {y: 100 * (CPIX["SEN"][y] / CPIX["SEN"][2010]) / (CPIX["FRA"][y] / CPIX["FRA"][2010]) for y in YR}
reer = {y: 100 * REER["SEN"][y] / REER["SEN"][2010] for y in YR}
neer = {y: 100 * NEER["SEN"][y] / NEER["SEN"][2010] for y in YR}
for s in c["data"]["series"]:
    ref = reer if s["name"].startswith("Real effective") else neer if s["name"].startswith("Nominal") else fra if "France" in s["name"] else bil
    compare_series(L, "s9-rer-under-peg", s, ref, 2, raw="imf EREER/ENEER rebased 2010; WDI inflation cumulated; WDI CPI index SEN/FRA")
chg = lambda d, a, b: 100 * (d[b] / d[a] - 1)  # noqa: E731
reo_ssa_r = {k: 100 * (REER[k][2025] / REER[k][2022] - 1) for k in REER if k in SSA and 2025 in REER[k] and 2022 in REER[k]}
rr = rank_of(reo_ssa_r, "SEN", False)
L.add("s9-rer-under-peg takeaway+note+rank / REER +8.2%, NEER +13.3%, bilateral -2.4% (2022-25); since 2023 REER +5.7%, bilateral -2.4%; France check 106.5, +0.3% since 2022; rank 25 of 42 SSA (1 = smallest rise)",
      "8.2, 13.3, -2.4, 5.7, -2.4, 106.5, 0.3, 25/42", f"{chg(reer,2022,2025):.2f}, {chg(neer,2022,2025):.2f}, {chg(bil,2022,2025):.2f}, {chg(reer,2023,2025):.2f}, {chg(bil,2023,2025):.2f}, {fra[2025]:.2f}, {chg(fra,2022,2025):.2f}, {rr}",
      "imf EREER/ENEER + WDI", close(8.2, chg(reer, 2022, 2025), dec=1) and close(13.3, chg(neer, 2022, 2025), dec=1) and close(-2.4, chg(bil, 2022, 2025), dec=1) and close(5.7, chg(reer, 2023, 2025), dec=1)
      and close(-2.4, chg(bil, 2023, 2025), dec=1) and close(106.5, fra[2025], dec=1) and close(0.3, chg(fra, 2022, 2025), dec=1) and rr == (25, 42))
# Ghana real rate
c = chart("s9-ghana-real-rate")
for s in c["data"]["series"]:
    base = 2011 if s["iso3"] == "GHA" else 2025
    src = REER if "real" in s["name"] else NEER
    compare_series(L, "s9-ghana-real-rate", s, {y - base: 100 * src[s["iso3"]][y] / src[s["iso3"]][base] for y in src[s["iso3"]] if y >= base - 6}, 2, raw="imf EREER/ENEER rebased to first full oil year")
gr = {y: 100 * REER["GHA"][y] / REER["GHA"][2010] for y in range(2005, 2026)}
gn = {y: 100 * NEER["GHA"][y] / NEER["GHA"][2010] for y in range(2005, 2026)}
gi1, gi0 = np.mean([CPI["GHA"][y] for y in range(2011, 2016)]), np.mean([CPI["GHA"][y] for y in range(2005, 2010)])
L.add("s9-ghana-real-rate takeaway+note / GHA REER 100 -> 65.0 (-35.0%), NEER 100 -> 43.2 (-56.8%) 2010-15; inflation 11.8% (2011-15) after 13.4% (2005-09); GHA REER +27.1% in 2025",
      "65.0, -35.0, 43.2, -56.8, 11.8, 13.4, 27.1", f"{gr[2015]:.2f}, {gr[2015]-100:.2f}, {gn[2015]:.2f}, {gn[2015]-100:.2f}, {gi1:.2f}, {gi0:.2f}, {chg(REER['GHA'],2024,2025):.2f}", "imf EREER/ENEER/PCPIPCH",
      close(65.0, gr[2015], dec=1) and close(43.2, gn[2015], dec=1) and close(11.8, gi1, dec=1) and close(13.4, gi0, dec=1) and close(27.1, chg(REER["GHA"], 2024, 2025), dec=1))
# sector shares
MAN, AGR, SRV = wj("NV.IND.MANF.ZS"), wj("NV.AGR.TOTL.ZS"), wj("NV.SRV.TOTL.ZS")
c = chart("s9-sector-shares")
for s in c["data"]["series"]:
    d = MAN if s["name"].startswith("Manuf") else AGR if s["name"].startswith("Agri") else SRV
    compare_series(L, "s9-sector-shares", s, d["SEN"], 2, raw="worldbank/wdi_NV.*.json (SEN)")
L.add("s9-sector-shares takeaway+note / manufacturing 17.0 (2015), 14.5 (2023), 13.2 (2025); services 51.4, 49.6, 46.3; agriculture 14.3, 17.4, 17.1", "as stated",
      f"{MAN['SEN'][2015]:.2f} {MAN['SEN'][2023]:.2f} {MAN['SEN'][2025]:.2f}; {SRV['SEN'][2015]:.2f} {SRV['SEN'][2023]:.2f} {SRV['SEN'][2025]:.2f}; {AGR['SEN'][2015]:.2f} {AGR['SEN'][2023]:.2f} {AGR['SEN'][2025]:.2f}", "wdi JSON",
      all(close(a, b, dec=1) for a, b in [(17.0, MAN["SEN"][2015]), (14.5, MAN["SEN"][2023]), (13.2, MAN["SEN"][2025]), (51.4, SRV["SEN"][2015]), (49.6, SRV["SEN"][2023]), (46.3, SRV["SEN"][2025]),
                                          (14.3, AGR["SEN"][2015]), (17.4, AGR["SEN"][2023]), (17.1, AGR["SEN"][2025])]))
# what-to-watch: primary income
L.add("s9-what-to-watch / BCEAO primary income balance -5.5% of GDP (2024), -3.7% (2023)", "-5.5, -3.7", f"{100*BCEAO_PI[2024]/BCEAO_GDP[2024]:.2f}, {100*BCEAO_PI[2023]/BCEAO_GDP[2023]:.2f}",
      "BCEAO 2024 Tableau 1 (page image)", close(-5.5, 100 * BCEAO_PI[2024] / BCEAO_GDP[2024], dec=1) and close(-3.7, 100 * BCEAO_PI[2023] / BCEAO_GDP[2023], dec=1))
# Ghana before/after table: IMF and WDI rows
RENT, = (wj("NY.GDP.PETR.RT.ZS"),)
c = chart("s9-ghana-before-after")


def avg(d, a, b):
    xs = [d[y] for y in range(a, b + 1) if y in d]
    return np.mean(xs) if xs else None


rowdefs = {"Oil rents": (RENT, 1), "Government revenue": (REV, 1), "Overall fiscal": (BAL, 1), "General government gross debt": (DEBT, 1), "Current account": (BCA, 1), "Inflation": (CPI, 1),
           "Real effective": (REER, 1), "Nominal effective": (NEER, 1), "Real non-oil": (NOG, 1), "Manufacturing": (MAN, 1), "Agriculture": (AGR, 1)}
bad = []
checked = 0
for row in c["data"]["rows"]:
    key = next((k for k in rowdefs if row[0].startswith(k)), None)
    if key is None:
        continue
    d, dec = rowdefs[key]
    if key in ("Real effective", "Nominal effective"):
        gh = {y: 100 * d["GHA"][y] / d["GHA"][2010] for y in d["GHA"]}
        se = {y: 100 * d["SEN"][y] / d["SEN"][2010] for y in d["SEN"]}
    else:
        gh, se = d["GHA"], d["SEN"]
    der = [avg(gh, 2005, 2009), gh.get(2011), avg(gh, 2012, 2015), avg(se, 2019, 2023), se.get(2025)]
    for shown, dv in zip(row[1:], der):
        checked += 1
        if dv is None:
            if shown not in ("n/a",):
                bad.append((row[0][:30], shown, None))
            continue
        try:
            sv = float(str(shown).split(" ")[0])
        except ValueError:
            bad.append((row[0][:30], shown, round(dv, 2)))
            continue
        if not close(sv, dv, dec=1):
            bad.append((row[0][:30], shown, round(dv, 3)))
oil_sen = avg(RENT["SEN"], 2019, 2023)
L.add("s9-ghana-before-after / 11 IMF and WDI rows x 5 cells (averages over the stated windows; effective rates rebased 2010 = 100)", f"{checked} cells", bad or "all equal", "imf WEO/REO + wdi JSON", not bad,
      f"SEN oil rents window has data for {sorted(y for y in RENT['SEN'] if 2019 <= y <= 2023)}")
rev_jump = REV["GHA"][2011] - REV["GHA"][2010]
L.add("s9-ghana-before-after takeaway+note / GHA revenue +2.4 points in 2011; debt 33% (2010) -> 54% (2015); non-oil growth 4.8 (2012-15) vs 6.2 before; GHA debt peak 92.7% (2022), 48.8% (2025); manufacturing 5.7% (2012) -> 11.6% (2013)",
      "2.4, 33, 54, 4.8, 6.2, 92.7, 48.8, 5.7, 11.6", f"{rev_jump:.2f}, {DEBT['GHA'][2010]}, {DEBT['GHA'][2015]}, {avg(NOG['GHA'],2012,2015):.2f}, {avg(NOG['GHA'],2005,2009):.2f}, max {max(DEBT['GHA'].items(), key=lambda kv: kv[1])}, {DEBT['GHA'][2025]}, {MAN['GHA'][2012]:.2f}, {MAN['GHA'][2013]:.2f}",
      "imf + wdi", close(2.4, rev_jump, dec=1) and close(33, DEBT["GHA"][2010], dec=0) and close(54, DEBT["GHA"][2015], dec=0) and close(4.8, avg(NOG["GHA"], 2012, 2015), dec=1) and close(6.2, avg(NOG["GHA"], 2005, 2009), dec=1)
      and max(DEBT["GHA"].items(), key=lambda kv: kv[1]) == (2022, 92.7) and DEBT["GHA"][2025] == 48.8 and close(5.7, MAN["GHA"][2012], dec=1) and close(11.6, MAN["GHA"][2013], dec=1))
L.add("s9-ghana-oil-exports note / WDI oil rents GHA 0.4% (2010) -> 5.1% (2011)", "0.4, 5.1", f"{RENT['GHA'][2010]:.2f}, {RENT['GHA'][2011]:.2f}", "worldbank/wdi_NY.GDP.PETR.RT.ZS_2000-2025.json",
      close(0.4, RENT["GHA"][2010], dec=1) and close(5.1, RENT["GHA"][2011], dec=1))
FUEL = wj("TX.VAL.FUEL.ZS.UN")
L.add("s9-ghana-oil-exports note / WDI fuel share puts Ghana's 2011 share at 40.4%", "40.4", f"{FUEL['GHA'][2011]:.2f}", "worldbank/wdi_TX.VAL.FUEL.ZS.UN_2000-2025.json", close(40.4, FUEL["GHA"][2011], dec=1))
# s9-what-to-watch table: readings repeated from the charts above
c = chart("s9-what-to-watch")
L.add("s9-what-to-watch / readings repeat values re-derived above (inflation gap, REER 101.1 and +8.2%, rank 25/42, bilateral 97.7, non-oil growth, manufacturing, revenue, debt 127.7 and ranks, WB 118.9 and 118.2, CA, primary income)",
      "13 rows", f"REER 2025 {reer[2025]:.2f}; bilateral 2025 {bil[2025]:.2f}; WB debt 2028 {MPO_DEBT[2028]}", "as above",
      close(101.1, reer[2025], dec=1) and close(97.7, bil[2025], dec=1) and MPO_DEBT[2028] == 118.2)
L.dump()
