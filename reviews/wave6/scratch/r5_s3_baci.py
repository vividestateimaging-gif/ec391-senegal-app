"""r5 s3 BACI + Comtrade: product mix, partners, blocs, HHI, fuels.
BACI: data/clean/trade_sen_hs6.parquet, trade_world_hs2.parquet, trade_bilateral_totals.parquet (raw zip BACI_HS02_V202601.zip is
git-ignored and not on disk; manifest row with URL and SHA-256 exists). Comtrade: data/raw/comtrade/*.json."""
import json
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403

L = Log("s3_baci")
ECON, SSA = economies() - {"TWN"}, ssa()
BACI = "BACI clean (trade_sen_hs6.parquet)"
hs6 = pd.read_parquet(os.path.join(CLEAN, "trade_sen_hs6.parquet"))
hs6["hs2"] = hs6.hs6.str[:2]
hs6["hs4"] = hs6.hs6.str[:4]


def grp(h2):
    h = int(h2)
    if h == 3:
        return "Fish"
    if 1 <= h <= 24:
        return "Agriculture and food"
    if h in (25, 26, 27, 71):
        return "Fuels and mining"
    if 28 <= h <= 38:
        return "Chemicals"
    if 39 <= h <= 96:
        return "Manufacturing"
    return "Other"


def manuf(h2):
    h = int(h2)
    return (28 <= h <= 46) or (48 <= h <= 70) or (72 <= h <= 73) or (82 <= h <= 97)


hs6["grp"] = hs6.hs2.map(grp)


def shares(flow, by, year):
    d = hs6[(hs6.flow == flow) & (hs6.year == year)]
    t = d.value_kusd.sum()
    return (d.groupby(by).value_kusd.sum() / t * 100).to_dict(), t


# ---------------- structure charts
for cid, flow in (("s3-export-structure", "export"), ("s3-import-structure", "import")):
    c = chart(cid)
    for s in c["data"]["series"]:
        ref = {y: shares(flow, "grp", y)[0].get(s["name"], 0.0) for y in range(2003, 2025)}
        compare_series(L, cid, s, ref, 3, raw=BACI)
ex = {y: shares("export", "grp", y)[0] for y in (2003, 2013, 2024)}
im = {y: shares("import", "grp", y)[0] for y in (2003, 2013, 2024)}
f27 = lambda flow, y: shares(flow, "hs2", y)[0].get("27", 0.0)
L.add("s3-export-structure takeaway / F&M 13.0 to 53.6; fuels 8.2 to 31.0; chemicals 21.4 to 9.4; fish 25.8 to 6.2; total 2024 6.8 bn",
      "13.0, 53.6, 8.2, 31.0, 21.4, 9.4, 25.8, 6.2, 6.8",
      f"{ex[2003]['Fuels and mining']:.2f}, {ex[2024]['Fuels and mining']:.2f}, {f27('export',2003):.2f}, {f27('export',2024):.2f}, {ex[2003]['Chemicals']:.2f}, {ex[2024]['Chemicals']:.2f}, {ex[2003]['Fish']:.2f}, {ex[2024]['Fish']:.2f}, {shares('export','grp',2024)[1]/1e6:.3f}",
      BACI, all(close(a, b, dec=1) for a, b in [(13.0, ex[2003]["Fuels and mining"]), (53.6, ex[2024]["Fuels and mining"]), (8.2, f27("export", 2003)), (31.0, f27("export", 2024)),
                                                (21.4, ex[2003]["Chemicals"]), (9.4, ex[2024]["Chemicals"]), (25.8, ex[2003]["Fish"]), (6.2, ex[2024]["Fish"]), (6.8, shares("export", "grp", 2024)[1] / 1e6)]))
L.add("s3-import-structure takeaway / M+C 52.4 (2024), 53.1 (2003); agri 19.1; F&M 27.7; total 14.2 bn", "52.4, 53.1, 19.1, 27.7, 14.2",
      f"{im[2024]['Manufacturing']+im[2024]['Chemicals']:.2f}, {im[2003]['Manufacturing']+im[2003]['Chemicals']:.2f}, {im[2024]['Agriculture and food']:.2f}, {im[2024]['Fuels and mining']:.2f}, {shares('import','grp',2024)[1]/1e6:.3f}",
      BACI, close(52.4, im[2024]["Manufacturing"] + im[2024]["Chemicals"], dec=1) and close(53.1, im[2003]["Manufacturing"] + im[2003]["Chemicals"], dec=1)
      and close(19.1, im[2024]["Agriculture and food"], dec=1) and close(27.7, im[2024]["Fuels and mining"], dec=1) and close(14.2, shares("import", "grp", 2024)[1] / 1e6, dec=1))
# composition shift table
c = chart("s3-composition-shift-table")
bad = []
for row in c["data"]["rows"]:
    flow = "export" if row[0] == "Exports" else "import"
    vals = []
    for y in (2003, 2013, 2024):
        sh, _ = shares(flow, "grp", y)
        h2s = shares(flow, "hs2", y)[0]
        if row[1] == "Fuels (HS 27)":
            v = h2s.get("27", 0.0)
        elif row[1].startswith("Mining excluding fuels"):
            v = sh.get("Fuels and mining", 0.0) - h2s.get("27", 0.0)
        else:
            v = sh.get(row[1], 0.0)
        vals.append(v)
    der = [round(vals[0], 1), round(vals[1], 1), round(vals[2], 1), round(vals[2] - vals[0], 1)]
    if not all(close(a, b, dec=1) for a, b in zip(row[2:6], [vals[0], vals[1], vals[2], vals[2] - vals[0]])):
        bad.append((row[0], row[1], row[2:6], der))
L.add("s3-composition-shift-table / 14 rows x 4 values", "56 values", bad or "all equal after rounding", BACI, not bad)
L.add("s3-composition-shift-table takeaway / C+M 41.1 to 22.3", "41.1, 22.3", f"{ex[2003]['Chemicals']+ex[2003]['Manufacturing']:.2f}, {ex[2024]['Chemicals']+ex[2024]['Manufacturing']:.2f}", BACI,
      close(41.1, ex[2003]["Chemicals"] + ex[2003]["Manufacturing"], dec=1) and close(22.3, ex[2024]["Chemicals"] + ex[2024]["Manufacturing"], dec=1))

# ---------------- manufactures share, peers (world hs2 file)
w2 = pd.read_parquet(os.path.join(CLEAN, "trade_world_hs2.parquet"))
w2 = w2[~w2.is_world_total]
c = chart("s3-commodity-shift")
ms = {}
for s in c["data"]["series"]:
    d = w2[w2.exporter_iso3 == s["iso3"]]
    ref = {}
    for y, g in d.groupby("year"):
        ref[int(y)] = 100 * g[g.hs2.map(manuf)].export_value_kusd.sum() / g.export_value_kusd.sum()
    ms[s["iso3"]] = ref
    compare_series(L, "s3-commodity-shift", s, ref, 3, raw="BACI clean trade_world_hs2.parquet")
mli = w2[(w2.exporter_iso3 == "MLI")]
m03 = mli[mli.year == 2003]; m24 = mli[mli.year == 2024]
L.add("s3-commodity-shift takeaway+note / SEN 40.6-20.4, CIV 26.1-18.7, GHA 14.9-6.1, MLI 95.3-19.3; MLI 2003 HS52 84.1% of 0.20 bn, HS71 0.7% (2003) vs 55.8% (2024)",
      "40.6, 20.4, 26.1, 18.7, 14.9, 6.1, 95.3, 19.3, 84.1, 0.20, 0.7, 55.8",
      f"{ms['SEN'][2003]:.2f}, {ms['SEN'][2024]:.2f}, {ms['CIV'][2003]:.2f}, {ms['CIV'][2024]:.2f}, {ms['GHA'][2003]:.2f}, {ms['GHA'][2024]:.2f}, {ms['MLI'][2003]:.2f}, {ms['MLI'][2024]:.2f}, "
      f"{100*m03[m03.hs2=='52'].export_value_kusd.sum()/m03.export_value_kusd.sum():.2f}, {m03.export_value_kusd.sum()/1e6:.3f}, {100*m03[m03.hs2=='71'].export_value_kusd.sum()/m03.export_value_kusd.sum():.2f}, {100*m24[m24.hs2=='71'].export_value_kusd.sum()/m24.export_value_kusd.sum():.2f}",
      "BACI clean trade_world_hs2.parquet",
      all(close(a, b, dec=1) for a, b in [(40.6, ms["SEN"][2003]), (20.4, ms["SEN"][2024]), (26.1, ms["CIV"][2003]), (18.7, ms["CIV"][2024]), (14.9, ms["GHA"][2003]), (6.1, ms["GHA"][2024]),
                                          (95.3, ms["MLI"][2003]), (19.3, ms["MLI"][2024]), (84.1, 100 * m03[m03.hs2 == "52"].export_value_kusd.sum() / m03.export_value_kusd.sum()),
                                          (0.7, 100 * m03[m03.hs2 == "71"].export_value_kusd.sum() / m03.export_value_kusd.sum()), (55.8, 100 * m24[m24.hs2 == "71"].export_value_kusd.sum() / m24.export_value_kusd.sum())])
      and close(0.20, m03.export_value_kusd.sum() / 1e6, dec=2))

# ---------------- top products
for cid, flow in (("s3-top-exports", "export"), ("s3-top-imports", "import")):
    c = chart(cid)
    s24, t24 = shares(flow, "hs4", 2024)
    s03, _ = shares(flow, "hs4", 2003)
    s13, _ = shares(flow, "hs4", 2013)
    top = sorted(s24, key=s24.get, reverse=True)[:10]
    codes = [r[0] for r in c["data"]["rows"]]
    bad = []
    for r in c["data"]["rows"]:
        h = r[0]
        v = s24.get(h, 0) * t24 / 100 / 1e3
        if not (close(r[3], v, dec=1) and close(r[4], s03.get(h, 0), dec=2) and close(r[5], s13.get(h, 0), dec=2) and close(r[6], s24.get(h, 0), dec=2) and r[2] == grp(h[:2])):
            bad.append((h, r[3:7], round(v, 1), round(s03.get(h, 0), 2), round(s13.get(h, 0), 2), round(s24.get(h, 0), 2)))
    L.add(f"{cid} / top 10 HS4 2024 (codes, order, values, shares 2003/2013/2024, groups)", f"{codes}", bad or ("same top 10 in same order" if codes == top else f"order differs: {top}"), BACI, not bad and codes == top)
    t10 = sum(s24[h] for h in top)
    b03 = max(s03, key=s03.get); b13 = max(s13, key=s13.get)
    L.add(f"{cid} takeaway+note / top-10 sum 2024; largest heading in 2003 and 2013", "exports 67.0; 2809 11.0 (2003), 7108 15.2 (2013)" if flow == "export" else "imports 40.3; 2709 10.3 (2003)",
          f"{t10:.2f}; {b03} {s03[b03]:.2f} (2003); {b13} {s13[b13]:.2f} (2013)", BACI,
          (close(67.0, t10, dec=1) and b03 == "2809" and close(11.0, s03[b03], dec=1) and b13 == "7108" and close(15.2, s13[b13], dec=1)) if flow == "export"
          else (close(40.3, t10, dec=1) and b03 == "2709" and close(10.3, s03[b03], dec=1)))

# ---------------- partners
def comtrade_partner_shares(flow):
    j = json.load(open(os.path.join(RAW, "comtrade", f"T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_{flow}.json")))
    d = j["data"]
    world = [r["primaryValue"] for r in d if r["partnerCode"] == 0][0]
    return {r["partnerISO"].strip(): 100 * r["primaryValue"] / world for r in d if r["partnerCode"] != 0}, world, {r["partnerISO"].strip(): r["primaryValue"] for r in d}


name_iso = hs6.drop_duplicates("partner_iso3").set_index("partner_name").partner_iso3.to_dict()
for cid, flow, cf in (("s3-export-partners", "export", "X"), ("s3-import-partners", "import", "M")):
    c = chart(cid)
    p24, t24 = shares(flow, "partner_iso3", 2024)
    p13, _ = shares(flow, "partner_iso3", 2013)
    cs, cworld, cval = comtrade_partner_shares(cf)
    top = sorted(p24, key=p24.get, reverse=True)[:10]
    bad = []
    s24, s13, sc = c["data"]["series"]
    for i, nm in enumerate(s24["x"]):
        iso = top[i]
        if not (close(s24["y"][i], p24[iso], dec=3) and close(s13["y"][i], p13.get(iso, 0), dec=3) and close(sc["y"][i], cs.get(iso, 0), dec=3)):
            bad.append((nm, iso, s24["y"][i], round(p24[iso], 4), s13["y"][i], round(p13.get(iso, 0), 4), sc["y"][i], round(cs.get(iso, 0), 4)))
    L.add(f"{cid} / top 10 partners 2024 (BACI 2024, BACI 2013, Comtrade 2024 shares)", s24["x"], bad or f"same order {top}, all equal after rounding", BACI + " + comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_" + cf + ".json", not bad)
    L.add(f"{cid} takeaway / top-10 sum", "73.3" if flow == "export" else "59.9", f"{sum(p24[i] for i in top):.2f}", BACI, close(73.3 if flow == "export" else 59.9, sum(p24[i] for i in top), dec=1))
    if flow == "export":
        bunk = 100 * cval["X1"] / cworld
        L.add("s3-export-partners note / bunkers 5.7% of Senegal's own 2024 exports", "5.7", f"{bunk:.3f}", "comtrade/T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_X.json", close(5.7, bunk, dec=1))
        d = hs6[(hs6.flow == "export") & (hs6.year == 2024)]
        def psh(iso, chs):
            g = d[d.partner_iso3 == iso]
            return 100 * g[g.hs2.isin(chs)].value_kusd.sum() / g.value_kusd.sum()
        got = {"MLI 27": psh("MLI", ["27"]), "CHN 27": psh("CHN", ["27"]), "IND 28+29": psh("IND", ["28", "29"]), "CHE 71": psh("CHE", ["71"]), "AUS 71": psh("AUS", ["71"]), "CIV 03": psh("CIV", ["03"])}
        exp_ = {"MLI 27": 61, "CHN 27": 57, "IND 28+29": 67, "CHE 71": 93, "AUS 71": 98, "CIV 03": 64}
        L.add("s3-export-partners + s3-partner-shares notes / one-group partners (2024)", exp_, {k: round(v, 2) for k, v in got.items()}, BACI, all(close(exp_[k], got[k], dec=0) for k in exp_))
    else:
        d = hs6[(hs6.flow == "import") & (hs6.year == 2024)]
        def psh(iso, chs):
            g = d[d.partner_iso3 == iso]
            return 100 * g[g.hs2.isin(chs)].value_kusd.sum() / g.value_kusd.sum()
        got = {"RUS 27": psh("RUS", ["27"]), "BEL 27": psh("BEL", ["27"]), "ARE 27": psh("ARE", ["27"]), "NGA 27": psh("NGA", ["27"]), "NIC 27": psh("NIC", ["27"]),
               "CHN 84+85": psh("CHN", ["84", "85"]), "CHN 50-63": psh("CHN", [f"{i}" for i in range(50, 64)])}
        exp_ = {"RUS 27": 86, "BEL 27": 69, "ARE 27": 65, "NGA 27": 94, "NIC 27": 98, "CHN 84+85": 23, "CHN 50-63": 14}
        L.add("s3-import-partners note / one-group sources and China's mix (2024)", exp_, {k: round(v, 2) for k, v in got.items()}, BACI, all(close(exp_[k], got[k], dec=0) for k in exp_))
        chn_b = p24["CHN"] * t24 / 100 / 1e6
        chn_c = cval["CHN"] / 1e9
        gap = t24 / 1e6 - cworld / 1e9
        L.add("s3-import-partners takeaway / China 17.7 vs 11.8 (2.51 vs 1.35 bn), 1.16 of 2.78 bn gap = 42%", "2.51, 1.35, 1.16, 2.78, 42",
              f"{chn_b:.3f}, {chn_c:.3f}, {chn_b-chn_c:.3f}, {gap:.3f}, {100*(chn_b-chn_c)/gap:.2f}", BACI + " + comtrade 2024 M",
              close(2.51, chn_b, dec=2) and close(1.35, chn_c, dec=2) and close(1.16, chn_b - chn_c, dec=2) and close(2.78, gap, dec=2) and close(42, 100 * (chn_b - chn_c) / gap, dec=0))
# partner shares over time (top 6 of 2024)
c = chart("s3-partner-shares")
ps = {y: shares("export", "partner_iso3", y)[0] for y in range(2003, 2025)}
for s in c["data"]["series"]:
    compare_series(L, "s3-partner-shares", s, {y: ps[y].get(s["iso3"], 0.0) for y in ps}, 3, raw=BACI)
topyrs = sum(1 for y in ps if max(ps[y], key=ps[y].get) == "MLI")
L.add("s3-partner-shares takeaway / Mali top in 20 of 22 years; CHN 1.5->15.0; MLI 10.3->19.2; IND 12.9->9.9", "20, 1.5, 15.0, 10.3, 19.2, 12.9, 9.9",
      f"{topyrs}, {ps[2003]['CHN']:.2f}, {ps[2024]['CHN']:.2f}, {ps[2003]['MLI']:.2f}, {ps[2024]['MLI']:.2f}, {ps[2003]['IND']:.2f}, {ps[2024]['IND']:.2f}", BACI,
      topyrs == 20 and all(close(a, b, dec=1) for a, b in [(1.5, ps[2003]["CHN"]), (15.0, ps[2024]["CHN"]), (10.3, ps[2003]["MLI"]), (19.2, ps[2024]["MLI"]), (12.9, ps[2003]["IND"]), (9.9, ps[2024]["IND"])]))
six = [s["iso3"] for s in c["data"]["series"]]
ch = {k: ps[2024].get(k, 0) - ps[2003].get(k, 0) for k in six}
L.add("s3-partner-shares takeaway / biggest rises CHN and MLI, biggest fall IND (among the six)", "CHN, MLI up most; IND falls most", {k: round(v, 2) for k, v in ch.items()}, BACI,
      sorted(ch, key=ch.get, reverse=True)[:2] == ["CHN", "MLI"] and min(ch, key=ch.get) == "IND")

# ---------------- blocs
WAEMU = {"BEN", "BFA", "CIV", "GNB", "MLI", "NER", "TGO"}
ECO_OTHER = {"CPV", "GMB", "GHA", "GIN", "LBR", "NGA", "SLE"}
c = chart("s3-export-destinations-blocs")
bl = {}
for y in range(2003, 2025):
    p, _ = shares("export", "partner_iso3", y)
    w = sum(v for k, v in p.items() if k in WAEMU); e = sum(v for k, v in p.items() if k in ECO_OTHER)
    o = sum(v for k, v in p.items() if k in SSA and k not in WAEMU | ECO_OTHER | {"SEN"})
    bl[y] = {"WAEMU (customs and monetary union)": w, "Other ECOWAS members (membership as of the data years)": e, "Other Sub-Saharan Africa": o, "Rest of the world": 100 - w - e - o}
for s in c["data"]["series"]:
    compare_series(L, "s3-export-destinations-blocs", s, {y: bl[y][s["name"]] for y in bl}, 3, raw=BACI + " + regions.csv")
pm, _ = shares("import", "partner_iso3", 2024)
eco_m = sum(v for k, v in pm.items() if k in WAEMU | ECO_OTHER)
L.add("s3-export-destinations-blocs takeaway / 2024 WAEMU 25.9, ECOWAS 33.3, 2003 ECOWAS 33.7, imports from ECOWAS 5.5", "25.9, 33.3, 33.7, 5.5",
      f"{bl[2024]['WAEMU (customs and monetary union)']:.2f}, {bl[2024]['WAEMU (customs and monetary union)']+bl[2024]['Other ECOWAS members (membership as of the data years)']:.2f}, {bl[2003]['WAEMU (customs and monetary union)']+bl[2003]['Other ECOWAS members (membership as of the data years)']:.2f}, {eco_m:.2f}",
      BACI, close(25.9, bl[2024]["WAEMU (customs and monetary union)"], dec=1) and close(33.3, bl[2024]["WAEMU (customs and monetary union)"] + bl[2024]["Other ECOWAS members (membership as of the data years)"], dec=1)
      and close(33.7, bl[2003]["WAEMU (customs and monetary union)"] + bl[2003]["Other ECOWAS members (membership as of the data years)"], dec=1) and close(5.5, eco_m, dec=1))

# ---------------- HHI and concentration
bt = pd.read_parquet(os.path.join(CLEAN, "trade_bilateral_totals.parquet"))


def hhi_table(year, side):
    """side='exporter' -> export HHI over importers; 'importer' -> import HHI over exporters. Universe: World Bank economies."""
    other = "importer_iso3" if side == "exporter" else "exporter_iso3"
    d = bt[bt.year == year]
    out = {}
    for k, g in d.groupby(f"{side}_iso3"):
        if k not in ECON:
            continue
        t = g.value_kusd.sum()
        if t <= 0:
            continue
        sh = g.groupby(other).value_kusd.sum() / t
        out[k] = ((sh ** 2).sum(), sh.max(), sh.sort_values(ascending=False).head(2).sum(), (g.value_kusd > 0).sum(), sh.idxmax(), t)
    return out


H = {y: {"exporter": hhi_table(y, "exporter"), "importer": hhi_table(y, "importer")} for y in (2023, 2024)}
for cid, side in (("s3-partner-hhi-exports", "exporter"), ("s3-partner-hhi-imports", "importer")):
    c = chart(cid)
    for s in c["data"]["series"]:
        ref = {}
        for y in range(2003, 2025):
            d = bt[(bt.year == y) & (bt[f"{side}_iso3"] == s["iso3"])]
            other = "importer_iso3" if side == "exporter" else "exporter_iso3"
            sh = d.groupby(other).value_kusd.sum() / d.value_kusd.sum()
            if len(sh):
                ref[y] = (sh ** 2).sum()
        compare_series(L, cid, s, ref, 3, raw="BACI clean trade_bilateral_totals.parquet")
    for y in (2023, 2024):
        v = {k: x[0] for k, x in H[y][side].items()}
        rk = ranks(v, higher_better=False)
        L.add(f"{cid} / {y} rank and N (1 = lowest HHI)", "2024: " + ("62/208, 8/48" if side == "exporter" else "19/208, 1/48") + "; 2023: " + ("78/208, 13/48" if side == "exporter" else "18/208, 2/48"),
              rk, "BACI clean trade_bilateral_totals.parquet", (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]) == ({("exporter", 2024): (62, 208, 8, 48), ("exporter", 2023): (78, 208, 13, 48), ("importer", 2024): (19, 208, 1, 48), ("importer", 2023): (18, 208, 2, 48)}[(side, y)]))
    v = [x[0] for x in H[2024][side].values()]
    L.add(f"{cid} / median HHI 2024 and effective partners", "0.126 / 11.5" if side == "exporter" else "0.125 / 16.7", f"{statistics.median(v):.4f} / {1/H[2024][side]['SEN'][0]:.2f}", "BACI clean",
          close(0.126 if side == "exporter" else 0.125, statistics.median(v), dec=3) and close(11.5 if side == "exporter" else 16.7, 1 / H[2024][side]["SEN"][0], dec=1))
sx = {y: None for y in range(2003, 2025)}
for y in sx:
    d = bt[(bt.year == y) & (bt.exporter_iso3 == "SEN")]
    sh = d.groupby("importer_iso3").value_kusd.sum() / d.value_kusd.sum()
    sx[y] = (sh ** 2).sum()
L.add("s3-concentration-table note / SEN export HHI peak 0.105 (2022), low 0.055 (2015), 2023 0.093", "0.105 2022, 0.055 2015, 0.093",
      f"{max(sx.values()):.4f} {max(sx, key=sx.get)}, {min(sx.values()):.4f} {min(sx, key=sx.get)}, {sx[2023]:.4f}", "BACI clean",
      close(0.105, max(sx.values()), dec=3) and max(sx, key=sx.get) == 2022 and close(0.055, min(sx.values()), dec=3) and min(sx, key=sx.get) == 2015 and close(0.093, sx[2023], dec=3))
c = chart("s3-concentration-table")
bad = []
for row in c["data"]["rows"]:
    iso = row[1]
    if iso not in ("SEN", "CIV", "GHA", "MLI"):
        v1 = statistics.median([x[0] for x in H[2024]["exporter"].values()]); v2 = statistics.median([x[0] for x in H[2024]["importer"].values()])
        if not (close(row[3], v1, dec=3) and close(row[10], v2, dec=3)):
            bad.append(("median", row[3], row[10], round(v1, 4), round(v2, 4)))
        continue
    e, m = H[2024]["exporter"][iso], H[2024]["importer"][iso]
    re_ = ranks({k: x[0] for k, x in H[2024]["exporter"].items()}, iso, higher_better=False)
    ri = ranks({k: x[0] for k, x in H[2024]["importer"].items()}, iso, higher_better=False)
    nm = {r.iso3: r.country for r in regions().itertuples()}
    der = [round(e[0], 3), nm.get(e[4], e[4]), round(100 * e[1], 1), round(100 * e[2], 1), int(e[3]), f"{re_['global']} of {re_['global_n']}", f"{re_['regional']} of {re_['regional_n']}",
           round(m[0], 3), nm.get(m[4], m[4]), round(100 * m[1], 1), int(m[3]), f"{ri['global']} of {ri['global_n']}", f"{ri['regional']} of {ri['regional_n']}"]
    shown = row[3:16]
    ok = (close(shown[0], e[0], dec=3) and close(shown[2], 100 * e[1], dec=1) and close(shown[3], 100 * e[2], dec=1) and shown[4] == der[4] and shown[5] == der[5] and shown[6] == der[6]
          and close(shown[7], m[0], dec=3) and close(shown[9], 100 * m[1], dec=1) and shown[10] == der[10] and shown[11] == der[11] and shown[12] == der[12])
    if not ok:
        bad.append((iso, shown, der))
L.add("s3-concentration-table / 4 economies x 13 columns + medians (2024)", "as shown", bad or "all equal (partner names checked by eye: Mali, Switzerland, Uganda, China, Cote d'Ivoire)", "BACI clean trade_bilateral_totals.parquet", not bad)
# 2024 incompleteness flags
fl = {}
for side, val in (("exporter", "exports"), ("importer", "imports")):
    a, b = H[2023][side], H[2024][side]
    both = [k for k in b if k in a]
    fl[side] = sum(1 for k in both if b[k][5] < 2 / 3 * a[k][5] or b[k][3] < 2 / 3 * a[k][3])
g_x = H[2024]["exporter"]["GHA"][5] / H[2023]["exporter"]["GHA"][5]
m_x = H[2024]["exporter"]["MLI"][5] / H[2023]["exporter"]["MLI"][5]
L.add("s3-concentration-table note / GHA exports 58% of 2023, import partners 206->113; MLI 14%, 154->88; flagged 24 exporters, 30 importers",
      "58, 206, 113, 14, 154, 88, 24, 30",
      f"{100*g_x:.1f}, {H[2023]['importer']['GHA'][3]}, {H[2024]['importer']['GHA'][3]}, {100*m_x:.1f}, {H[2023]['importer']['MLI'][3]}, {H[2024]['importer']['MLI'][3]}, {fl['exporter']}, {fl['importer']}",
      "BACI clean trade_bilateral_totals.parquet",
      close(58, 100 * g_x, dec=0) and H[2023]["importer"]["GHA"][3] == 206 and H[2024]["importer"]["GHA"][3] == 113 and close(14, 100 * m_x, dec=0)
      and H[2023]["importer"]["MLI"][3] == 154 and H[2024]["importer"]["MLI"][3] == 88 and fl["exporter"] == 24 and fl["importer"] == 30)
nb = len(set(bt[(bt.year == 2024)].exporter_iso3) - ECON)
L.add("s3-partner-hhi-exports note / 18 BACI exporter codes dropped as not World Bank economies (2024)", "18", nb, "BACI clean", nb == 18)

# ---------------- fuels
c = chart("s3-fuel-export-share")
h2y = {y: shares("export", "hs2", y)[0] for y in range(2003, 2025)}
h4y = {y: shares("export", "hs4", y)[0] for y in range(2003, 2025)}
ct = {}
for y in (2023, 2024, 2025):
    j = json.load(open(os.path.join(RAW, "comtrade", f"T1.2_comtrade_preview_SEN_{y}_TOTAL.json")))
    ct[y] = [r["primaryValue"] for r in j["data"] if r["flowCode"] == "X"][0]
cf = {}
for y in (2023, 2024, 2025):
    j = json.load(open(os.path.join(RAW, "comtrade", f"T1.2_comtrade_preview_SEN_{y}_HS2709-2711_X.json")))
    cf[y] = {r["cmdCode"]: (r["primaryValue"], r["netWgt"]) for r in j["data"]}
ag2 = {}
for y in (2024, 2025):
    j = json.load(open(os.path.join(RAW, "comtrade", f"T1.2_comtrade_preview_SEN_{y}_AG2.json")))
    ag2[y] = {r["cmdCode"]: r["primaryValue"] for r in j["data"] if r["flowCode"] == "X"}
refs = {"All fuels (HS 27), BACI": {y: h2y[y].get("27", 0) for y in h2y}, "Crude oil (HS 2709), BACI": {y: h4y[y].get("2709", 0) for y in h4y},
        "All fuels (HS 27), Comtrade, Senegal's own report": {y: 100 * ag2[y]["27"] / ct[y] for y in ag2},
        "Crude oil (HS 2709), Comtrade, Senegal's own report": {y: 100 * cf[y]["2709"][0] / ct[y] for y in cf}}
for s in c["data"]["series"]:
    compare_series(L, "s3-fuel-export-share", s, refs[s["name"]], 2, raw="BACI clean / comtrade TOTAL, AG2, HS2709-2711 json")
d23 = hs6[(hs6.flow == "export") & (hs6.year == 2023) & (hs6.hs2 == "27")]
r23 = 100 * d23[d23.hs4 == "2710"].value_kusd.sum() / d23.value_kusd.sum()
cr24 = hs6[(hs6.flow == "export") & (hs6.year == 2024) & (hs6.hs4 == "2709")].value_kusd.sum() / 1e6
L.add("s3-fuel-export-share takeaway+note / 8.2 (2003), 18.7 (2023), 31.0 (2024), crude 0.92 bn 13.5% (2024); 2025 Comtrade 43.2, crude 26.4; 2023 refined 96.9% of fuels",
      "8.2, 18.7, 31.0, 0.92, 13.5, 43.2, 26.4, 96.9",
      f"{h2y[2003]['27']:.2f}, {h2y[2023]['27']:.2f}, {h2y[2024]['27']:.2f}, {cr24:.3f}, {h4y[2024]['2709']:.2f}, {refs['All fuels (HS 27), Comtrade, Senegal' + chr(39) + 's own report'][2025]:.2f}, {refs['Crude oil (HS 2709), Comtrade, Senegal' + chr(39) + 's own report'][2025]:.2f}, {r23:.2f}",
      "BACI clean + comtrade", all(close(a, b, dec=1) for a, b in [(8.2, h2y[2003]["27"]), (18.7, h2y[2023]["27"]), (31.0, h2y[2024]["27"]), (13.5, h4y[2024]["2709"]),
                                                                     (43.2, 100 * ag2[2025]["27"] / ct[2025]), (26.4, 100 * cf[2025]["2709"][0] / ct[2025]), (96.9, r23)]) and close(0.92, cr24, dec=2))
c = chart("s3-fuel-exports-comtrade")
mp = {"Crude oil (HS 2709)": "2709", "Refined petroleum products (HS 2710)": "2710", "Petroleum gas (HS 2711)": "2711"}
for s in c["data"]["series"]:
    compare_series(L, "s3-fuel-exports-comtrade", s, {y: cf[y][mp[s["name"]]][0] / 1e9 for y in cf}, 4, raw="comtrade/T1.2_comtrade_preview_SEN_<year>_HS2709-2711_X.json")
g24 = hs6[(hs6.flow == "export") & (hs6.year == 2024) & (hs6.hs4 == "2711")]
L.add("s3-fuel-exports-comtrade note / crude 5.12 million t (2025); HS2711 6.9 m (2023), 11.0 m (2024) USD; BACI 2024 HS271113 = 99.98% of 2711",
      "5.12, 6.9, 11.0, 99.98", f"{cf[2025]['2709'][1]/1e9:.3f}, {cf[2023]['2711'][0]/1e6:.2f}, {cf[2024]['2711'][0]/1e6:.2f}, {100*g24[g24.hs6=='271113'].value_kusd.sum()/g24.value_kusd.sum():.3f}",
      "comtrade HS2709-2711 json (netWgt kg) + BACI clean", close(5.12, cf[2025]["2709"][1] / 1e9, dec=2) and close(6.9, cf[2023]["2711"][0] / 1e6, dec=1) and close(11.0, cf[2024]["2711"][0] / 1e6, dec=1)
      and close(99.98, 100 * g24[g24.hs6 == "271113"].value_kusd.sum() / g24.value_kusd.sum(), dec=2))
L.add("s3-fuel-exports-comtrade takeaway / crude 0.76 (2024) to 2.63 (2025) bn; gas 0.01 to 0.21; refined near 1.46", "0.76, 2.63, 0.01, 0.21, 1.46",
      f"{cf[2024]['2709'][0]/1e9:.3f}, {cf[2025]['2709'][0]/1e9:.3f}, {cf[2024]['2711'][0]/1e9:.3f}, {cf[2025]['2711'][0]/1e9:.3f}, {cf[2025]['2710'][0]/1e9:.3f}", "comtrade",
      close(0.76, cf[2024]["2709"][0] / 1e9, dec=2) and close(2.63, cf[2025]["2709"][0] / 1e9, dec=2) and close(0.01, cf[2024]["2711"][0] / 1e9, dec=2) and close(0.21, cf[2025]["2711"][0] / 1e9, dec=2) and close(1.46, cf[2025]["2710"][0] / 1e9, dec=2))
# structure 2025 Comtrade
c = chart("s3-structure-2025-comtrade")
cg = {}
for y in (2024, 2025):
    g = {}
    for ch_, v in ag2[y].items():
        if ch_ == "TOTAL" or not str(ch_).isdigit():
            continue
        g[grp(ch_)] = g.get(grp(ch_), 0) + v
    cg[y] = {k: 100 * v / ct[y] for k, v in g.items()}
refs = {"BACI 2024 (partner-reconciled)": shares("export", "grp", 2024)[0], "Comtrade 2024 (Senegal's own report)": cg[2024], "Comtrade 2025 (Senegal's own report)": cg[2025]}
bad = []
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        r = refs[s["name"]].get(x, 0)
        if not close(y, r, dec=3):
            bad.append((s["name"], x, y, round(r, 4)))
L.add("s3-structure-2025-comtrade / 18 bars", "18 bars", bad or "all equal after rounding", "BACI clean + comtrade AG2 2024, 2025 / TOTAL", not bad)
gaps = {k: cg[2024].get(k, 0) - shares("export", "grp", 2024)[0].get(k, 0) for k in cg[2024]}
big = max(gaps, key=lambda k: abs(gaps[k]))
L.add("s3-structure-2025-comtrade takeaway / F&M 66.1 (2025) from 57.4 (2024); chem 7.3, fish 5.4; largest 2024 gap 3.8 in F&M; total 2025 10.0 bn",
      "66.1, 57.4, 7.3, 5.4, 3.8 F&M, 10.0", f"{cg[2025]['Fuels and mining']:.2f}, {cg[2024]['Fuels and mining']:.2f}, {cg[2025]['Chemicals']:.2f}, {cg[2025]['Fish']:.2f}, {gaps[big]:.2f} {big}, {ct[2025]/1e9:.3f}",
      "comtrade", close(66.1, cg[2025]["Fuels and mining"], dec=1) and close(57.4, cg[2024]["Fuels and mining"], dec=1) and close(7.3, cg[2025]["Chemicals"], dec=1) and close(5.4, cg[2025]["Fish"], dec=1)
      and big == "Fuels and mining" and close(3.8, gaps[big], dec=1) and close(10.0, ct[2025] / 1e9, dec=1))
L.dump()
