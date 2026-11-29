import sys, os, re, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(__file__))
exec(open(os.path.join(os.path.dirname(__file__), "r3_gravity.py")).read().split("# year by year")[0].replace("R.save()", ""))
c = chart("gravity-partner-residuals")
s0, s1 = c["data"]["series"][0], c["data"]["series"][1]
print("labels:", s0["x"][:20]); print("point_name:", s0.get("point_name"))
print("window exports:", s0.get("exports_musd_window"))
w = pos[pos.year.between(2020, 2024)].copy()
w["lp_sd"] = ols_sd.predict(w); w["lp_f"] = ols_f.predict(w); w["res_sd"] = w.lv - w.lp_sd; w["res_f"] = w.lv - w.lp_f
g = w.groupby("p").agg(v=("v", "sum"), n=("v", "size"), m_sd=("res_sd", "mean"), m_f=("res_f", "mean"))
g["exp_m_sd"] = np.exp(g.m_sd); g["exp_m_f"] = np.exp(g.m_f)
w["ratio_sd"] = np.exp(w.res_sd); w["ratio_f"] = np.exp(w.res_f)
g["mean_ratio_sd"] = w.groupby("p").ratio_sd.mean(); g["mean_ratio_f"] = w.groupby("p").ratio_f.mean()
# smearing-adjusted predictions
sm_sd = np.mean(np.exp(ols_sd.resid)); sm_f = np.mean(np.exp(ols_f.resid))
w["psd_s"] = np.exp(w.lp_sd) * sm_sd; w["pf_s"] = np.exp(w.lp_f) * sm_f
g["sum_ratio_sd_smear"] = w.groupby("p").v.sum() / w.groupby("p").psd_s.sum(); g["sum_ratio_f_smear"] = w.groupby("p").v.sum() / w.groupby("p").pf_s.sum()
for iso in ["AUS", "IND", "ARE", "MLI", "CHE", "CHN", "CIV", "BFA", "KOR"]:
    if iso in g.index:
        print(iso, g.loc[iso, ["n", "exp_m_sd", "mean_ratio_sd", "sum_ratio_sd_smear", "exp_m_f", "mean_ratio_f"]].round(3).to_dict())
shown = dict(zip(s0["x"], s0["y"])); print("shown sd:", shown); print("shown full:", dict(zip(s1["x"], s1["y"])))
# no-coordinate partners: exports by partner
ex_code = 686
flows = bil[bil.i == ex_code]
tot = flows[flows.year >= 2003].v.sum()
noc = flows[(flows.year >= 2003) & (~flows.ij.isin(list(COORD.keys())))].groupby("ij").v.sum().sort_values(ascending=False)
print("no-coordinate partners with exports:", len(noc[noc > 0]), (noc / tot * 100).round(4).to_dict())
