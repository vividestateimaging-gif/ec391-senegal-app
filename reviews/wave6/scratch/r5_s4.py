"""r5 s4: endowments (PWT 11.0 raw xlsx, WDI rents raw) and RCA (BACI clean HS2/HS4/HS6 files)."""
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import *  # noqa: E402,F403
from r5_xlsx import read_sheet  # noqa: E402

L = Log("s4")
ECON = economies() - {"TWN"}  # PWT note: Montserrat and Taiwan are not World Bank economies, left out
SSA = ssa()
BACI = "BACI clean (trade_world_hs2.parquet)"

# ---------------- PWT
rows = read_sheet(os.path.join(RAW, "pwt", "pwt110.xlsx"), "Data")
hdr = rows[0]
pw = pd.DataFrame([r + [None] * (len(hdr) - len(r)) for r in rows[1:]], columns=hdr)
for c in ("year", "emp", "hc", "cgdpo", "cn", "rnna"):
    pw[c] = pd.to_numeric(pw[c], errors="coerce")
p23 = pw[pw.year == 2023].set_index("countrycode")
base = p23[p23.index.isin(ECON)].dropna(subset=["emp", "cn", "cgdpo"])
L.add("s4 PWT / 173 World Bank economies with 2023 emp, cn, cgdpo; 45 SSA", "173, 45", f"{len(base)}, {len([k for k in base.index if k in SSA])}", "pwt/pwt110.xlsx", len(base) == 173 and len([k for k in base.index if k in SSA]) == 45)
kpw = base.cn / base.emp
rk = ranks(kpw.to_dict(), universe=ECON)
med_w, med_s = kpw.median(), kpw[[k for k in kpw.index if k in SSA]].median()
c = chart("s4-capital-per-worker")
L.add("s4-capital-per-worker / SEN 39,760; SSA median 35,283; world median 199,425; 0.20x and 1.13x; 145 of 173, 21 of 45", "39760, 35283, 199425, 0.20, 1.13, 145/173, 21/45",
      f"{kpw['SEN']:.0f}, {med_s:.0f}, {med_w:.0f}, {kpw['SEN']/med_w:.3f}, {kpw['SEN']/med_s:.3f}, {rk}", "pwt/pwt110.xlsx (cn/emp)",
      close(39760, kpw["SEN"], dec=0) and close(35283, med_s, dec=0) and close(199425, med_w, dec=0) and close(0.20, kpw["SEN"] / med_w, dec=2) and close(1.13, kpw["SEN"] / med_s, dec=2)
      and (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]) == (145, 173, 21, 45))
bad = []
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        ref = med_s if s["iso3"] == "SSF" else (med_w if s["iso3"] in ("WLD", "WORLD") else kpw.get(s["iso3"]))
        if ref is None or not close(y, ref, dec=0):
            bad.append((s["iso3"], y, ref))
L.add("s4-capital-per-worker / all bars", f"{len(c['data']['series'])} bars", bad or "all equal", "pwt", not bad)
# trend rnna/emp, index 2003 = 100
c = chart("s4-capital-per-worker-trend")
gr = {}
for s in c["data"]["series"]:
    d = pw[pw.countrycode == s["iso3"]].set_index("year")
    k = d.rnna / d.emp
    ref = {int(y): 100 * k[y] / k[2003] for y in k.index if 2003 <= y <= 2023}
    gr[s["iso3"]] = ref[2023] - 100
    compare_series(L, "s4-capital-per-worker-trend", {"name": s["name"], "x": [x for x, y in zip(s["x"], s["y"]) if y is not None], "y": [y for y in s["y"] if y is not None]}, ref, 1, raw="pwt (rnna/emp)")
L.add("s4-capital-per-worker-trend takeaway / SEN +69, CIV +101, GHA +42, MLI +166", "69, 101, 42, 166", {k: round(gr[k], 2) for k in ("SEN", "CIV", "GHA", "MLI")}, "pwt",
      all(close(v, gr[k], dec=0) for k, v in {"SEN": 69, "CIV": 101, "GHA": 42, "MLI": 166}.items()))
# abundance ratios
W = base[["emp", "cn", "cgdpo"]].sum()
lab = (base.emp / W.emp) / (base.cgdpo / W.cgdpo)
cap = (base.cn / W.cn) / (base.cgdpo / W.cgdpo)
hb = base.dropna(subset=["hc"])
Wh = hb[["emp", "cn", "cgdpo"]].sum()
hum = ((hb.hc * hb.emp) / (hb.hc * hb.emp).sum()) / (hb.cgdpo / Wh.cgdpo)
hum_alt = ((hb.hc * hb.emp) / (hb.hc * hb.emp).sum()) / (hb.cgdpo / W.cgdpo)
ss = [k for k in base.index if k in SSA]
sh = [k for k in hb.index if k in SSA]
ssa_lab = (base.loc[ss].emp.sum() / W.emp) / (base.loc[ss].cgdpo.sum() / W.cgdpo)
ssa_cap = (base.loc[ss].cn.sum() / W.cn) / (base.loc[ss].cgdpo.sum() / W.cgdpo)
ssa_hum = ((hb.loc[sh].hc * hb.loc[sh].emp).sum() / (hb.hc * hb.emp).sum()) / (hb.loc[sh].cgdpo.sum() / Wh.cgdpo)
c = chart("s4-abundance-ratios")
bad = []
for s in c["data"]["series"]:
    for x, y in zip(s["x"], s["y"]):
        if s["iso3"] == "SSF":
            ref = {"Labour (persons engaged)": ssa_lab, "Physical capital (capital stock)": ssa_cap, "Human capital (hc x persons engaged)": ssa_hum}[x]
        else:
            ref = {"Labour (persons engaged)": lab, "Physical capital (capital stock)": cap, "Human capital (hc x persons engaged)": hum}[x].get(s["iso3"])
        if (y is None) != (ref is None or (isinstance(ref, float) and np.isnan(ref))) or (y is not None and not close(y, ref, dec=2)):
            bad.append((s["iso3"], x, y, None if ref is None else round(ref, 3)))
L.add("s4-abundance-ratios / all bars (16 series x 3 factors)", "48 bars", bad or "all equal", "pwt (emp, cn, hc, cgdpo; world = 173, 143 for hc)", not bad, f"N for hc = {len(hb)}")
L.add("s4-abundance-ratios takeaway / labour 4.5, capital 0.84, human 2.9", "4.5, 0.84, 2.9", f"{lab['SEN']:.3f}, {cap['SEN']:.3f}, {hum['SEN']:.3f}", "pwt",
      close(4.5, lab["SEN"], dec=1) and close(0.84, cap["SEN"], dec=2) and close(2.9, hum["SEN"], dec=1))
hcv = p23[p23.index.isin(ECON)].hc.dropna()
rkh = ranks(hcv.to_dict(), universe=ECON)
L.add("s4-endowments-table / hc 2023 SEN 1.72, CIV 1.74, GHA 2.66, MLI 1.48; medians SSA 1.91, world 2.86; 134 of 144, 27 of 37", "as shown",
      f"{hcv['SEN']:.2f}, {hcv['CIV']:.2f}, {hcv['GHA']:.2f}, {hcv['MLI']:.2f}, {hcv[[k for k in hcv.index if k in SSA]].median():.2f}, {hcv.median():.2f}, {rkh}", "pwt",
      all(close(a, b, dec=2) for a, b in [(1.72, hcv["SEN"]), (1.74, hcv["CIV"]), (2.66, hcv["GHA"]), (1.48, hcv["MLI"]), (1.91, hcv[[k for k in hcv.index if k in SSA]].median()), (2.86, hcv.median())])
      and (rkh["global"], rkh["global_n"], rkh["regional"], rkh["regional_n"]) == (134, 144, 27, 37))
L.add("s4-labour-rca-lpi note / labour ratios SEN 4.5, CIV 2.8, GHA 2.7, MLI 5.4, BGD 2.5, VNM 1.9", "4.5, 2.8, 2.7, 5.4, 2.5, 1.9", {k: round(lab[k], 2) for k in ("SEN", "CIV", "GHA", "MLI", "BGD", "VNM")}, "pwt",
      all(close(v, lab[k], dec=1) for k, v in {"SEN": 4.5, "CIV": 2.8, "GHA": 2.7, "MLI": 5.4, "BGD": 2.5, "VNM": 1.9}.items()))
c = chart("s4-endowments-table")
rw = {r[0]: r for r in c["data"]["rows"]}
r_ = rw["Capital per worker, 2023 (2021 US$, PPP)"]
L.add("s4-endowments-table / capital per worker row", r_[1:9], [round(kpw[k]) for k in ("SEN", "CIV", "GHA", "MLI")] + [round(med_s), round(med_w), f"{rk['global']} of {rk['global_n']}", f"{rk['regional']} of {rk['regional_n']}"], "pwt",
      all(close(r_[i + 1], kpw[k], dec=0) for i, k in enumerate(("SEN", "CIV", "GHA", "MLI"))) and r_[7] == "145 of 173" and r_[8] == "21 of 45")
ok = all(close(rw["Labour abundance ratio, 2023"][i + 1], lab[k], dec=2) and close(rw["Capital abundance ratio, 2023"][i + 1], cap[k], dec=2) and close(rw["Human capital abundance ratio, 2023"][i + 1], hum[k], dec=2) for i, k in enumerate(("SEN", "CIV", "GHA", "MLI")))
L.add("s4-endowments-table / three abundance rows (4 countries + SSA as one economy)", "12 values + 3 SSA", f"SSA {ssa_lab:.2f}, {ssa_cap:.2f}, {ssa_hum:.2f}", "pwt",
      ok and close(4.01, ssa_lab, dec=2) and close(0.95, ssa_cap, dec=2) and close(2.95, ssa_hum, dec=2))

# ---------------- WDI rents
c = chart("s4-resource-rents")
rt = wdi("NY.GDP.TOTL.RT.ZS")
for s in c["data"]["series"]:
    compare_series(L, "s4-resource-rents", s, {r.year: r.value for r in rt[rt.iso3 == s["iso3"]].itertuples()}, 1, raw="wdi/NY.GDP.TOTL.RT.ZS")
v21 = {k: x for k, x in wdi_year_dict("NY.GDP.TOTL.RT.ZS", 2021).items() if k in ECON}
rk = ranks(v21, universe=ECON)
comp = {c_: wdi_val(c_, "SEN", 2021) for c_ in ("NY.GDP.MINR.RT.ZS", "NY.GDP.FRST.RT.ZS", "NY.GDP.NGAS.RT.ZS", "NY.GDP.PETR.RT.ZS")}
L.add("s4-resource-rents / 2021: SEN 4.4, WLD 3.1, SSF 10.0, GHA 13.3, MLI 18.4, CIV 4.7; 73 of 197, 33 of 46; mineral 2.9, forest 1.5, gas 0.0026, oil 0.0; series stops 2021",
      "4.4, 3.1, 10.0, 13.3, 18.4, 4.7, 73/197, 33/46, 2.9, 1.5, 0.0026, 0.0",
      f"{v21['SEN']:.2f}, {wdi_val('NY.GDP.TOTL.RT.ZS','WLD',2021):.2f}, {wdi_val('NY.GDP.TOTL.RT.ZS','SSF',2021):.2f}, {v21['GHA']:.2f}, {v21['MLI']:.2f}, {v21['CIV']:.2f}, {rk}, {comp}, last year {rt[rt.iso3=='SEN'].year.max()}",
      "wdi/NY.GDP.TOTL.RT.ZS + components", close(4.4, v21["SEN"], dec=1) and close(3.1, wdi_val("NY.GDP.TOTL.RT.ZS", "WLD", 2021), dec=1) and close(10.0, wdi_val("NY.GDP.TOTL.RT.ZS", "SSF", 2021), dec=1)
      and close(13.3, v21["GHA"], dec=1) and close(18.4, v21["MLI"], dec=1) and close(4.7, v21["CIV"], dec=1) and (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]) == (73, 197, 33, 46)
      and close(2.9, comp["NY.GDP.MINR.RT.ZS"], dec=1) and close(1.5, comp["NY.GDP.FRST.RT.ZS"], dec=1) and close(0.0026, comp["NY.GDP.NGAS.RT.ZS"], dec=4) and close(0.0, comp["NY.GDP.PETR.RT.ZS"], dec=1)
      and rt[rt.iso3 == "SEN"].year.max() == 2021)

# ---------------- RCA (BACI)
w2 = pd.read_parquet(os.path.join(CLEAN, "trade_world_hs2.parquet"))
wt = w2[w2.is_world_total].pivot_table(index="year", columns="hs2", values="export_value_kusd", aggfunc="sum").fillna(0)
ex = w2[~w2.is_world_total].pivot_table(index=["exporter_iso3", "year"], columns="hs2", values="export_value_kusd", aggfunc="sum").fillna(0)


def rca_c(iso, year, chapters=None, drop=None):
    x = ex.loc[(iso, year)].copy()
    w = wt.loc[year].copy()
    if drop:
        x = x.drop(drop, errors="ignore"); w = w.drop(drop, errors="ignore")
    sx, sw = x / x.sum(), w / w.sum()
    r = (sx / sw).fillna(0)
    return r if chapters is None else r.reindex(chapters).fillna(0)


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


def rca_g(xvec, year):
    w = wt.loc[year]
    xg = xvec.groupby(lambda h: grp(h)).sum(); wg = w.groupby(lambda h: grp(h)).sum()
    return (xg / xg.sum()) / (wg / wg.sum())


ssa_ex = {y: ex[ex.index.get_level_values(0).isin(SSA)].xs(y, level=1).sum() for y in range(2003, 2025)}
n_ssa = len(set(ex.index.get_level_values(0)) & SSA)
c = chart("s4-rca-broad-groups")
bad = []
for s in c["data"]["series"]:
    ref = rca_g(ssa_ex[2023], 2023) if s["iso3"] == "SSF" else rca_g(ex.loc[(s["iso3"], 2023)], 2023)
    for x, y in zip(s["x"], s["y"]):
        if not close(y, ref.get(x, 0), dec=2):
            bad.append((s["iso3"], x, y, round(ref.get(x, 0), 3)))
L.add("s4-rca-broad-groups / all bars 2023 (SSA = 48 BACI SSA exporters combined)", f"{len(c['data']['series'])} series", bad or f"all equal (SSA exporters in BACI: {n_ssa})", BACI, not bad and n_ssa == 48)
r23 = rca_c("SEN", 2023)
x23 = ex.loc[("SEN", 2023)]
L.add("s4-rca-broad-groups note / apparel and footwear HS 61, 62, 64 RCA 0.06, 0.06, 0.19 (2023), together 0.3% of exports", "0.06, 0.06, 0.19, 0.3%",
      f"{r23['61']:.3f}, {r23['62']:.3f}, {r23['64']:.3f}, {100*x23[['61','62','64']].sum()/x23.sum():.2f}%", BACI,
      close(0.06, r23["61"], dec=2) and close(0.06, r23["62"], dec=2) and close(0.19, r23["64"], dec=2) and close(0.3, 100 * x23[["61", "62", "64"]].sum() / x23.sum(), dec=1))
c = chart("s4-rca-senegal-trend")
for s in c["data"]["series"]:
    compare_series(L, "s4-rca-senegal-trend", s, {y: rca_g(ex.loc[("SEN", y)], y)[s["name"]] for y in range(2003, 2025)}, 2, raw=BACI)
g13, g23 = rca_g(ex.loc[("SEN", 2013)], 2013), rca_g(ex.loc[("SEN", 2023)], 2023)
up = sorted(k for k in g13.index if k != "Other" and g23[k] > g13[k]); dn = sorted(k for k in g13.index if k != "Other" and g23[k] < g13[k])
L.add("s4-rca-senegal-trend takeaway / 2013->2023 rose: F&M, Chemicals; fell: Agri, Fish, Manufacturing", "rose F&M, Chem; fell Agri, Fish, Manuf", f"rose {up}; fell {dn}", BACI,
      up == ["Chemicals", "Fuels and mining"] and dn == ["Agriculture and food", "Fish", "Manufacturing"])
# heatmap 2023 frame and other frames
c = chart("s4-rca-heatmap")
d = c["data"]
frames = d.get("text_frames") or d.get("frames") or {}
isos = ["SEN", "CIV", "GHA", "MLI"]
bad, nchk = [], 0
for fy, fr in ({"2023": d["z"]} | ({k: v for k, v in frames.items()} if isinstance(frames, dict) else {})).items():
    zz = fr if isinstance(fr, list) else fr.get("z", fr.get("text"))
    if zz is None:
        continue
    y = int(fy)
    for lab_, row in zip(d["y"], zz):
        ch_ = lab_.split()[1]
        for iso, val in zip(isos, row):
            if val is None or isinstance(val, str) and not val.replace(".", "").replace("e-", "").replace("-", "").isdigit():
                try:
                    val = float(val)
                except Exception:
                    continue
            nchk += 1
            ref = rca_c(iso, y).get(ch_, 0)
            if not close(float(val), ref, rel=0.006) and not close(float(val), ref, tol_abs=0.006):
                bad.append((fy, ch_, iso, val, round(ref, 4)))
L.add("s4-rca-heatmap / cell values (2023 z and frames)", f"{nchk} cells", bad[:8] or "all equal to 3 significant figures", BACI, not bad)
ge5 = sum(1 for row in d["z"] for v in row if v is not None and float(v) >= 5)
L.add("s4-rca-heatmap note / 16 cells of 5 or more in 2023; CIV cocoa 109.27", "16, 109.27", f"{ge5}, {rca_c('CIV', 2023)['18']:.2f}", BACI, ge5 == 16 and close(109.27, rca_c("CIV", 2023)["18"], dec=2))
sh23 = {iso: 100 * ex.loc[(iso, 2023)] / ex.loc[(iso, 2023)].sum() for iso in isos}
rc23 = {iso: rca_c(iso, 2023) for iso in isos}
need = set()
for iso in isos:
    need |= {h for h in rc23[iso].index if rc23[iso][h] >= 1 and sh23[iso].get(h, 0) >= 1}
for y in (2023, 2024):
    need |= set(ex.loc[("SEN", y)].sort_values(ascending=False).head(10).index)
shown_ch = {lab_.split()[1] for lab_ in d["y"]}
L.add("s4-rca-heatmap note / chapters shown = RCA>=1 and >=1% for any of the four in 2023, plus SEN's top 10 in 2023 and 2024", sorted(shown_ch), sorted(need) if need != shown_ch else "same set", BACI, need == shown_ch)
mach = {iso: [round(rc23[iso].get(h, 0), 3) for h in ("84", "85", "87")] for iso in isos}
tk = {"SEN 27": (rc23["SEN"]["27"], sh23["SEN"]["27"]), "SEN 71": (rc23["SEN"]["71"], sh23["SEN"]["71"]), "SEN 03": (rc23["SEN"]["03"], sh23["SEN"]["03"]), "SEN 28": (rc23["SEN"]["28"], sh23["SEN"]["28"]),
      "CIV 18": (rc23["CIV"]["18"], sh23["CIV"]["18"]), "GHA 18": (rc23["GHA"]["18"], sh23["GHA"]["18"]), "MLI 71": (rc23["MLI"]["71"], sh23["MLI"]["71"])}
exp_ = {"SEN 27": (1.3, 19), "SEN 71": (4.3, 18), "SEN 03": (14.9, 9), "SEN 28": (9.8, 8), "CIV 18": (109, 29), "GHA 18": (28, 8), "MLI 71": (21, 87)}
okk = all(close(exp_[k][0], tk[k][0], dec=1 if exp_[k][0] < 20 else 0) and close(exp_[k][1], tk[k][1], dec=0) for k in exp_) and all(max(v) < 1 for v in mach.values())
L.add("s4-rca-heatmap takeaway / RCA and shares (2023), none with RCA>1 in HS 84, 85, 87", exp_, {k: (round(a, 2), round(b, 2)) for k, (a, b) in tk.items()} | {"84/85/87": mach}, BACI, okk)
# rca shift table (chapters)
r13, r24 = rca_c("SEN", 2013), rca_c("SEN", 2024)
s13 = 100 * ex.loc[("SEN", 2013)] / ex.loc[("SEN", 2013)].sum(); s24 = 100 * ex.loc[("SEN", 2024)] / ex.loc[("SEN", 2024)].sum(); s23 = sh23["SEN"]


def direction(a, b):
    if a < 1 <= b:
        return "New advantage"
    if a >= 1 > b:
        return "Advantage lost"
    if b >= 1.25 * a:
        return "Rising"
    if b <= 0.8 * a:
        return "Falling"
    return "Stable"


c = chart("s4-rca-shift-table")
bad = []
for row in c["data"]["rows"]:
    h = row[0].split()[1]
    der = [round(r13.get(h, 0), 2), round(r23.get(h, 0), 2), round(r24.get(h, 0), 2), round(s23.get(h, 0), 1), direction(r13.get(h, 0), r23.get(h, 0))]
    eq = lambda a, b: close(a, b, rel=0.006) or close(a, b, dec=2)  # 2 decimals, or 3 significant figures below 0.1
    if not (eq(row[1], r13.get(h, 0)) and eq(row[2], r23.get(h, 0)) and eq(row[3], r24.get(h, 0)) and close(row[4], s23.get(h, 0), dec=1) and row[5] == der[4]):
        bad.append((h, row[1:6], der))
L.add("s4-rca-shift-table / 27 rows (RCA 2013, 2023, 2024, share, direction)", "27 rows", bad or "all equal", BACI, not bad)
elig = {h for h in r23.index if (r13.get(h, 0) > 1 or r23.get(h, 0) > 1 or r24.get(h, 0) > 1)}
listed = {h for h in elig if max(s13.get(h, 0), s23.get(h, 0), s24.get(h, 0)) >= 0.5}
shown = {row[0].split()[1] for row in c["data"]["rows"]}
n13, n23 = (r13 > 1).sum(), (r23 > 1).sum()
cov23 = s23[r23 > 1].sum()
L.add("s4-rca-shift-table takeaway+note / 30 chapters >1 (2013), 27 (2023) covering 91%; listing rule leaves 7 niche chapters out", "30, 27, 91%, 7 left out",
      f"{n13}, {n23}, {cov23:.1f}%, {len(elig - listed)} left out; listed set equal: {listed == shown}", BACI, n13 == 30 and n23 == 27 and close(91, cov23, dec=0) and len(elig - listed) == 7 and listed == shown)
# top5 chapters 2024 with ranks among 208 WB exporters
exp24 = ex.xs(2024, level=1)
exp24 = exp24[exp24.index.isin(ECON) & (exp24.sum(axis=1) > 0)]
rall = {iso: rca_c(iso, 2024) for iso in exp24.index}
top5 = r24.sort_values(ascending=False).head(5)
c = chart("s4-top5-rca")
bad = []
for row, (h, v) in zip(c["data"]["rows"], top5.items()):
    vals = {iso: rall[iso].get(h, 0) for iso in rall}
    rk = ranks(vals, universe=set(exp24.index))
    r14 = rca_c("SEN", 2014).get(h, 0)
    der = [h, round(v, 2), round(r23.get(h, 0), 2), round(r14, 2), round(s24.get(h, 0), 1), f"{rk['global']} of {rk['global_n']}", f"{rk['regional']} of {rk['regional_n']}"]
    if not (row[1].split()[1] == h and close(row[2], v, dec=2) and close(row[3], r23.get(h, 0), dec=2) and close(row[4], r14, dec=2) and close(row[5], s24.get(h, 0), dec=1) and row[6] == der[5] and row[7] == der[6]):
        bad.append((row, der))
L.add("s4-top5-rca / 5 rows (chapter, RCA 2024/2023/2014, share, world and SSA ranks among 208 WB exporters)", "5 rows", bad or f"all equal (N exporters {len(exp24)})", BACI, not bad and len(exp24) == 208)
L.add("s4-top5-rca note / together 25% of 2024 exports", "25%", f"{s24[top5.index].sum():.2f}", BACI, close(25, s24[top5.index].sum(), dec=0))
c = chart("s4-top5-peers")
bad = []
for iso, nm in (("SEN", "Senegal"), ("CIV", "Côte d'Ivoire"), ("GHA", "Ghana"), ("MLI", "Mali")):
    t5 = rc23[iso].sort_values(ascending=False).head(5)
    rows_ = [r for r in c["data"]["rows"] if r[0] == nm]
    for r, (h, v) in zip(rows_, t5.items()):
        if not (r[2].split()[1] == h and close(r[3], v, dec=2) and close(r[4], sh23[iso].get(h, 0), dec=1)):
            bad.append((nm, r[1:], h, round(v, 2), round(sh23[iso].get(h, 0), 1)))
L.add("s4-top5-peers / 20 rows (top 5 chapters by RCA 2023, RCA, share)", "20 rows", bad or "all equal", BACI, not bad)
# fuels
c = chart("s4-fuel-share")
fs = {}
for s in c["data"]["series"]:
    if s["iso3"] == "SSF":
        ref = {y: 100 * ssa_ex[y]["27"] / ssa_ex[y].sum() for y in ssa_ex}
    elif s["iso3"] in ("WLD",):
        ref = {y: 100 * wt.loc[y]["27"] / wt.loc[y].sum() for y in range(2003, 2025)}
    else:
        ref = {y: 100 * ex.loc[(s["iso3"], y)]["27"] / ex.loc[(s["iso3"], y)].sum() for y in range(2003, 2025) if (s["iso3"], y) in ex.index}
    fs[s["iso3"]] = ref
    compare_series(L, "s4-fuel-share", {"name": s["name"], "x": [x for x, y in zip(s["x"], s["y"]) if y is not None], "y": [y for y in s["y"] if y is not None]}, ref, 1, raw=BACI)
wf = {y: 100 * wt.loc[y]["27"] / wt.loc[y].sum() for y in (2023, 2024)}
hs6 = pd.read_parquet(os.path.join(CLEAN, "trade_sen_hs6.parquet"))
cr = {y: hs6[(hs6.flow == "export") & (hs6.year == y) & (hs6.hs6.str[:4] == "2709")].value_kusd.sum() / 1e3 for y in (2023, 2024)}
L.add("s4-fuel-share takeaway+note / SEN 19 (2023) to 31 (2024), world 13 (2024); crude 919 m (2024) from 18 m (2023)", "19, 31, 13, 919, 18",
      f"{fs['SEN'][2023]:.2f}, {fs['SEN'][2024]:.2f}, {wf[2024]:.2f}, {cr[2024]:.1f}, {cr[2023]:.1f}", BACI + " + trade_sen_hs6",
      close(19, fs["SEN"][2023], dec=0) and close(31, fs["SEN"][2024], dec=0) and close(13, wf[2024], dec=0) and close(919, cr[2024], dec=0) and close(18, cr[2023], dec=0))
fsh = {iso: 100 * exp24.loc[iso]["27"] / exp24.loc[iso].sum() for iso in exp24.index}
rk = ranks(fsh, universe=set(exp24.index))
r_ = rw["Fuel (HS 27) share of goods exports, 2024 (%)"]
L.add("s4-endowments-table / fuel share 2024 SEN 31.0, CIV 12.3, GHA 26.5, MLI 10.1; medians SSA 4.2, world 5.1; 40 of 208, 10 of 48", r_[1:9],
      [round(fsh[k], 1) for k in ("SEN", "CIV", "GHA", "MLI")] + [round(statistics.median([v for k, v in fsh.items() if k in SSA]), 2), round(statistics.median(fsh.values()), 2), f"{rk['global']} of {rk['global_n']}", f"{rk['regional']} of {rk['regional_n']}"],
      BACI, all(close(r_[i + 1], fsh[k], dec=1) for i, k in enumerate(("SEN", "CIV", "GHA", "MLI"))) and close(4.2, statistics.median([v for k, v in fsh.items() if k in SSA]), dec=1)
      and close(5.1, statistics.median(fsh.values()), dec=1) and r_[7] == f"{rk['global']} of {rk['global_n']}" and r_[8] == f"{rk['regional']} of {rk['regional_n']}")
# fuels effect
c = chart("s4-rca-fuels-effect")
fac = {y: (1 - ex.loc[("SEN", y)]["27"] / ex.loc[("SEN", y)].sum()) / (1 - wt.loc[y]["27"] / wt.loc[y].sum()) for y in (2023, 2024)}
nf = {y: (ex.loc[("SEN", y)].sum() - ex.loc[("SEN", y)]["27"]) / 1e3 for y in (2023, 2024)}
rnf = rca_c("SEN", 2024, drop=["27"])
top10 = ex.loc[("SEN", 2024)].drop("27").sort_values(ascending=False).head(10).index.tolist()
bad = []
s_all, s_nf = c["data"]["series"]
for i, lab_ in enumerate(s_all["x"]):
    h = lab_.split()[1]
    if h != top10[i] or not close(s_all["y"][i], r24[h], dec=2) or not close(s_nf["y"][i], rnf[h], dec=2):
        bad.append((lab_, s_all["y"][i], round(r24[h], 3), s_nf["y"][i], round(rnf[h], 3)))
L.add("s4-rca-fuels-effect / 10 chapters x 2 bars (top 10 non-fuel chapters 2024)", "20 bars", bad or "all equal, same top-10 order", BACI, not bad)
L.add("s4-rca-fuels-effect / factors 0.79 (2024), 0.95 (2023); about 21% vs 5%; 16% drop; world fuel 13.1%; non-fuel 4,866 m (2023), 4,709 m (2024)", "0.79, 0.95, 21, 5, 16, 13.1, 4866, 4709",
      f"{fac[2024]:.4f}, {fac[2023]:.4f}, {100*(1-fac[2024]):.2f}, {100*(1-fac[2023]):.2f}, {100*(fac[2023]-fac[2024]):.2f} pts or {100*(1-fac[2024]/fac[2023]):.2f}% relative, {wf[2024]:.2f}, {nf[2023]:.0f}, {nf[2024]:.0f}", BACI,
      close(0.79, fac[2024], dec=2) and close(0.95, fac[2023], dec=2) and close(21, 100 * (1 - fac[2024]), dec=0) and close(5, 100 * (1 - fac[2023]), dec=0) and close(13.1, wf[2024], dec=1)
      and close(4866, nf[2023], dec=0) and close(4709, nf[2024], dec=0) and close(16, 100 * (fac[2023] - fac[2024]), dec=0))
# labour test chart
c = chart("s4-labour-rca-lpi")
bad = []
x23w = wt.loc[2023]
for s in c["data"]["series"]:
    iso = s["iso3"]
    rr = rca_c(iso, 2023)
    xx = ex.loc[(iso, 2023)]
    comb = (xx[["61", "62", "64"]].sum() / xx.sum()) / (x23w[["61", "62", "64"]].sum() / x23w.sum())
    for xl, y in zip(s["x"], s["y"]):
        ref = comb if "together" in xl else rr[xl.split()[1]]
        if not (close(y, ref, rel=0.006) or close(y, ref, dec=2)):
            bad.append((iso, xl, y, round(ref, 5)))
L.add("s4-labour-rca-lpi / 24 bars (6 countries x 3 chapters + combined)", "24 bars", bad or "all equal to 3 significant figures", BACI, not bad)
exp23 = ex.xs(2023, level=1)
exp23 = exp23[exp23.index.isin(ECON) & (exp23.sum(axis=1) > 0)]
combv = {iso: (exp23.loc[iso][["61", "62", "64"]].sum() / exp23.loc[iso].sum()) / (x23w[["61", "62", "64"]].sum() / x23w.sum()) for iso in exp23.index}
cr_ = {iso: ranks(combv, iso, universe=set(exp23.index)) for iso in ("SEN", "CIV", "GHA", "MLI", "BGD", "VNM")}
L.add("s4-labour-rca-lpi note / combined RCA ranks 2023 among 208: SEN 121 (16 of 48), CIV 114, GHA 131, MLI 182, BGD 1, VNM 15", "121/208 (16/48), 114, 131, 182, 1, 15",
      {k: (v["global"], v["global_n"], v["regional"]) for k, v in cr_.items()}, BACI,
      len(exp23) == 208 and [cr_[k]["global"] for k in ("SEN", "CIV", "GHA", "MLI", "BGD", "VNM")] == [121, 114, 131, 182, 1, 15] and cr_["SEN"]["regional"] == 16 and cr_["SEN"]["regional_n"] == 48)
l18 = {k: x for k, x in lpi66_year("LP.LPI.OVRL.XQ", 2018).items() if k in economies()}
l23 = {k: x for k, x in lpi66_year("LP.LPI.OVRL.XQ", 2023).items() if k in economies()}
lr = {k: rank_of(l18, k)[0] for k in ("SEN", "CIV", "GHA", "MLI", "BGD", "VNM")}
lr23 = {k: rank_of(l23, k) for k in ("GHA", "MLI", "BGD", "VNM")}
L.add("s4-labour-rca-lpi / LPI 2018 ranks of 160: SEN 141, CIV 50, GHA 106, MLI 96, BGD 100, VNM 39; 2023 of 139: GHA 97, MLI 88, BGD 88, VNM 43", "141, 50, 106, 96, 100, 39; 97, 88, 88, 43",
      f"{lr}; {lr23}", "lpi/LP.LPI.OVRL.XQ_source66.json", lr == {"SEN": 141, "CIV": 50, "GHA": 106, "MLI": 96, "BGD": 100, "VNM": 39} and {k: v[0] for k, v in lr23.items()} == {"GHA": 97, "MLI": 88, "BGD": 88, "VNM": 43} and all(v[1] == 139 for v in lr23.values()))
# literacy row in endowments table
li = wdi("SE.ADT.LITR.ZS")
lat = li[(li.year >= 2016)].sort_values("year").groupby("iso3").tail(1)
lv = {r.iso3: r.value for r in lat.itertuples() if r.iso3 in ECON}
ly = {r.iso3: r.year for r in lat.itertuples()}
rk = ranks(lv, universe=ECON)
r_ = rw["Adult literacy, % (latest year)"]
der = [f"{lv[k]:.0f} ({ly[k]})" for k in ("SEN", "CIV", "GHA", "MLI")] + [f"{wdi_val('SE.ADT.LITR.ZS','SSF',2024):.0f} (2024, WDI aggregate)", f"{wdi_val('SE.ADT.LITR.ZS','WLD',2024):.0f} (2024, WDI aggregate)", f"{rk['global']} of {rk['global_n']}", f"{rk['regional']} of {rk['regional_n']}"]
L.add("s4-endowments-table / literacy row (latest from 2016 on, 119 economies)", r_[1:9], der, "wdi/SE.ADT.LITR.ZS", list(r_[1:9]) == der)
L.dump()
