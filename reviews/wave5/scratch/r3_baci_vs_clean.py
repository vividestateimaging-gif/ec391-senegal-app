"""Raw -> clean check for the BACI-derived clean files, using our own aggregates of the raw zip."""
import sys, os, zipfile
sys.path.insert(0, os.path.dirname(__file__))
from r3_lib import *

Z = zipfile.ZipFile(os.path.join(ROOT, "reviews/wave5/scratch/r3_baci/r3_baci_agg.zip"))
def rz(n, **kw):
    return pd.read_csv(Z.open(n), **kw)

R = Results("baci_clean")
cnt = rz("counts.csv")
R.num("data/clean BACI", "Total raw data rows 2002-2024 (manifest 'rows')", 229376229, int(cnt.rows.sum()), "BACI zip")

def cmp(where, a, b, keys, va, vb, tol=0.002):
    m = a.merge(b, on=keys, how="outer", indicator=True)
    only_a = int((m._merge == "left_only").sum())
    only_b = int((m._merge == "right_only").sum())
    both = m[m._merge == "both"]
    diff = (both[va] - both[vb]).abs()
    nbad = int((diff > tol + 1e-9 * both[vb].abs()).sum())
    ok = only_a == 0 and only_b == 0 and nbad == 0
    R.add(where, f"rows clean={len(a)} ours={len(b)}", f"only in clean {only_a}", f"only in ours {only_b}; value diffs {nbad}; max abs diff {diff.max():.6f}",
          "BACI zip", "match" if ok else "MISMATCH", points=len(both))

w2 = rz("w2.csv")
c2 = pd.read_parquet(os.path.join(ROOT, "data/clean/trade_world_hs2.parquet"))
c2n = c2[~c2.is_world_total].copy()
c2n["hs2"] = c2n.hs2.astype(int)
cmp("trade_world_hs2.parquet (exporter x HS2 x year)", c2n[["year", "exporter_code", "hs2", "export_value_kusd", "n_lines"]],
    w2.rename(columns={"i": "exporter_code"}), ["year", "exporter_code", "hs2"], "export_value_kusd", "v")
wt = w2.groupby(["year", "hs2"]).v.sum().reset_index()
c2t = pd.read_csv(os.path.join(ROOT, "data/clean/trade_world_hs2_world_totals.csv"))
cmp("trade_world_hs2_world_totals.csv", c2t, wt, ["year", "hs2"], "export_value_kusd", "v", tol=0.01)
c2w = c2[c2.is_world_total].copy(); c2w["hs2"] = c2w.hs2.astype(int)
cmp("trade_world_hs2.parquet world-total rows", c2w[["year", "hs2", "export_value_kusd"]], wt, ["year", "hs2"], "export_value_kusd", "v", tol=0.01)

w4 = rz("w4tot.csv")
c4t = pd.read_csv(os.path.join(ROOT, "data/clean/trade_world_hs4_world_totals.csv"))
cmp("trade_world_hs4_world_totals.csv", c4t[["year", "hs4", "export_value_kusd"]], w4, ["year", "hs4"], "export_value_kusd", "v", tol=0.01)

p4 = rz("peer_hs4.csv")
c4 = pd.read_parquet(os.path.join(ROOT, "data/clean/trade_world_hs4.parquet"))
c4n = c4[~c4.is_world_total].copy(); c4n["hs4"] = c4n.hs4.astype(int)
R.add("trade_world_hs4.parquet", "exporters covered", "", ",".join(sorted(c4n.exporter_iso3.unique()))[:200], "", "info")
sub = c4n[c4n.exporter_code.isin([384, 288, 466, 686])][["year", "exporter_code", "hs4", "export_value_kusd"]]
cmp("trade_world_hs4.parquet (SEN, CIV, GHA, MLI x HS4)", sub, p4.rename(columns={"i": "exporter_code"}), ["year", "exporter_code", "hs4"], "export_value_kusd", "v")

bil = rz("bil.csv")
cb = pd.read_parquet(os.path.join(ROOT, "data/clean/trade_bilateral_totals.parquet"))
cmp("trade_bilateral_totals.parquet", cb[["year", "exporter_code", "importer_code", "value_kusd"]], bil.rename(columns={"i": "exporter_code", "j": "importer_code"}),
    ["year", "exporter_code", "importer_code"], "value_kusd", "v")

sen = rz("sen_rows.csv")
ex = sen[sen.i == 686].assign(flow="export", partner_code=lambda d: d.j)
im = sen[sen.j == 686].assign(flow="import", partner_code=lambda d: d.i)
s = pd.concat([ex, im])
s["hs6"] = s.k.astype(int)
cs = pd.read_parquet(os.path.join(ROOT, "data/clean/trade_sen_hs6.parquet"))
cs["hs6"] = cs.hs6.astype(int)
cmp("trade_sen_hs6.parquet value", cs[["year", "flow", "partner_code", "hs6", "value_kusd"]], s[["year", "flow", "partner_code", "hs6", "v"]],
    ["year", "flow", "partner_code", "hs6"], "value_kusd", "v")
qq = s[["year", "flow", "partner_code", "hs6", "q"]].copy(); qq["q"] = qq.q.fillna(-1)
cq = cs[["year", "flow", "partner_code", "hs6", "quantity_tonnes"]].copy(); cq["quantity_tonnes"] = cq.quantity_tonnes.fillna(-1)
cmp("trade_sen_hs6.parquet quantity (NA as -1)", cq, qq, ["year", "flow", "partner_code", "hs6"], "quantity_tonnes", "q")

# peers totals and partner-year
codes = rz("country_codes.csv", keep_default_na=False)
pt = pd.read_csv(os.path.join(ROOT, "data/clean/trade_peers_totals.csv"))
ex_tot = bil.groupby(["year", "i"]).v.sum().reset_index().rename(columns={"i": "country_code", "v": "ex"})
im_tot = bil.groupby(["year", "j"]).v.sum().reset_index().rename(columns={"j": "country_code", "v": "im"})
tot = ex_tot.merge(im_tot, on=["year", "country_code"], how="outer")
cmp("trade_peers_totals.csv exports", pt[["year", "country_code", "exports_kusd"]].dropna(), tot[["year", "country_code", "ex"]].dropna(), ["year", "country_code"], "exports_kusd", "ex", tol=0.01)
cmp("trade_peers_totals.csv imports", pt[["year", "country_code", "imports_kusd"]].dropna(), tot[["year", "country_code", "im"]].dropna(), ["year", "country_code"], "imports_kusd", "im", tol=0.01)
sp = pd.read_csv(os.path.join(ROOT, "data/clean/trade_sen_partner_year.csv"))
e = ex.groupby(["year", "partner_code"]).v.sum().rename("e")
i_ = im.groupby(["year", "partner_code"]).v.sum().rename("m")
ours = pd.concat([e, i_], axis=1).fillna(0).reset_index()
cmp("trade_sen_partner_year.csv exports", sp[["year", "partner_code", "exports_kusd"]], ours[["year", "partner_code", "e"]], ["year", "partner_code"], "exports_kusd", "e", tol=0.01)
cmp("trade_sen_partner_year.csv imports", sp[["year", "partner_code", "imports_kusd"]], ours[["year", "partner_code", "m"]], ["year", "partner_code"], "imports_kusd", "m", tol=0.01)
R.save()
