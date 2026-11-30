"""T5.1 r4: probe the 3 small gravity differences (CI band, predicted values, full-model ratios)."""
import sys, runpy, io, contextlib
sys.path.insert(0, "reviews/wave5/scratch")
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    g = runpy.run_path("reviews/wave5/scratch/r4_v_gravity.py")
import numpy as np, math
L = g["L"]; d = g["d"]; sm = g["sm"]; cols_full = g["cols_full"]
by = L.chart("gravity-distance-elasticity-by-year")["data"]["series"]
hi_s = dict(zip(by[2]["x"], by[2]["y"]))
for y in range(2003, 2025):
    dy = d[(d.year == y) & (d.exports > 0)]
    m1 = sm.OLS(np.log(dy.exports), sm.add_constant(dy[["lgdp", "ldist"]])).fit(cov_type="HC1")
    ci = m1.conf_int().loc["ldist"]
    if abs(hi_s[y] - ci[1]) > 0.0004:
        print("CI hi", y, hi_s[y], round(ci[1], 6), "coef", round(m1.params["ldist"], 6), "se", round(m1.bse["ldist"], 6))
d24 = g["d24"]
pv = L.chart("gravity-predicted-vs-observed")["data"]["series"][0]
rows = []
for px, lab in zip(pv["x"], pv["label"]):
    mine = math.exp(d24.set_index("imp_iso").lpred[lab]) / 1000
    rows.append((abs(px - mine) / mine, lab, px, mine))
rows.sort(reverse=True)
print("predicted: largest rel diffs", [(round(a, 5), l, p, round(m, 6)) for a, l, p, m in rows[:6]])
print("predicted: n with rel diff > 0.0005:", sum(1 for r in rows if r[0] > 0.0005), "of", len(rows))
# is the gap a constant factor?
ratios = [p / m for _, _, p, m in rows]
print("shown/mine ratio: min", min(ratios), "max", max(ratios), "median", float(np.median(ratios)))
rs = L.chart("gravity-partner-residuals")["data"]["series"]
rf = g["rf"]
print("full ratios rel diffs:", sorted([(round(abs(v - rf[i]) / rf[i], 5), i, v, round(rf[i], 4)) for i, v in zip(rs[1]["x"], rs[1]["y"])], reverse=True)[:5])
