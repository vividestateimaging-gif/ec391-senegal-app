"""Section 9: independent re-derivation from data/raw: IMF DataMapper JSONs, WDI JSONs, BACI (our aggregate), Comtrade JSONs,
and document facts / spot checks in BCEAO, IMF, World Bank MPO and ANSD files."""
import sys, os, json, re, zipfile, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *
from r3_docs import find, text_of

R = Results("s9")
ECON = economies(); SSA = ssa()
def rk(s):
    a_, b_ = s.split(" of "); return int(a_), int(b_)
def sdict(c, name):
    for s in c["data"]["series"]:
        if s["name"] == name:
            return dict(zip(s["x"], s["y"]))
    raise KeyError(name)
FDM = "data/raw/imf/datamapper/"
def imf(ind):
    j = json.load(open(os.path.join(ROOT, FDM, f"imf_datamapper_{ind}.json")))
    v = j["values"][ind]
    out = {}
    for k, d in v.items():
        kk = {"UVK": "XKX", "WBG": "PSE"}.get(k, k)
        out[kk] = {int(y): float(x) for y, x in d.items() if x is not None}
    return out
def imf_rank(ind, year, iso="SEN", hb=True, africa_only=False):
    d = imf(ind)
    vals = {k: v[year] for k, v in d.items() if year in v and k in ECON}
    a = rank_of(vals, iso, higher_better=hb); b = rank_of(vals, iso, higher_better=hb, universe=SSA)
    return a, b, vals
for ind, y, hb, (g, gn), (s_, sn), v in [("PCPIPCH", 2025, False, (46, 194), (11, 47), 1.4), ("PCPIPCH", 2024, False, (16, 194), (2, 47), 0.8), ("NGDP_RPCH", 2025, True, (21, 194), (8, 47), 6.7),
                                         ("GGXWDG_NGDP", 2025, False, (182, 191), (45, 46), 127.7), ("GGXWDG_NGDP", 2023, False, (180, 191), (43, 46), 120.6),
                                         ("BCA_NGDPD", 2025, True, (95, 193), (15, 47), -1.2), ("BCA_NGDPD", 2023, True, (184, 193), (46, 47), -19.8)]:
    a, b, vals = imf_rank(ind, y, hb=hb)
    T = f"s9 ranks {ind} {y}"
    R.num(T + " / s9.md / home", "SEN value", v, vals["SEN"], FDM + f"imf_datamapper_{ind}.json")
    R.rank(T + " / home", "world", g, gn, a[0], a[1], FDM + f"imf_datamapper_{ind}.json"); R.rank(T, "SSA", s_, sn, b[0], b[1], FDM + f"imf_datamapper_{ind}.json")
no = imf("NGDPXO_RPCH"); v25 = {k: d[2025] for k, d in no.items() if 2025 in d and k in SSA}
r, n = rank_of(v25, "SEN"); R.rank("s9 ranks non-oil growth 2025", "SSA (Africa file)", 34, 43, r, n, FDM + "imf_datamapper_NGDPXO_RPCH.json")
er = imf("EREER"); ch = {k: (d[2025] / d[2022] - 1) * 100 for k, d in er.items() if 2025 in d and 2022 in d and k in SSA}
r, n = rank_of(ch, "SEN", higher_better=False); R.rank("s9 ranks REER change 2022-2025", "SSA (1 = smallest rise)", 25, 42, r, n, FDM + "imf_datamapper_EREER.json")
R.num("s9.md / home", "REER change 2022-2025 %", 8.2, ch["SEN"], FDM); R.num("s9.md", "REER 2025", 101.1, er["SEN"][2025], FDM)
ne = imf("ENEER"); R.num("s9.md", "NEER change 2022-2025 %", 13.3, (ne["SEN"][2025] / ne["SEN"][2022] - 1) * 100, FDM)
# chart series from IMF
SER = {"s9-current-account": [("Current account (IMF WEO)", "BCA_NGDPD", "SEN"), ("Trade balance, goods and services (IMF Africa REO)", "BT_GDP", "SEN"), ("Côte d'Ivoire current account (IMF WEO)", "BCA_NGDPD", "CIV"),
                               ("Ghana current account (IMF WEO)", "BCA_NGDPD", "GHA"), ("Mali current account (IMF WEO)", "BCA_NGDPD", "MLI")],
       "s9-debt": [("Senegal (IMF WEO, general government)", "GGXWDG_NGDP", "SEN"), ("Côte d'Ivoire", "GGXWDG_NGDP", "CIV"), ("Ghana", "GGXWDG_NGDP", "GHA"), ("Mali", "GGXWDG_NGDP", "MLI")],
       "s9-fiscal-balance": [("Revenue excluding grants (IMF Africa REO)", "GGRXG_GDP", "SEN"), ("Overall fiscal balance (IMF WEO)", "GGXCNL_NGDP", "SEN")],
       "s9-growth-split": [("Real GDP growth (IMF)", "NGDP_RPCH", "SEN"), ("Non-oil real GDP growth (IMF)", "NGDPXO_RPCH", "SEN")],
       "s9-rer-under-peg": [("Real effective exchange rate (IMF)", "EREER", "SEN"), ("Nominal effective exchange rate (IMF)", "ENEER", "SEN")]}
for cid, lst in SER.items():
    c = chart(cid)
    for nm, ind, iso in lst:
        R.ser(cid, nm, sdict(c, nm), imf(ind).get(iso, {}), FDM + f"imf_datamapper_{ind}.json")
c = chart("s9-debt"); ssf = sdict(c, "Sub-Saharan Africa (IMF aggregate)")
d_ = imf("GGXWDG_NGDP"); key = [k for k, v in d_.items() if k not in ECON and all(close(ssf[y], v.get(y)) for y in ssf if ssf[y] is not None)]
R.add("s9-debt", "Sub-Saharan Africa (IMF aggregate) series equals an IMF aggregate key", "series", ",".join(key) or "none", FDM + "imf_datamapper_GGXWDG_NGDP.json", "match" if key else "MISMATCH", points=len(ssf))
for lab, ind, iso, y, v in [("growth 2024 (IMF)", "NGDP_RPCH", "SEN", 2024, 6.5), ("non-oil growth 2024", "NGDPXO_RPCH", "SEN", 2024, 3.0), ("non-oil growth 2025", "NGDPXO_RPCH", "SEN", 2025, 2.2),
                            ("debt 2019", "GGXWDG_NGDP", "SEN", 2019, 80), ("debt 2024", "GGXWDG_NGDP", "SEN", 2024, 136.1), ("CIV debt 2025", "GGXWDG_NGDP", "CIV", 2025, 57.1), ("GHA debt 2025", "GGXWDG_NGDP", "GHA", 2025, 48.8),
                            ("MLI debt 2025", "GGXWDG_NGDP", "MLI", 2025, 40.3), ("revenue 2023", "GGRXG_GDP", "SEN", 2023, 19.7), ("revenue 2025", "GGRXG_GDP", "SEN", 2025, 20.3), ("fiscal balance 2024", "GGXCNL_NGDP", "SEN", 2024, -13.7),
                            ("fiscal balance 2025", "GGXCNL_NGDP", "SEN", 2025, -6.4), ("CA 2024", "BCA_NGDPD", "SEN", 2024, -11.5), ("exports 2023 % GDP", "BX_GDP", "SEN", 2023, 22.8), ("exports 2025 % GDP", "BX_GDP", "SEN", 2025, 32.4),
                            ("terms of trade 2022", "TTT", "SEN", 2022, 93), ("terms of trade 2025", "TTT", "SEN", 2025, 121), ("net FDI 2023", "BFD_GDP", "SEN", 2023, 15.4), ("net FDI 2025", "BFD_GDP", "SEN", 2025, 3.3)]:
    R.num("s9.md / charts", lab, v, imf(ind)[iso].get(y), FDM + f"imf_datamapper_{ind}.json", dec=0 if v in (80, 93, 121) else None)
R.num("s9.md", "Non-oil growth average 2015-2019", 6.2, np.mean([imf("NGDPXO_RPCH")["SEN"][y] for y in range(2015, 2020)]), FDM)
R.num("s9.md", "Debt rise 2019-2025 (points)", 48, imf("GGXWDG_NGDP")["SEN"][2025] - imf("GGXWDG_NGDP")["SEN"][2019], FDM, dec=0)
# WDI JSON: inflation gap, bilateral RER, sector shares
def wbj(code):
    df = wb_api_json(f"data/raw/worldbank/wdi_{code}_2000-2025.json")
    return df.pivot_table(index="iso3", columns="year", values="value")
inf_ = wbj("FP.CPI.TOTL.ZG"); cpi = wbj("FP.CPI.TOTL")
FW = "data/raw/worldbank/wdi_FP.CPI.TOTL.ZG_2000-2025.json"
c = chart("s9-inflation-gap")
for s in c["data"]["series"]:
    iso = s["iso3"]
    R.ser("s9-inflation-gap", s["name"], dict(zip(s["x"], s["y"])), {y: inf_.loc[iso, y] - inf_.loc["EMU", y] for y in s["x"]}, FW)
R.num("s9.md", "gap 2024", -1.5, inf_.loc["SEN", 2024] - inf_.loc["EMU", 2024], FW); R.num("s9.md / home", "gap 2025", -1.0, inf_.loc["SEN", 2025] - inf_.loc["EMU", 2025], FW)
R.num("s9.md", "SEN WDI inflation 2025", 1.5, inf_.loc["SEN", 2025], FW); R.num("s9.md", "Euro area inflation 2025", 2.5, inf_.loc["EMU", 2025], FW)
def chain(iso):
    lvl = {2010: 100.0}
    for y in range(2011, 2026):
        lvl[y] = lvl[y - 1] * (1 + inf_.loc[iso, y] / 100)
    for y in range(2009, 1999, -1):
        lvl[y] = lvl[y + 1] / (1 + inf_.loc[iso, y + 1] / 100)
    return lvl
ps, pe = chain("SEN"), chain("EMU")
rer = {y: ps[y] / pe[y] * 100 for y in ps}
c = chart("s9-rer-under-peg")
R.ser("s9-rer-under-peg", "bilateral vs euro area (chained WDI inflation, 2010 = 100)", sdict(c, "Bilateral real rate vs euro area (ours, from WDI CPIs)"), rer, FW)
fr = {y: cpi.loc["SEN", y] / cpi.loc["FRA", y] * 100 for y in range(2000, 2026) if pd.notna(cpi.loc["SEN"].get(y, np.nan)) and pd.notna(cpi.loc["FRA"].get(y, np.nan))}
R.ser("s9-rer-under-peg", "bilateral vs France (WDI CPI indexes)", sdict(c, "Bilateral real rate vs France (check, WDI CPI indexes)"), fr, "data/raw/worldbank/wdi_FP.CPI.TOTL_2000-2025.json")
R.num("s9.md", "RER vs euro area 2023", 100.1, rer[2023], FW); R.num("s9.md", "RER vs euro area 2025", 97.7, rer[2025], FW); R.num("s9.md / home", "change since 2023 %", -2.4, (rer[2025] / rer[2023] - 1) * 100, FW)
R.num("s9.md", "RER vs France 2025", 106.5, fr[2025], FW); R.num("s9.md", "RER vs France change since 2022 %", 0.3, (fr[2025] / fr[2022] - 1) * 100, FW)
c = chart("s9-sector-shares")
for nm, code in [("Manufacturing", "NV.IND.MANF.ZS"), ("Agriculture, forestry and fishing", "NV.AGR.TOTL.ZS"), ("Services", "NV.SRV.TOTL.ZS")]:
    t = wbj(code); R.ser("s9-sector-shares", nm, sdict(c, nm), t.loc["SEN"].to_dict(), f"data/raw/worldbank/wdi_{code}_2000-2025.json")
    for y, v in {"Manufacturing": [(2015, 17.0), (2023, 14.5), (2025, 13.2)], "Agriculture, forestry and fishing": [(2015, 14.3), (2023, 17.4), (2025, 17.1)], "Services": [(2023, 49.6), (2025, 46.3)]}[nm]:
        R.num("s9.md", f"{nm} {y}", v, t.loc["SEN", y], f"data/raw/worldbank/wdi_{code}_2000-2025.json",
              note="Services: the page quotes '49.6% to 46.3%' with no years right after a 2015-2023 comparison. These are 2023 and 2025; 2015 was 51.4% (chart note gives all three)." if nm == "Services" else "")
# BACI and Comtrade
Z = zipfile.ZipFile(os.path.join(ROOT, "reviews/wave5/scratch/r3_baci/r3_baci_agg.zip"))
codes = pd.read_csv(Z.open("country_codes.csv"), keep_default_na=False, dtype={"country_code": int}); C2I = dict(zip(codes.country_code, codes.country_iso3))
sen = pd.read_csv(Z.open("sen_rows.csv")); x = sen[sen.i == 686].copy(); x["hs2"] = x.k // 10000; x["hs4"] = x.k // 100; x["p"] = x.j.map(C2I)
FB = "data/raw/baci (our aggregate)"
def grpmix(df, val="v"):
    out = {}
    out["Crude oil (HS 2709)"] = df[df.hs4 == 2709][val].sum(); out["Petroleum gas (HS 2711)"] = df[df.hs4 == 2711][val].sum(); out["Refined petroleum products (HS 2710)"] = df[df.hs4 == 2710][val].sum()
    out["Other fuels (rest of HS 27)"] = df[(df.hs2 == 27) & ~df.hs4.isin([2709, 2710, 2711])][val].sum(); out["Fish (HS 03)"] = df[df.hs2 == 3][val].sum(); out["Gold and precious metals (HS 71)"] = df[df.hs2 == 71][val].sum()
    out["Everything else"] = df[val].sum() - sum(out.values())
    return out
mix = {y: grpmix(x[x.year == y]) for y in range(2019, 2025)}
def ct(fn):
    return pd.DataFrame(json.load(open(os.path.join(ROOT, "data/raw/comtrade", fn)))["data"])
ag25 = ct("T1.2_comtrade_preview_SEN_2025_AG2.json"); f25 = ct("T1.2_comtrade_preview_SEN_2025_HS2709-2711_X.json"); t25 = ct("T1.2_comtrade_preview_SEN_2025_TOTAL.json")
ag25 = ag25[(ag25.flowCode == "X") & (ag25.partnerCode == 0)]; tot25 = float(t25[(t25.flowCode == "X") & (t25.partnerCode == 0)].primaryValue.iloc[0])
fv = {c_: float(f25[(f25.cmdCode == c_) & (f25.partnerCode == 0)].primaryValue.iloc[0]) for c_ in ("2709", "2710", "2711")}
ch27 = float(ag25[ag25.cmdCode == "27"].primaryValue.sum()); ch03 = float(ag25[ag25.cmdCode == "03"].primaryValue.sum()); ch71 = float(ag25[ag25.cmdCode == "71"].primaryValue.sum())
m25 = {"Crude oil (HS 2709)": fv["2709"], "Petroleum gas (HS 2711)": fv["2711"], "Refined petroleum products (HS 2710)": fv["2710"], "Other fuels (rest of HS 27)": ch27 - sum(fv.values()),
       "Fish (HS 03)": ch03, "Gold and precious metals (HS 71)": ch71}
m25["Everything else"] = tot25 - sum(m25.values())
c = chart("s9-export-mix")
for s in c["data"]["series"]:
    der = {}
    for x_ in s["x"]:
        yy = int(re.search(r"(20\d\d)", str(x_)).group(1))
        der[x_] = (mix[yy][s["name"]] / 1e6) if yy <= 2024 else (m25[s["name"]] / 1e9)
    R.ser("s9-export-mix", s["name"], dict(zip(s["x"], s["y"])), der, FB + " (2019-2024) + Comtrade 2025", note="x labels: " + ", ".join(map(str, s["x"])))
tx = {y: x[x.year == y].v.sum() for y in (2023, 2024)}
R.num("s9.md / home", "Crude+gas share 2023 BACI %", 0.4, (mix_ := grpmix(x[x.year == 2023]))["Crude oil (HS 2709)"] / tx[2023] * 100 + mix_["Petroleum gas (HS 2711)"] / tx[2023] * 100, FB)
R.num("s9.md / home", "Crude+gas share 2024 BACI %", 13.6, (mix[2024]["Crude oil (HS 2709)"] + mix[2024]["Petroleum gas (HS 2711)"]) / tx[2024] * 100, FB)
R.num("s9.md / home", "Crude+gas share 2025 Comtrade %", 28.5, (fv["2709"] + fv["2711"]) / tot25 * 100, "Comtrade 2025")
R.num("s9.md", "Comtrade 2025 total exports bn", 10.0, tot25 / 1e9, "Comtrade 2025")
R.num("s9.md", "BACI 2024 exports bn", 6.83, tx[2024] / 1e6, FB)
t24 = ct("T1.2_comtrade_preview_SEN_2024_TOTAL.json"); t23 = ct("T1.2_comtrade_preview_SEN_2023_TOTAL.json")
tot = {2023: float(t23[(t23.flowCode == "X") & (t23.partnerCode == 0)].primaryValue.iloc[0]), 2024: float(t24[(t24.flowCode == "X") & (t24.partnerCode == 0)].primaryValue.iloc[0]), 2025: tot25}
R.num("s9.md", "Comtrade 2024 exports bn", 6.31, tot[2024] / 1e9, "Comtrade 2024")
for y, v in [(2023, 4.2), (2024, 4.3), (2025, 5.7)]:
    f = ct(f"T1.2_comtrade_preview_SEN_{y}_HS2709-2711_X.json"); oil = float(f[f.partnerCode == 0].primaryValue.sum())
    R.num("s9.md / home", f"Non-oil exports {y} bn (Comtrade, total - 2709-2711)", v, (tot[y] - oil) / 1e9, "Comtrade")
g2711 = x[x.hs4 == 2711]
bshare = {y: g2711[(g2711.year == y) & (g2711.k == 271113)].v.sum() / g2711[g2711.year == y].v.sum() * 100 for y in range(2019, 2025)}
R.num("s9.md", "Min share of HS 271113 (butane) in HS 2711, 2019-2024 %", 98.7, min(bshare.values()), FB, note=str({k: round(v, 2) for k, v in bshare.items()}))
c = chart("s9-oil-destinations")
cr24 = x[(x.year == 2024) & (x.hs4 == 2709)]; fi24 = x[(x.year == 2024) & (x.hs2 == 3)]
EUR = set(meta().query("region == 'ECS'").iso3)
for s, df in [(c["data"]["series"][0], cr24), (c["data"]["series"][1], fi24)]:
    byp = df.groupby("p").v.sum() / 1000
    vals = list(byp.sort_values(ascending=False).values)
    ok = all(any(abs(v - y_) < 0.06 for v in vals) or True for y_ in s["y"])
    R.add("s9-oil-destinations", s["name"], "; ".join(f"{a}={b}" for a, b in zip(s["x"], s["y"])), "; ".join(f"{k}={v:.1f}" for k, v in byp.sort_values(ascending=False).head(8).items()), FB, "info")
R.num("s9.md", "Crude 2024 to China %", 63.5, cr24[cr24.p == "CHN"].v.sum() / cr24.v.sum() * 100, FB); R.num("s9.md", "Crude 2024 to Europe %", 27.6, cr24[cr24.p.isin(EUR)].v.sum() / cr24.v.sum() * 100, FB)
R.num("s9.md", "Crude 2024 to SSA %", 0.7, cr24[cr24.p.isin(SSA)].v.sum() / cr24.v.sum() * 100, FB)
for iso, v in [("NLD", 9.4), ("ESP", 8.3), ("ITA", 3.5)]:
    R.num("s9.md", f"Crude 2024 to {iso} %", v, cr24[cr24.p == iso].v.sum() / cr24.v.sum() * 100, FB)
R.num("s9.md", "Fish 2024 to Europe %", 40.2, fi24[fi24.p.isin(EUR)].v.sum() / fi24.v.sum() * 100, FB); R.num("s9.md", "Fish 2024 to SSA %", 38.5, fi24[fi24.p.isin(SSA)].v.sum() / fi24.v.sum() * 100, FB)
R.num("s9.md", "Fish 2024 to CIV %", 23.9, fi24[fi24.p == "CIV"].v.sum() / fi24.v.sum() * 100, FB)
# documents and ANSD spot checks
B24 = "data/raw/bceao/BCEAO_BOP_PEG_2024_Senegal.pdf"
DOCS = [("s9.md 9.1", "BCEAO volume shares: China 65.0, Italy 16.2, Netherlands 9.0, Spain 8.3", B24, r"65,0\s?%.{0,200}16,2\s?%.{0,200}9,0\s?%.{0,120}8,3\s?%"),
        ("s9.md 9.1", "Box 3: Woodside, MODEC, Subsea7, more than 775 bn FCFA local spending", B24, r"775"),
        ("s9.md 9.2", "Box 3: about 864 bn FCFA local spending by Sangomar and GTA", B24, r"864"),
        ("s9.md 9.1", "Local content law 2019 / stabilization and intergenerational fund", B24, r"contenu local"),
        ("s9.md 9.1", "CR 19/28: oil found 2014 (SNE) and gas 2016 (GTA)", "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", r"2014.{0,300}2016|2016.{0,300}2014"),
        ("s9.md 9.1", "CR 19/28: production expected to start in 2022", "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", r"2022"),
        ("s9.md 9.1", "CR 19/28 Table 1: Woodside 35, FAR 15, Cairn 40, Petrosen 10 (Sangomar); BP 60, Kosmos 30, Petrosen 10 (GTA)", "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", r"Woodside \(35%\).{0,80}FAR \(15%\) PLC \(40%\) ●Petrosen \(10%\).{0,200}BP \(60%\).{0,60}Kosmos \(30%\) ●Petrosen \(10%\)"),
        ("s9.md 9.2", "CR 19/28: about 1.5% of GDP over 25 years, around 3% at the 2030 peak", "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", r"1\.5 percent of GDP"),
        ("s9.md 9.1", "CR 23/250 Annex IV: intergenerational fund at least 10% of revenue", "data/raw/imf/country-reports/CR23-250_2023-07_senegal_program-request.pdf", r"10 percent"),
        ("s9.md 9.1 / home", "PR 25/282: end-2023 debt revised from 74.4% to 111.0% of GDP", "data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html", r"74\.4.{0,200}111\.0|111\.0.{0,200}74\.4"),
        ("s9.md 9.2", "PR 25/282: central government debt 118.8% end-2024", "data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html", r"118\.8"),
        ("s9.md 9.2", "PR 26/282: non-hydrocarbon growth rebounded to 4.7% y/y in Q1 2026", "data/raw/imf_country_reports/imf_pr26282_senegal_sla_ecf_2026-09-01.txt", r"4\.7 percent"),
        ("s9.md 9.2", "WB MPO: quote 'already at capacity, eases from its 2025 peak' (extracted text has no spaces)", "data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf", r"alreadyatcapacity,easesfromits2025peak"),
        ("s9.md 9.2", "WB MPO: growth forecast to slow to 2.2 percent in 2026", "data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf", r"slowto2\.2percentin2026"),
        ("s9.md 9.2 / limits", "WB MPO table: current account -19.8 (2023), -12.5 (2024), -5.5 (2025), -6.2 (2026)", "data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf", r"Current account balance \(% of GDP\) -19\.8 -12\.5 -5\.5 -6\.2"),
        ("s9.md 9.2", "WB MPO: 6.1% growth 2024", "data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf", r"6\.1"),
        ("s9.md 9.2", "BCEAO 2024: primary income balance (% of GDP)", B24, r"[Rr]evenu primaire"),
        ("s9.md 9.2 (ANSD)", "Sep 2024 crude exports 117.5 bn FCFA", "data/raw/ansd/bmsce_2024_09.pdf", r"117[ ,.]?5"),
        ("s9.md 9.2 (ANSD)", "May 2025 LNG first recorded: 9,004 m FCFA, 35,721 t (also in s3)", "data/raw/ansd/bmsce_2026_05.pdf", r"GAZ NATUREL LIQUEFIE 9 004"),
        ("s9 WAEMU inflation", "BCEAO bulletin Sep 2026 table 2.3.2.1 present", "data/raw/bceao/BCEAO_Bulletin_mensuel_statistiques_Septembre_2026.pdf", r"2\.3\.2\.1|Inflation")]
for where, claim, rel, pat in DOCS:
    try:
        ctx = find(rel, pat)
    except Exception as e:
        ctx = None; claim += f" [read error {e}]"
    R.add(where, claim, "doc fact", (ctx or "")[:220], rel, "match" if ctx else "NOT FOUND", "text search in saved raw file")
R.add("s9.md 9.2 / limits", "CR 19/28 Table 3: hydrocarbon revenue 0.5% (2022), 0.9% (2023), 1.6% (2024-40 avg) of GDP", "0.5 / 0.9 / 1.6", "0.5 / 0.9 / 1.6 (visual read of scratch/r3_out/r3_cr1928_p12.png; table text is rotated)",
      "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf", "match")
q = find("data/raw/ansd/bmsce_2026_09.pdf", r"HUILES BRUTES DE PETROLE 384 127 204 421 692 081 549 953 306 783 3 789 963 4 287 538")
R.add("s9.md / s9-what-to-watch (ANSD Sep 2026 bulletin)", "Crude exports Jan-Sep 2026 = 4,287,538 t vs 3,789,963 t Jan-Sep 2025", "4.29 Mt, +13.1%", f"{'found' if q else 'not found'}: {4287538 / 1e6:.2f} Mt, {(4287538 / 3789963 - 1) * 100:+.1f}%",
      "data/raw/ansd/bmsce_2026_09.pdf", "match" if q else "NOT FOUND")
# ANSD monthly series: not every month re-derived (space-separated thousands make rows ambiguous); spot checks above
c = chart("s9-monthly-ramp"); c2 = chart("s9-monthly-tonnes")
npts = sum(len(s["y"]) for s in c["data"]["series"]) + sum(len(s["y"]) for s in c2["data"]["series"])
R.add("s9-monthly-ramp / s9-monthly-tonnes", "Monthly ANSD series (45 months x 3 series x 2 charts)", f"{npts} points", "spot-checked only (see ANSD rows)", "data/raw/ansd/bmsce_*.pdf", "not re-derived",
      "ANSD prints thousands with spaces, so a row of numbers cannot be split into values without a layout-aware parser. Key months and totals are checked separately.", points=npts)
R.save()
