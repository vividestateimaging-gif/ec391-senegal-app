"""Section 4: independent re-derivation from data/raw: BACI (our aggregate of the raw zip), PWT 11.0 xlsx, WDI CSVs,
LPI JSON, Comtrade HS 2002 reference."""
import sys, os, json, zipfile, re, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *

R = Results("s4")
ECON = economies(); SSA = ssa(); M = meta(); AGG = set(M.loc[M.is_agg, "iso3"])
def W(code):
    return wdi(code).pivot(index="iso3", columns="year", values="value")
def fp(code):
    return wdi_path(code).replace(ROOT + "/", "")
def rk(s):
    a_, b_ = s.split(" of "); return int(a_), int(b_)
def sdict(c, name):
    for s in c["data"]["series"]:
        if s["name"] == name:
            return dict(zip(s["x"], s["y"]))
    raise KeyError(name)
def sig_tol(v, sig=3):
    """tolerance for a value shown to about 3 significant figures (or 2 decimals if larger)"""
    v = abs(float(v))
    if v == 0:
        return 5e-7
    d = decimals_of(v)
    return 0.5 * 10 ** (-d) + 1e-12

Z = zipfile.ZipFile(os.path.join(ROOT, "reviews/wave5/scratch/r3_baci/r3_baci_agg.zip"))
def rz(n, **kw):
    return pd.read_csv(Z.open(n), **kw)
FB = "data/raw/baci (BACI_HS02_V202601.zip, our aggregate)"
codes = rz("country_codes.csv", keep_default_na=False, dtype={"country_code": int})
C2I = dict(zip(codes.country_code, codes.country_iso3)); I2C = {v: k for k, v in C2I.items() if v in ECON}
w2 = rz("w2.csv")
w2["iso"] = w2.i.map(C2I)
X = w2.pivot_table(index=["year", "iso"], columns="hs2", values="v", aggfunc="sum", fill_value=0.0)
Xtot = X.sum(axis=1)
Wk = w2.groupby(["year", "hs2"]).v.sum().unstack(fill_value=0.0)
Wt = Wk.sum(axis=1)
def rca_ch(y, iso, k):
    x = X.loc[(y, iso)].get(k, 0.0) if (y, iso) in X.index else 0.0
    return (x / Xtot.loc[(y, iso)]) / (Wk.loc[y, k] / Wt.loc[y])
def share_ch(y, iso, ks):
    return sum(X.loc[(y, iso)].get(k, 0.0) for k in ks) / Xtot.loc[(y, iso)] * 100
def rca_set(y, iso, ks):
    x = sum(X.loc[(y, iso)].get(k, 0.0) for k in ks) if (y, iso) in X.index else 0.0
    return (x / Xtot.loc[(y, iso)]) / (sum(Wk.loc[y].get(k, 0.0) for k in ks) / Wt.loc[y])
GROUPS = {"Agriculture and food": [h for h in range(1, 25) if h != 3], "Fish": [3], "Fuels and mining": [25, 26, 27, 71], "Chemicals": list(range(28, 39)),
          "Manufacturing": [h for h in range(39, 97) if h not in (71, 77)], "Other": [97]}
def ssa_rca(y, ks):
    isos = [i for i in X.loc[y].index if i in SSA]
    x = X.loc[y].loc[isos]
    return (x[[k for k in ks if k in x.columns]].sum().sum() / x.sum().sum()) / (sum(Wk.loc[y].get(k, 0.0) for k in ks) / Wt.loc[y]), len(isos)

# ---------------------------------------------------------------- broad groups
c = chart("s4-rca-broad-groups")
for s in c["data"]["series"]:
    if s["iso3"] == "SSF":
        der = {g: ssa_rca(2023, ks)[0] for g, ks in GROUPS.items()}
    else:
        der = {g: rca_set(2023, s["iso3"], ks) for g, ks in GROUPS.items()}
    R.ser("s4-rca-broad-groups", s["name"], dict(zip(s["x"], s["y"])), der, FB)
R.num("s4-rca-broad-groups note", "SSA BACI exporters combined (48)", 48, ssa_rca(2023, [3])[1], FB)
for g, v in [("Fish", 14.9), ("Fuels and mining", 2.3), ("Agriculture and food", 2.2), ("Chemicals", 1.11), ("Manufacturing", 0.23)]:
    R.num("s4.md 4.1 / home", f"SEN {g} RCA 2023", v, rca_set(2023, "SEN", GROUPS[g]), FB)
for iso, v in [("CIV", 0.33), ("GHA", 0.10), ("MLI", 0.12)]:
    R.num("s4.md 4.1 / 4.4", f"{iso} manufacturing RCA 2023", v, rca_set(2023, iso, GROUPS["Manufacturing"]), FB)
R.num("s4.md 4.1 / 4.4", "SSA manufacturing RCA 2023", 0.37, ssa_rca(2023, GROUPS["Manufacturing"])[0], FB)
for k, v in [(61, 0.06), (62, 0.06), (64, 0.19)]:
    R.num("s4.md 4.4 / home / s4-rca-broad-groups note", f"SEN HS{k} RCA 2023", v, rca_ch(2023, "SEN", k), FB)
R.num("s4.md 4.4 / note", "HS 61+62+64 share of 2023 exports", 0.3, share_ch(2023, "SEN", [61, 62, 64]), FB)
# trend
c = chart("s4-rca-senegal-trend")
for s in c["data"]["series"]:
    der = {y: rca_set(y, "SEN", GROUPS[s["name"]]) for y in s["x"]}
    R.ser("s4-rca-senegal-trend", s["name"], dict(zip(s["x"], s["y"])), der, FB)
for g, y, v in [("Fuels and mining", 2013, 1.3), ("Fuels and mining", 2023, 2.3), ("Chemicals", 2013, 0.88), ("Chemicals", 2023, 1.11), ("Fish", 2013, 26.6), ("Fish", 2023, 14.9),
                ("Agriculture and food", 2013, 3.1), ("Agriculture and food", 2023, 2.2), ("Manufacturing", 2013, 0.35), ("Manufacturing", 2023, 0.23), ("Fuels and mining", 2024, 2.83), ("Fish", 2024, 10.98)]:
    R.num("s4.md 4.2", f"SEN {g} RCA {y}", v, rca_set(y, "SEN", GROUPS[g]), FB)
d13 = {g: rca_set(2023, "SEN", ks) - rca_set(2013, "SEN", ks) for g, ks in GROUPS.items() if g != "Other"}
R.add("s4-rca-senegal-trend takeaway", "Rose: Fuels and mining, Chemicals; fell: Agri, Fish, Manufacturing", "rose FM, Chem", ",".join(g for g, v in d13.items() if v > 0), FB,
      "match" if sorted(g for g, v in d13.items() if v > 0) == ["Chemicals", "Fuels and mining"] else "MISMATCH")

# ---------------------------------------------------------------- heatmap (z = 2023, frames), capped at 5
c = chart("s4-rca-heatmap")
CI = {"Senegal": "SEN", "Côte d'Ivoire": "CIV", "Ghana": "GHA", "Mali": "MLI"}
chs = [int(re.match(r"HS (\d+)", y).group(1)) for y in c["data"]["y"]]
nbad = 0; ntot = 0; firstbad = []
def heat_check(y, Zm, label):
    global nbad, ntot
    for ri, k in enumerate(chs):
        for ci, cn in enumerate(c["data"]["x"]):
            shown = Zm[ri][ci]
            der = min(rca_ch(y, CI[cn], k), 5.0)
            ntot += 1
            if not close(shown, der, tol=sig_tol(shown)):
                nbad += 1
                if len(firstbad) < 6:
                    firstbad.append(f"{label} HS{k} {cn}: {shown} vs {der:.5g}")
heat_check(2023, c["data"]["z"], "z")
for fy, Zm in c["data"]["frames"].items():
    heat_check(int(fy), Zm, fy)
R.add("s4-rca-heatmap", "All cells (z and 6 year frames), RCA capped at 5", f"{ntot} cells", f"{ntot - nbad}/{ntot} equal", FB, "match" if nbad == 0 else "MISMATCH", "; ".join(firstbad), points=ntot)
# chapter selection rule and sort
sel = set()
for iso in CI.values():
    for k in Wk.columns:
        if (2023, iso) in X.index and X.loc[(2023, iso)].get(k, 0) > 0 and rca_ch(2023, iso, k) >= 1 and share_ch(2023, iso, [k]) >= 1:
            sel.add(int(k))
for y in (2023, 2024):
    sel |= set(int(k) for k in X.loc[(y, "SEN")].sort_values(ascending=False).index[:10])
order = sorted(sel, key=lambda k: -rca_ch(2023, "SEN", k))
R.add("s4-rca-heatmap note", "Chapter list = rule in note, sorted by SEN 2023 RCA", ",".join(map(str, chs)), ",".join(map(str, order)), FB, "match" if order == chs else "MISMATCH")
for iso, k, rv, sv in [("SEN", 27, 1.3, 19), ("SEN", 71, 4.3, 18), ("SEN", 3, 14.9, 9), ("SEN", 28, 9.8, 8), ("CIV", 18, 109, 29), ("GHA", 18, 28, 8), ("MLI", 71, 21, 87)]:
    R.num("s4.md 4.1 / s4-rca-heatmap takeaway", f"{iso} HS{k} RCA 2023", rv, rca_ch(2023, iso, k), FB)
    R.num("s4.md 4.1 / s4-rca-heatmap takeaway", f"{iso} HS{k} share 2023", sv, share_ch(2023, iso, [k]), FB, dec=0)
noadv = all(rca_ch(2023, iso, k) < 1 for iso in CI.values() for k in (84, 85, 87))
R.add("s4.md 4.1", "None of the four has RCA >= 1 in HS 84, 85, 87 (2023)", "none", str(noadv), FB, "match" if noadv else "MISMATCH")
big = [k for k in X.loc[(2023, "SEN")].sort_values(ascending=False).index if rca_ch(2023, "SEN", k) > 1][:4]
R.add("s4.md 4.1", "Largest SEN 2023 chapters with RCA > 1: 27, 71, 03, 28", "27,71,3,28", ",".join(str(int(k)) for k in big), FB, "match" if [int(k) for k in big] == [27, 71, 3, 28] else "MISMATCH")
for iso, k in [("CIV", 18), ("GHA", 18), ("MLI", 71)]:
    cand = [kk for kk in X.loc[(2023, iso)].index if share_ch(2023, iso, [kk]) >= 1]
    top = max(cand, key=lambda kk: rca_ch(2023, iso, kk))
    R.add("s4 takeaways (peer top chapter by RCA, >= 1% of exports)", f"{iso} top chapter", f"HS {k}", f"HS {int(top)}", FB, "match" if int(top) == k else "MISMATCH")

# ---------------------------------------------------------------- top 5 tables
def top5(y, iso):
    ks = [k for k in X.loc[(y, iso)].index if X.loc[(y, iso)][k] > 0]
    return sorted(ks, key=lambda k: -rca_ch(y, iso, k))[:5]
def world_rank(y, k, iso):
    vals = {}
    for j in X.loc[y].index:
        if j in ECON:
            vals[j] = rca_ch(y, j, k)
    return rank_of(vals, iso), rank_of(vals, iso, universe=SSA), len(vals)
c = chart("s4-top5-rca")
t5 = top5(2024, "SEN")
shown_ch = [int(re.match(r"HS (\d+)", r_[1]).group(1)) for r_ in c["data"]["rows"]]
R.add("s4-top5-rca", "Top five chapters by RCA 2024 (order)", ",".join(map(str, shown_ch)), ",".join(str(int(k)) for k in t5), FB, "match" if shown_ch == [int(k) for k in t5] else "MISMATCH")
for r_ in c["data"]["rows"]:
    k = int(re.match(r"HS (\d+)", r_[1]).group(1)); T = f"s4-top5-rca HS{k}"
    R.num(T, "RCA 2024", r_[2], rca_ch(2024, "SEN", k), FB)
    R.num(T, "RCA 2023", r_[3], rca_ch(2023, "SEN", k), FB)
    R.num(T, "RCA 2014", r_[4], rca_ch(2014, "SEN", k), FB)
    R.num(T, "share 2024", r_[5], share_ch(2024, "SEN", [k]), FB)
    (a, b, nn) = world_rank(2024, k, "SEN")
    R.rank(T, "world rank 2024", *rk(r_[6]), a[0], a[1], FB)
    R.rank(T, "SSA rank 2024", *rk(r_[7]), b[0], b[1], FB)
R.num("s4-top5-rca note / s4.md", "Top five share of 2024 exports", 25, share_ch(2024, "SEN", t5), FB, dec=0)
R.num("s4-top5-rca note", "WB economies exporting in 2024", 208, len([j for j in X.loc[2024].index if j in ECON]), FB)
R.num("s4-top5-rca note", "Other BACI exporter codes 2024 (not WB economies)", 18, len([j for j in X.loc[2024].index if j not in ECON]), FB)
R.num("s4.md 4.1", "HS 28 share of 2024 exports", 6.7, share_ch(2024, "SEN", [28]), FB)
R.num("s4.md 4.1", "Chemicals share of 2024 exports", 9.4, share_ch(2024, "SEN", GROUPS["Chemicals"]), FB)
c = chart("s4-top5-peers")
NM = {"Senegal": "SEN", "Côte d'Ivoire": "CIV", "Ghana": "GHA", "Mali": "MLI"}
for cn, iso in NM.items():
    rows = [r_ for r_ in c["data"]["rows"] if r_[0] == cn]
    t = top5(2023, iso)
    sh_ = [int(re.match(r"HS (\d+)", r_[2]).group(1)) for r_ in rows]
    R.add("s4-top5-peers", f"{iso} top five 2023 (order)", ",".join(map(str, sh_)), ",".join(str(int(k)) for k in t), FB, "match" if sh_ == [int(k) for k in t] else "MISMATCH")
    for r_ in rows:
        k = int(re.match(r"HS (\d+)", r_[2]).group(1))
        R.num(f"s4-top5-peers {iso} HS{k}", "RCA 2023", r_[3], rca_ch(2023, iso, k), FB)
        R.num(f"s4-top5-peers {iso} HS{k}", "share 2023", r_[4], share_ch(2023, iso, [k]), FB)
def g_of(k):
    for g, ks in GROUPS.items():
        if k in ks:
            return g
R.add("s4-top5-peers takeaway / s4.md", "SEN 2023 top five span 5 broad groups", "5", str(len(set(g_of(int(k)) for k in top5(2023, "SEN")))), FB, "match" if len(set(g_of(int(k)) for k in top5(2023, "SEN"))) == 5 else "MISMATCH")
R.add("s4.md 4.1", "2023 top five has HS 16 instead of HS 12", "HS16 in, HS12 out", f"{16 in [int(k) for k in top5(2023, 'SEN')]}, {12 in [int(k) for k in top5(2023, 'SEN')]}", FB,
      "match" if 16 in [int(k) for k in top5(2023, "SEN")] and 12 not in [int(k) for k in top5(2023, "SEN")] else "MISMATCH")
R.num("s4.md 4.1", "Gold share Ghana 2023", 57.0, share_ch(2023, "GHA", [71]), FB)
R.num("s4.md 4.1", "Gold share Mali 2023", 86.9, share_ch(2023, "MLI", [71]), FB)
fell = [k for k in t5 if rca_ch(2024, "SEN", k) < rca_ch(2023, "SEN", k)]
R.add("s4.md 4.2", "Of 2024 top five, 67, 03, 28 fell 2023->2024; 25, 12 rose", "fell 67,3,28", ",".join(str(int(k)) for k in fell), FB, "match" if sorted(int(k) for k in fell) == [3, 28, 67] else "MISMATCH")

# ---------------------------------------------------------------- chapter detail (HS4 inside chapters), from SEN HS6 rows
sen = rz("sen_rows.csv"); sx = sen[sen.i == 686].copy(); sx["hs2"] = sx.k // 10000; sx["hs4"] = sx.k // 100
hsref = json.load(open(os.path.join(ROOT, "data/raw/comtrade/T1.2_comtrade_reference_H2.json")))["results"]
HSN = {r_["id"]: r_["text"].split(" - ", 1)[1] if " - " in r_["text"] else r_["text"] for r_ in hsref}
def name_ok(shown, code):
    off = HSN.get(code, "")
    offn = re.sub(r"\([^)]*\)", "", off).lower()
    words = [w_ for w_ in re.findall(r"[a-z]+", shown.lower()) if len(w_) > 2]
    return all(w_ in offn for w_ in words), off
c = chart("s4-chapter-detail")
for r_ in c["data"]["rows"]:
    k = int(re.match(r"HS (\d+)", r_[0]).group(1)); T = f"s4-chapter-detail HS{k}"
    R.num(T, "RCA 2023", r_[1], rca_ch(2023, "SEN", k), FB)
    R.num(T, "share 2023", r_[2], share_ch(2023, "SEN", [k]), FB)
    q = sx[(sx.year == 2023) & (sx.hs2 == k)].groupby("hs4").v.sum().sort_values(ascending=False)
    h4 = int(re.match(r"HS (\d+)", r_[3]).group(1))
    R.add(T, "Leading HS4 heading 2023", str(h4), str(int(q.index[0])), FB, "match" if int(q.index[0]) == h4 else "MISMATCH")
    R.num(T, "heading share of chapter", r_[4], q.iloc[0] / q.sum() * 100, FB)
    ok, off = name_ok(re.sub(r"^HS \d+ ", "", r_[3]), f"{h4:04d}")
    R.add(T, "Heading name derived from official HS 2002 name", r_[3][:60], off[:90], "data/raw/comtrade/T1.2_comtrade_reference_H2.json", "match" if ok else "MISMATCH")
q = sx[(sx.year == 2023) & (sx.hs4 == 6704)].groupby("k").v.sum().sort_values(ascending=False)
R.add("s4-chapter-detail note / s4.md", "Largest HS6 line in HS 6704 (2023) = 670419", "670419", str(int(q.index[0])), FB, "match" if int(q.index[0]) == 670419 else "MISMATCH")
q4 = sx[(sx.year == 2024) & (sx.hs4 == 6704)].groupby("k").v.sum().sort_values(ascending=False)
R.add("s4.md (no year given)", "Largest HS6 line in HS 6704 (2024) also 670419", "670419", str(int(q4.index[0])), FB, "match" if int(q4.index[0]) == 670419 else "MISMATCH")
R.num("s4.md", "HS 67 share of 2024 exports (1.2%)", 1.2, share_ch(2024, "SEN", [67]), FB)
c28 = sx[(sx.year == 2023) & (sx.hs2.between(28, 38))]
R.num("s4 takeaways 4.1", "Phosphoric acid share of chemical exports 2023 (73%)", 73, c28[c28.hs4 == 2809].v.sum() / c28.v.sum() * 100, FB, dec=0)
for k, v in [(12, 92.9), (27, 97)]:
    q = sx[(sx.year == 2023) & (sx.hs2 == k)].groupby("hs4").v.sum()
    R.num("s4.md 4.1", f"Leading heading share of HS{k} 2023", v, q.max() / q.sum() * 100, FB)

# ---------------------------------------------------------------- shift table
c = chart("s4-rca-shift-table")
def direction(a, b):
    if a < 1 <= b: return "New advantage"
    if a >= 1 > b: return "Advantage lost"
    if b >= a * 1.25: return "Rising"
    if b <= a * 0.8: return "Falling"
    return "Stable"
for r_ in c["data"]["rows"]:
    k = int(re.match(r"HS (\d+)", r_[0]).group(1)); T = f"s4-rca-shift-table HS{k}"
    for col, y in [(1, 2013), (2, 2023), (3, 2024)]:
        R.num(T, f"RCA {y}", r_[col], rca_ch(y, "SEN", k), FB)
    R.num(T, "share 2023", r_[4], share_ch(2023, "SEN", [k]), FB)
    dd = direction(rca_ch(2013, "SEN", k), rca_ch(2023, "SEN", k))
    R.add(T, "direction", r_[5], dd, FB, "match" if dd == r_[5] else "MISMATCH")
above = {y: [k for k in X.loc[(y, "SEN")].index if X.loc[(y, "SEN")][k] > 0 and rca_ch(y, "SEN", k) > 1] for y in (2013, 2023, 2024)}
for y, n_, cov in [(2013, 30, 83), (2023, 27, 91), (2024, 23, 89)]:
    R.num("s4-rca-shift-table / s4.md / takeaways", f"Chapters with RCA > 1 in {y}", n_, len(above[y]), FB)
    R.num("s4-rca-shift-table / s4.md / takeaways", f"Their share of exports {y}", cov, share_ch(y, "SEN", above[y]), FB, dec=0)
listed = set(above[2013]) | set(above[2023]) | set(above[2024])
big_ = [k for k in listed if max(share_ch(y, "SEN", [k]) for y in (2013, 2023, 2024)) >= 0.5]
R.num("s4-rca-shift-table note", "Niche chapters left out (RCA > 1 but < 0.5% in all three years)", 7, len(listed) - len(big_), FB)
shown_ks = sorted(int(re.match(r"HS (\d+)", r_[0]).group(1)) for r_ in c["data"]["rows"])
R.add("s4-rca-shift-table", "Rows = chapters with RCA > 1 in 2013/2023/2024 and >= 0.5% share", ",".join(map(str, shown_ks)), ",".join(str(int(k)) for k in sorted(big_)), FB, "match" if shown_ks == sorted(int(k) for k in big_) else "MISMATCH")

# ---------------------------------------------------------------- fuels effect
c = chart("s4-rca-fuels-effect")
nonfuel = [k for k in X.loc[(2024, "SEN")].sort_values(ascending=False).index if k != 27][:10]
labels = c["data"]["series"][0]["x"]
lk = [int(re.match(r"HS (\d+)", l).group(1)) for l in labels]
R.add("s4-rca-fuels-effect", "Ten largest non-fuel chapters 2024", ",".join(map(str, lk)), ",".join(str(int(k)) for k in nonfuel), FB, "match" if lk == [int(k) for k in nonfuel] else "MISMATCH")
def rca_nofuel(y, iso, k):
    x = X.loc[(y, iso)]; xt = Xtot.loc[(y, iso)] - x.get(27, 0)
    return (x.get(k, 0) / xt) / (Wk.loc[y, k] / (Wt.loc[y] - Wk.loc[y, 27]))
R.ser("s4-rca-fuels-effect", "All products", dict(zip(labels, c["data"]["series"][0]["y"])), {l: rca_ch(2024, "SEN", k) for l, k in zip(labels, lk)}, FB)
R.ser("s4-rca-fuels-effect", "Fuels removed", dict(zip(labels, c["data"]["series"][1]["y"])), {l: rca_nofuel(2024, "SEN", k) for l, k in zip(labels, lk)}, FB)
def factor(y):
    fs = X.loc[(y, "SEN")].get(27, 0) / Xtot.loc[(y, "SEN")]; fw = Wk.loc[y, 27] / Wt.loc[y]
    return (1 - fs) / (1 - fw)
R.num("s4-rca-fuels-effect note / s4.md", "Factor 2024", 0.79, factor(2024), FB)
R.num("s4-rca-fuels-effect note / s4.md", "Factor 2023", 0.95, factor(2023), FB)
R.num("s4-rca-fuels-effect takeaway / s4.md", "Cut 2024 %", 21, (1 - factor(2024)) * 100, FB, dec=0)
R.num("s4-rca-fuels-effect takeaway / s4.md", "Cut 2023 %", 5, (1 - factor(2023)) * 100, FB, dec=0)
R.num("s4-rca-fuels-effect takeaway / s4.md", "Extra drop (points)", 16, (factor(2023) - factor(2024)) * 100, FB, dec=0, note="21% - 5% rounded")
R.num("s4-rca-fuels-effect note / s4.md / s4-endowments", "Fuel share 2024", 31.0, share_ch(2024, "SEN", [27]), FB)
cr24 = sx[(sx.year == 2024) & (sx.hs4 == 2709)].v.sum(); rf24 = sx[(sx.year == 2024) & (sx.hs4 == 2710)].v.sum()
R.num("s4-rca-fuels-effect note / s4.md", "Crude share 2024", 13.5, cr24 / Xtot.loc[(2024, "SEN")] * 100, FB)
R.num("s4-rca-fuels-effect note / s4.md", "Refined share 2024", 17.2, rf24 / Xtot.loc[(2024, "SEN")] * 100, FB)
R.num("s4-rca-fuels-effect note / s4.md", "World fuel share 2024", 13.1, Wk.loc[2024, 27] / Wt.loc[2024] * 100, FB)
R.num("s4-rca-fuels-effect note / s4.md", "Non-fuel exports 2023 (million)", 4866, (Xtot.loc[(2023, "SEN")] - X.loc[(2023, "SEN")].get(27, 0)) / 1000, FB)
R.num("s4-rca-fuels-effect note / s4.md", "Non-fuel exports 2024 (million)", 4709, (Xtot.loc[(2024, "SEN")] - X.loc[(2024, "SEN")].get(27, 0)) / 1000, FB)
R.num("s4-fuel-share note / s4.md", "Crude exports 2024 (million)", 919, cr24 / 1000, FB)
R.num("s4-fuel-share note / s4.md", "Crude exports 2023 (million)", 18, sx[(sx.year == 2023) & (sx.hs4 == 2709)].v.sum() / 1000, FB)

# ---------------------------------------------------------------- fuel share chart + endowment fuel row
c = chart("s4-fuel-share")
for s in c["data"]["series"]:
    if s["iso3"] == "SSF":
        der = {}
        for y in s["x"]:
            isos = [i for i in X.loc[y].index if i in SSA]
            xx = X.loc[y].loc[isos]
            der[y] = xx[27].sum() / xx.sum().sum() * 100
    elif s["iso3"] == "WLD":
        der = {y: Wk.loc[y, 27] / Wt.loc[y] * 100 for y in s["x"]}
    else:
        der = {y: (share_ch(y, s["iso3"], [27]) if (y, s["iso3"]) in X.index else None) for y in s["x"]}
    R.ser("s4-fuel-share", s["name"], dict(zip(s["x"], s["y"])), der, FB)
sw = [s["iso3"] for s in c["data"]["series"] if s["iso3"] not in ("SSF", "WLD")]
zero = sum(1 for iso in sw for y in range(2003, 2025) if (y, iso) in X.index and X.loc[(y, iso)].get(27, 0) == 0)
R.num("s4-fuel-share note", "Country-years in the switcher with no fuel exports", 9, zero, FB)
fs24 = {j: share_ch(2024, j, [27]) for j in X.loc[2024].index if j in ECON}
c = chart("s4-endowments-table")
rows = {r_[0]: r_ for r_ in c["data"]["rows"]}
r_ = rows["Fuel (HS 27) share of goods exports, 2024 (%)"]
for col, iso in [(1, "SEN"), (2, "CIV"), (3, "GHA"), (4, "MLI")]:
    R.num("s4-endowments-table fuel row", iso, r_[col], fs24[iso], FB)
R.num("s4-endowments-table fuel row", "SSA median", float(r_[5].split()[0]), float(np.median([v for k, v in fs24.items() if k in SSA])), FB)
R.num("s4-endowments-table fuel row", "World median", float(r_[6].split()[0]), float(np.median(list(fs24.values()))), FB)
a = rank_of(fs24, "SEN"); b = rank_of(fs24, "SEN", universe=SSA)
R.rank("s4-endowments-table fuel row / s4.md", "world", *rk(r_[7]), a[0], a[1], FB)
R.rank("s4-endowments-table fuel row / s4.md", "SSA", *rk(r_[8]), b[0], b[1], FB)

# ---------------------------------------------------------------- PWT
px = pd.ExcelFile(os.path.join(ROOT, "data/raw/pwt/pwt110.xlsx"))
sheet = [s for s in px.sheet_names if s.lower() == "data"][0]
pwt = px.parse(sheet)
FP = "data/raw/pwt/pwt110.xlsx"
p23 = pwt[pwt.year == 2023].set_index("countrycode")
core = p23[p23[["emp", "cn", "cgdpo"]].notna().all(axis=1)]
core = core[core.index.isin(ECON)]
R.num("s4-capital-per-worker note", "WB economies with 2023 emp, cn, cgdpo", 173, len(core), FP)
R.num("s4-capital-per-worker note", "of which SSA", 45, int(core.index.isin(SSA).sum()), FP)
kpw = (core.cn / core.emp)
c = chart("s4-capital-per-worker")
for s in c["data"]["series"]:
    iso = s["iso3"]
    if iso == "SSF":
        der = float(kpw[kpw.index.isin(SSA)].median())
    elif iso == "WLD":
        der = float(kpw.median())
    else:
        der = float(kpw[iso])
    R.num("s4-capital-per-worker", s["name"], s["y"][0], der, FP, dec=0)
a = rank_of(kpw.to_dict(), "SEN"); b = rank_of(kpw.to_dict(), "SEN", universe=SSA)
R.rank("s4-capital-per-worker rank / home / s4.md", "world", c["rank"]["global"], c["rank"]["global_n"], a[0], a[1], FP)
R.rank("s4-capital-per-worker rank / home / s4.md", "SSA", c["rank"]["regional"], c["rank"]["regional_n"], b[0], b[1], FP)
R.num("s4-capital-per-worker takeaway / s4.md", "x world median", 0.20, kpw["SEN"] / kpw.median(), FP)
R.num("s4-capital-per-worker takeaway / s4.md", "x SSA median", 1.13, kpw["SEN"] / kpw[kpw.index.isin(SSA)].median(), FP)
rows = {r_[0]: r_ for r_ in chart("s4-endowments-table")["data"]["rows"]}
r_ = rows["Capital per worker, 2023 (2021 US$, PPP)"]
for col, iso in [(1, "SEN"), (2, "CIV"), (3, "GHA"), (4, "MLI")]:
    R.num("s4-endowments-table capital row", iso, r_[col], float(kpw[iso]), FP, dec=0)
R.num("s4-endowments-table capital row", "SSA median", float(r_[5].split()[0].replace(",", "")), float(kpw[kpw.index.isin(SSA)].median()), FP, dec=0)
R.num("s4-endowments-table capital row", "World median", float(r_[6].split()[0].replace(",", "")), float(kpw.median()), FP, dec=0)
R.rank("s4-endowments-table capital row", "world", *rk(r_[7]), a[0], a[1], FP); R.rank("s4-endowments-table capital row", "SSA", *rk(r_[8]), b[0], b[1], FP)
# trend index rnna/emp, 2003 = 100
c = chart("s4-capital-per-worker-trend")
pw = pwt.set_index(["countrycode", "year"])
for s in c["data"]["series"]:
    iso = s["iso3"]
    base = pw.loc[(iso, 2003), "rnna"] / pw.loc[(iso, 2003), "emp"]
    der = {y: pw.loc[(iso, y), "rnna"] / pw.loc[(iso, y), "emp"] / base * 100 for y in s["x"]}
    R.ser("s4-capital-per-worker-trend", s["name"], dict(zip(s["x"], s["y"])), der, FP)
for iso, v in [("SEN", 69), ("CIV", 101), ("GHA", 42), ("MLI", 166)]:
    R.num("s4-capital-per-worker-trend takeaway / s4.md", f"{iso} growth 2003-2023 %", v, (pw.loc[(iso, 2023), "rnna"] / pw.loc[(iso, 2023), "emp"]) / (pw.loc[(iso, 2003), "rnna"] / pw.loc[(iso, 2003), "emp"]) * 100 - 100, FP, dec=0)
# abundance ratios
def ratios(universe_df, iso_or_set):
    sel = universe_df.loc[[i for i in universe_df.index if (i in iso_or_set if isinstance(iso_or_set, set) else i == iso_or_set)]]
    g = sel.cgdpo.sum() / universe_df.cgdpo.sum()
    return sel.emp.sum() / universe_df.emp.sum() / g, sel.cn.sum() / universe_df.cn.sum() / g
hcu = core[core.hc.notna()]
R.num("s4-abundance-ratios note", "Economies with hc (abundance)", 143, len(hcu), FP)
def hc_ratio(iso_or_set, u=hcu):
    sel = u.loc[[i for i in u.index if (i in iso_or_set if isinstance(iso_or_set, set) else i == iso_or_set)]]
    return ((sel.hc * sel.emp).sum() / (u.hc * u.emp).sum()) / (sel.cgdpo.sum() / u.cgdpo.sum())
c = chart("s4-abundance-ratios")
for s in c["data"]["series"]:
    iso = s["iso3"]
    key = SSA if iso == "SSF" else iso
    lr, kr = ratios(core, key)
    hr = hc_ratio(key) if (iso == "SSF" or iso in hcu.index) else None
    der = {"Labour (persons engaged)": lr, "Physical capital (capital stock)": kr, "Human capital (hc x persons engaged)": hr}
    R.ser("s4-abundance-ratios", s["name"], dict(zip(s["x"], s["y"])), der, FP)
lr, kr = ratios(core, "SEN")
R.num("s4.md / home", "SEN labour ratio (4.5)", 4.5, lr, FP); R.num("s4.md / home", "SEN capital ratio", 0.84, kr, FP)
R.num("s4.md", "SEN education-weighted labour ratio (2.9)", 2.9, hc_ratio("SEN"), FP)
for iso, v in [("CIV", 2.84), ("GHA", 2.73), ("MLI", 5.38)]:
    R.num("s4.md 4.3", f"{iso} labour ratio", v, ratios(core, iso)[0], FP)
lrs, krs = ratios(core, SSA)
R.num("s4.md 4.3", "SSA labour ratio", 4.01, lrs, FP); R.num("s4.md 4.3", "SSA capital ratio", 0.95, krs, FP)
for iso, v in [("BGD", 2.5), ("VNM", 1.9), ("SEN", 4.5), ("CIV", 2.8), ("GHA", 2.7), ("MLI", 5.4)]:
    R.num("s4-labour-rca-lpi note / s4.md", f"{iso} labour ratio (1 dp)", v, ratios(core, iso)[0], FP)
rows = {r_[0]: r_ for r_ in chart("s4-endowments-table")["data"]["rows"]}
for lab, idx in [("Labour abundance ratio, 2023", 0), ("Capital abundance ratio, 2023", 1)]:
    r_ = rows[lab]
    for col, iso in [(1, "SEN"), (2, "CIV"), (3, "GHA"), (4, "MLI")]:
        R.num(f"s4-endowments-table {lab}", iso, r_[col], ratios(core, iso)[idx], FP)
    R.num(f"s4-endowments-table {lab}", "SSA", float(r_[5].split()[0]), ratios(core, SSA)[idx], FP)
r_ = rows["Human capital abundance ratio, 2023"]
for col, iso in [(1, "SEN"), (2, "CIV"), (3, "GHA"), (4, "MLI")]:
    R.num("s4-endowments-table HC ratio", iso, r_[col], hc_ratio(iso), FP)
R.num("s4-endowments-table HC ratio", "SSA", float(r_[5].split()[0]), hc_ratio(SSA), FP)
# human capital index
hc = p23[p23.hc.notna() & p23.index.isin(ECON)].hc
r_ = rows["Human capital index, 2023 (PWT hc)"]
for col, iso in [(1, "SEN"), (2, "CIV"), (3, "GHA"), (4, "MLI")]:
    R.num("s4-endowments-table HC index", iso, r_[col], float(hc[iso]), FP)
R.num("s4-endowments-table HC index", "SSA median", float(r_[5].split()[0]), float(hc[hc.index.isin(SSA)].median()), FP)
R.num("s4-endowments-table HC index", "World median", float(r_[6].split()[0]), float(hc.median()), FP)
a = rank_of(hc.to_dict(), "SEN"); b = rank_of(hc.to_dict(), "SEN", universe=SSA)
R.rank("s4-endowments-table HC index / s4.md", "world", *rk(r_[7]), a[0], a[1], FP); R.rank("s4-endowments-table HC index / s4.md", "SSA", *rk(r_[8]), b[0], b[1], FP)

# ---------------------------------------------------------------- WDI rents and literacy
rt = W("NY.GDP.TOTL.RT.ZS"); FR = fp("NY.GDP.TOTL.RT.ZS")
c = chart("s4-resource-rents")
for s in c["data"]["series"]:
    R.ser("s4-resource-rents", s["name"], dict(zip(s["x"], s["y"])), rt.loc[s["iso3"]].to_dict(), FR)
v21 = {k: v for k, v in rt[2021].dropna().items() if k in ECON}
a = rank_of(v21, "SEN"); b = rank_of(v21, "SEN", universe=SSA)
R.rank("s4-resource-rents rank / s4.md", "world 2021", c["rank"]["global"], c["rank"]["global_n"], a[0], a[1], FR)
R.rank("s4-resource-rents rank / s4.md", "SSA 2021", c["rank"]["regional"], c["rank"]["regional_n"], b[0], b[1], FR)
for iso, v in [("SEN", 4.4), ("WLD", 3.1), ("SSF", 10.0), ("GHA", 13.3), ("MLI", 18.4), ("CIV", 4.7)]:
    R.num("s4-resource-rents / s4.md / s4-endowments-table", f"{iso} rents 2021", v, rt.loc[iso, 2021], FR)
r_ = rows["Natural resource rents, 2021 (% of GDP)"]
R.rank("s4-endowments-table rents", "world", *rk(r_[7]), a[0], a[1], FR); R.rank("s4-endowments-table rents", "SSA", *rk(r_[8]), b[0], b[1], FR)
for code, v in [("NY.GDP.MINR.RT.ZS", 2.9), ("NY.GDP.FRST.RT.ZS", 1.5), ("NY.GDP.NGAS.RT.ZS", 0.0026), ("NY.GDP.PETR.RT.ZS", 0.0)]:
    R.num("s4-resource-rents note / s4.md", f"SEN 2021 {code}", v, W(code).loc["SEN", 2021], fp(code))
R.add("s4-resource-rents note", "WDI rents series stops in 2021", "2021", str(int(rt.loc["SEN"].dropna().index.max())), FR, "match" if int(rt.loc["SEN"].dropna().index.max()) == 2021 else "MISMATCH")
lit = W("SE.ADT.LITR.ZS"); FL = fp("SE.ADT.LITR.ZS")
def latest(iso, start=2016):
    s_ = lit.loc[iso].dropna(); s_ = s_[s_.index >= start]
    return (float(s_.iloc[-1]), int(s_.index[-1])) if len(s_) else (None, None)
r_ = rows["Adult literacy, % (latest year)"]
for col, iso in [(1, "SEN"), (2, "CIV"), (3, "GHA"), (4, "MLI"), (5, "SSF"), (6, "WLD")]:
    v, y = latest(iso)
    sv, sy = r_[col].split()[0], int(re.search(r"\((\d{4})", r_[col]).group(1))
    R.num("s4-endowments-table literacy", f"{iso} value", float(sv), v, FL, dec=0)
    R.num("s4-endowments-table literacy", f"{iso} year", sy, y, FL)
lv = {k: latest(k)[0] for k in lit.index if k in ECON and latest(k)[0] is not None}
a = rank_of(lv, "SEN"); b = rank_of(lv, "SEN", universe=SSA)
R.rank("s4-endowments-table literacy / s4.md", "world", *rk(r_[7]), a[0], a[1], FL); R.rank("s4-endowments-table literacy / s4.md", "SSA", *rk(r_[8]), b[0], b[1], FL)

# ---------------------------------------------------------------- labour test + LPI
c = chart("s4-labour-rca-lpi")
for s in c["data"]["series"]:
    iso = s["iso3"]
    der = {"HS 61 Knitted apparel": rca_ch(2023, iso, 61), "HS 62 Woven apparel": rca_ch(2023, iso, 62), "HS 64 Footwear": rca_ch(2023, iso, 64), "HS 61, 62 and 64 together": rca_set(2023, iso, [61, 62, 64])}
    ok = all(close(v_, der[k_], tol=sig_tol(v_)) for k_, v_ in zip(s["x"], s["y"]))
    R.add("s4-labour-rca-lpi", s["name"], f"series n={len(s['y'])}", f"{'all' if ok else 'not all'} equal (3 s.f.)", FB, "match" if ok else "MISMATCH",
          "; ".join(f"{k_}: {v_} vs {der[k_]:.4g}" for k_, v_ in zip(s["x"], s["y"]) if not close(v_, der[k_], tol=sig_tol(v_))), points=len(s["y"]))
lab = {j: rca_set(2023, j, [61, 62, 64]) for j in X.loc[2023].index if j in ECON}
R.num("s4-labour-rca-lpi note", "WB economies exporting in 2023", 208, len(lab), FB)
for iso, rr in [("SEN", 121), ("CIV", 114), ("GHA", 131), ("MLI", 182), ("BGD", 1), ("VNM", 15)]:
    R.rank("s4-labour-rca-lpi note / s4.md", f"{iso} combined RCA world rank", rr, 208, *rank_of(lab, iso), FB)
r, n = rank_of(lab, "SEN", universe=SSA); R.rank("s4-labour-rca-lpi rank / s4.md / takeaways", "SEN combined RCA SSA rank", 16, 48, r, n, FB)
R.rank("s4-labour-rca-lpi rank field", "global", c["rank"]["global"], c["rank"]["global_n"], *rank_of(lab, "SEN"), FB)
AGG_ = AGG
lpi = wb_api_json("data/raw/lpi/LP.LPI.OVRL.XQ_source66.json"); lpi = lpi[~lpi.iso3.isin(AGG_)]
FLP = "data/raw/lpi/LP.LPI.OVRL.XQ_source66.json"
l18 = dict(zip(lpi[lpi.year == 2018].iso3, lpi[lpi.year == 2018].value)); l23 = dict(zip(lpi[lpi.year == 2023].iso3, lpi[lpi.year == 2023].value))
off = wdi("LP.LPI.OVRL.RK", base="data/raw/lpi"); off18 = off[off.year == 2018].set_index("iso3").value.to_dict()
for s in c["data"]["series"]:
    iso = s["iso3"]; m_ = re.search(r"rank (\d+) of (\d+)", s["name"])
    R.rank("s4-labour-rca-lpi legend", f"{iso} LPI 2018 rank", int(m_.group(1)), int(m_.group(2)), *rank_of(l18, iso), FLP)
    R.num("s4-labour-rca-lpi note", f"{iso} LPI 2018 rank equals official", int(m_.group(1)), off18.get(iso), "data/raw/lpi/LP.LPI.OVRL.RK")
for iso, rr in [("SEN", 28), ("CIV", 2), ("GHA", 13), ("MLI", 10)]:
    R.rank("s4-labour-rca-lpi note / s4.md", f"{iso} LPI 2018 SSA rank", rr, 39, *rank_of(l18, iso, universe=SSA), FLP)
for iso, rr in [("GHA", 97), ("MLI", 88), ("BGD", 88), ("VNM", 43)]:
    R.rank("s4-labour-rca-lpi note / s4.md", f"{iso} LPI 2023 rank", rr, 139, *rank_of(l23, iso), FLP)
R.add("s4-labour-rca-lpi note / s4.md", "Senegal not in LPI 2023", "absent", str("SEN" not in l23), FLP, "match" if "SEN" not in l23 else "MISMATCH")
# notes repeated across s3/s4 charts: 2024 BACI world exports vs WDI WTO-based world merchandise exports
txw = W("TX.VAL.MRCH.CD.WT")
R.num("s3/s4 notes ('world exports 7.0% below WDI's WTO-based total')", "BACI world exports 2024 vs WDI TX.VAL.MRCH.CD.WT (WLD), % below", 7.0, (1 - Wt.loc[2024] * 1000 / txw.loc["WLD", 2024]) * 100, FB + " + " + fp("TX.VAL.MRCH.CD.WT"))
pw_codes = set(pwt.countrycode)
R.add("s4 data note / s4-capital-per-worker note", "PWT covers MSR and TWN, which are not WB economies", "MSR, TWN", f"MSR {'MSR' in pw_codes and 'MSR' not in ECON}, TWN {'TWN' in pw_codes and 'TWN' not in ECON}", FP,
      "match" if ("MSR" in pw_codes and "MSR" not in ECON and "TWN" in pw_codes and "TWN" not in ECON) else "MISMATCH")
non_wb_23 = sorted(set(p23[p23[["emp", "cn", "cgdpo"]].notna().all(axis=1)].index) - ECON)
R.add("s4 data note", "PWT 2023 economies with data that are not WB economies (left out of N)", "MSR, TWN", ",".join(non_wb_23), FP, "match" if non_wb_23 == ["MSR", "TWN"] else "MISMATCH")
R.save()
