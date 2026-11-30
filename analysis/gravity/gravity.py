#!/usr/bin/env python3
"""T2.4 Gravity regression: do Senegal's exports follow gravity?

Builds a partner-by-year panel of Senegal's goods exports (CEPII BACI HS02 V202601,
2003 to 2024, mirror-reconciled FOB values in current US dollars), partner GDP
(World Bank WDI, current US$), the great-circle distance between Dakar and each
partner's capital (World Bank coordinates, the fallback under DECISIONS.md G1.8) and
dummies for a shared land border, France as the former colonial power, ECOWAS
membership and WAEMU membership (which is also the CFA franc common currency).

Follows Ramondo's Problem Set 1 Q2 template: OLS of log exports on log partner GDP,
log distance and the dummies, pooled 2003 to 2024 with year effects. Importer fixed
effects are NOT used because, with Senegal as the only exporter, they would absorb
distance and every other partner-level variable. PPML (Poisson pseudo maximum
likelihood) is the robustness check because it keeps partner-years with zero exports.

Inputs (data/clean/ and config/ only, plus the documented mapping in this folder):
  data/clean/trade_sen_partner_year.csv, trade_bilateral_totals.parquet, macro_gdp.csv,
  regions.csv, trade_partner_capitals.csv, policy_agreements_dyads_sen.csv,
  policy_agreements.csv (DESTA's ECOWAS withdrawal entry for Mauritania),
  config/peers.json, analysis/gravity/dummies.json, data/MANIFEST.csv (retrieved dates).
  The saved raw DESTA list of treaties is read only to check that the quoted withdrawal row matches.
Outputs:
  charts/gravity-*.json, analysis/gravity/results.json, analysis/gravity/results.md,
  analysis/gravity/gravity_panel.csv.
Run from the repo root:  .venv/bin/python analysis/gravity/gravity.py
"""
from __future__ import annotations

import json
import math
import pathlib
import sys

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
CONFIG = ROOT / "config"
CHARTS = ROOT / "charts"
HERE = pathlib.Path(__file__).resolve().parent
SCRIPT = "analysis/gravity/gravity.py"

Y0, Y1 = 2003, 2024          # BACI years for Senegal (DECISIONS.md G1.5)
LATEST = Y1                  # cross-section shown in the scatters
WINDOW = list(range(Y1 - 4, Y1 + 1))  # five-year window for the partner residual chart
EARTH_RADIUS_KM = 6371.0088  # IUGG mean Earth radius
FOCUS = "SEN"
PENDING = ["G1.8"]           # distances rest on the World Bank capital fallback
RUBRIC = ["3.7", "X1"]
N_RESID_PARTNERS = 20
# Method settings stated in the chart text. The text reads them from here so it cannot drift from the code (rule 1).
MIN_RESID_YEARS = 3          # partner residual chart: at least this many years of positive exports in the window
N_NEAR = 5                   # nearest partners named in the distance-scatter takeaway
N_TOP_MARKETS = 3            # largest markets named in the predicted-vs-observed takeaway
FAR_RATIO = 10               # "more than ten times above (below) its prediction"
STEP_PCT = 10                # plain-English step: a partner with 10% more GDP, or 10% farther away
STAR_LEVELS = ((0.01, "***"), (0.05, "**"), (0.1, "*"))  # significance stars, stated in the table note
CRUDE_HS4 = "2709"           # crude petroleum oils (HS 2002 heading), for the note on the latest year
BOP_GOODS = {"exports": "BX.GSR.MRCH.CD", "imports": "BM.GSR.MRCH.CD"}  # WDI balance-of-payments goods series
NUMBER_WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine",
                10: "ten"}


def word(n: int) -> str:
    """A count from the code written as a word when small ('five'), else digits."""
    return NUMBER_WORDS.get(int(n), str(int(n)))


def and_list(items) -> str:
    """'A', 'A and B', 'A, B and C'."""
    items = [str(i) for i in items]
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def plus_minus(pct: float) -> str:
    """'plus 6%' or 'minus 6%', whole percent."""
    return f"{'plus' if pct >= 0 else 'minus'} {abs(pct):.0f}%"

# --------------------------------------------------------------------------- sources
MANIFEST = pd.read_csv(ROOT / "data" / "MANIFEST.csv", dtype=str)


def retrieved_date(url: str) -> str:
    hits = MANIFEST.loc[MANIFEST["url"] == url, "retrieved"].dropna()
    if hits.empty:
        sys.exit(f"URL not in data/MANIFEST.csv, cannot cite it: {url}")
    return sorted(hits)[-1]


def source(name: str, url: str) -> dict:
    return {"name": name, "url": url, "retrieved": retrieved_date(url)}


D = json.loads((HERE / "dummies.json").read_text(encoding="utf-8"))
PEERS_CFG = json.loads((CONFIG / "peers.json").read_text(encoding="utf-8"))

SRC_BACI = source("CEPII BACI HS02 V202601 (Gaulier and Zignago 2010), Senegal goods exports by partner, FOB, thousand current US$",
                  "https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip")
SRC_GDP = source("World Bank WDI, NY.GDP.MKTP.CD, GDP (current US$)",
                 "https://api.worldbank.org/v2/en/indicator/NY.GDP.MKTP.CD?downloadformat=csv&source=2")
SRC_CAP = source("World Bank API country list (capital city, latitude, longitude), used for great-circle distances",
                 "https://api.worldbank.org/v2/country?format=json&per_page=400")
SRC_DUMMY = [source(s["name"], s["url"]) for block in ("border", "colony_france", "blocs") for s in D[block]["sources"]]
SOURCES_ALL = [SRC_BACI, SRC_GDP, SRC_CAP] + SRC_DUMMY
SOURCES_CORE = [SRC_BACI, SRC_GDP, SRC_CAP]

BENCH = D["class_benchmarks"]
BENCH_EST = {e["year"]: e for e in BENCH["ramondo_slide8"]["estimates"]}
assert len(BENCH_EST) == 2, "the slide-8 benchmark has one early and one late estimate"
BY0, BY1 = sorted(BENCH_EST)  # years of Ramondo's two world-sample estimates, read from dummies.json
B_Y0 = BENCH_EST[BY0]["distance_elasticity"]
B_Y1 = BENCH_EST[BY1]["distance_elasticity"]
B_FEYRER = BENCH["feyrer_slide27"]["distance_elasticity"]
# Date of the gravity lecture, from config/class_links.json (G1.11: Cayden can correct class dates there).
CLASS_LINKS = json.loads((CONFIG / "class_links.json").read_text(encoding="utf-8"))
LECTURE_DATES = sorted({x["lecture_date"] for x in CLASS_LINKS if str(x.get("section")) == "gravity"})
assert len(LECTURE_DATES) == 1, f"the gravity class links carry more than one lecture date: {LECTURE_DATES}"
_lec = pd.Timestamp(LECTURE_DATES[0])
LECTURE_TEXT = f"{_lec.strftime('%b')} {_lec.day} {_lec.year}"
BENCH_TEXT = (f"Class benchmarks: Ramondo's gravity deck (EC391, {LECTURE_TEXT}), slide 8, OLS on a world sample "
              f"with CEPII and UN Comtrade data, distance elasticity {B_Y0:.2f} in {BY0} and {B_Y1:.2f} in {BY1}. "
              f"Slide 27, Feyrer's Suez Canal study, sea-distance elasticity {B_FEYRER:.2f}.")

# --------------------------------------------------------------------------- data
caps = pd.read_csv(CLEAN / "trade_partner_capitals.csv", keep_default_na=False, dtype=str)
caps = caps[(caps["latitude"] != "") & (caps["longitude"] != "")].copy()
caps["lat"] = caps["latitude"].astype(float)
caps["lon"] = caps["longitude"].astype(float)
# BACI keeps historical codes (Belgium-Luxembourg to 1998, Fed. Rep. of Germany to 1990, Sudan to 2011) that share an
# ISO3 and a capital with the current country. Keep one row per ISO3 so the join cannot duplicate a partner's rows.
# (The first run of this script did duplicate Belgium, Germany and Sudan. Logged in reviews/ai-checks/T2.4.md.)
caps = caps.sort_values(["iso3", "is_sen_partner", "last_year"], ascending=[True, False, False])
COORDS = caps.drop_duplicates("iso3").set_index("iso3")[["lat", "lon", "capital", "baci_name", "coord_check",
                                                          "ne_capital_name", "ne_capital_lat", "ne_capital_lon",
                                                          "wb_vs_ne_capital_km"]]

regions = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False, dtype=str)
regions = regions[regions["is_aggregate"] == "0"]
SSA = set(regions.loc[regions["region_code"] == "SSF", "iso3"])
REGION_OF = regions.set_index("iso3")["region_code"].to_dict()

gdp = pd.read_csv(CLEAN / "macro_gdp.csv")
gdp = gdp[(gdp["indicator_code"] == "NY.GDP.MKTP.CD") & gdp["year"].between(Y0, Y1)].dropna(subset=["value"])
GDP = gdp.rename(columns={"value": "gdp_usd"})[["iso3", "year", "gdp_usd"]]

bil = pd.read_parquet(CLEAN / "trade_bilateral_totals.parquet",
                      columns=["year", "exporter_iso3", "importer_iso3", "importer_name", "value_kusd"])
bil = bil[bil["year"].between(Y0, Y1)].copy()
# Every country that appears as an importer in BACI in a given year is a potential partner that year.
UNIVERSE = (bil[["year", "importer_iso3", "importer_name"]]
            .drop_duplicates(["year", "importer_iso3"])
            .rename(columns={"importer_iso3": "partner_iso3", "importer_name": "partner_name"}))

sx = pd.read_csv(CLEAN / "trade_sen_partner_year.csv")
sx = sx[sx["year"].between(Y0, Y1) & (sx["exports_kusd"] > 0)][["year", "partner_iso3", "exports_kusd"]]
# Cross-check: the two BACI-derived files must agree on Senegal's exports.
chk = sx.merge(bil[bil["exporter_iso3"] == FOCUS], left_on=["year", "partner_iso3"],
               right_on=["year", "importer_iso3"], how="outer", indicator=True)
assert (chk["_merge"] == "both").all(), "trade_sen_partner_year.csv and trade_bilateral_totals.parquet disagree"
assert (chk["exports_kusd"] - chk["value_kusd"]).abs().max() < 1e-6

# Main product each partner buys, to label outliers: the HS2 chapter with the largest export share, named by the
# site's product sub-group (config/product_groups.csv). Same BACI source, Senegal's exports at HS6.
hs6 = pd.read_parquet(CLEAN / "trade_sen_hs6.parquet", columns=["year", "flow", "partner_iso3", "hs2", "hs4", "value_kusd"])
hs6 = hs6[(hs6["flow"] == "export") & hs6["year"].between(Y0, Y1)]
HS2_BY_PARTNER_YEAR = hs6.groupby(["year", "partner_iso3", "hs2"], as_index=False)["value_kusd"].sum()
SUBGROUP = pd.read_csv(CONFIG / "product_groups.csv", dtype=str).set_index("hs2")["sub_group"].to_dict()
_tot = HS2_BY_PARTNER_YEAR.groupby(["year", "partner_iso3"])["value_kusd"].sum().reset_index()
_chk = sx.merge(_tot, on=["year", "partner_iso3"], how="left")
assert ((_chk["exports_kusd"] - _chk["value_kusd"]).abs() < 1e-3).all(), "HS6 file does not add up to partner totals"
# Senegal's crude oil exports (HS 2709) by year, US$ million, for the note on the latest year. BACI records small crude
# exports in most earlier years, so the note says when they took off rather than calling the latest year the first.
CRUDE = (hs6[hs6["hs4"].astype(str) == CRUDE_HS4].groupby("year")["value_kusd"].sum()
         .reindex(range(Y0, Y1 + 1), fill_value=0.0) / 1000.0)
CRUDE_PRE = CRUDE.loc[Y0:Y1 - 1]
CRUDE_PRE_MAX = float(CRUDE_PRE.max())
CRUDE_LATEST = float(CRUDE.loc[Y1])
assert CRUDE_LATEST > CRUDE_PRE_MAX, "the note says crude oil exports took off in the latest year"


def main_product(partner: str, years) -> tuple[str, float]:
    """(label, share in percent) of the partner's largest HS2 chapter in Senegal's exports over the years given."""
    s = HS2_BY_PARTNER_YEAR[(HS2_BY_PARTNER_YEAR["partner_iso3"] == partner) & HS2_BY_PARTNER_YEAR["year"].isin(years)]
    tot = s["value_kusd"].sum()
    if tot <= 0:
        return "", float("nan")
    top = s.groupby("hs2")["value_kusd"].sum().sort_values(ascending=False)
    return f"HS {top.index[0]}, {SUBGROUP.get(top.index[0], '')}", float(100 * top.iloc[0] / tot)


# --------------------------------------------------------------------------- bloc membership (ECOWAS fix)
WAEMU_ALL = set(PEERS_CFG["bloc_facts"]["WAEMU"]["members"])
ECOWAS_NOW = set(PEERS_CFG["bloc_facts"]["ECOWAS"]["members"])
ECOWAS_EXITS = {iso: c["ecowas_exit"] for iso, c in PEERS_CFG["countries"].items() if c.get("ecowas_exit")}
for iso, date in ECOWAS_EXITS.items():
    assert int(date[:4]) > Y1, f"{iso} left ECOWAS inside the sample years, the dummy must vary by year"
ECOWAS_ALL = ECOWAS_NOW | set(ECOWAS_EXITS)  # membership during 2003 to 2024
WAEMU = WAEMU_ALL - {FOCUS}
ECOWAS = ECOWAS_ALL - {FOCUS}
BORDER = set(D["border"]["partners"])
COLONY = set(D["colony_france"]["partners"])
assert len(COLONY) == 1, "the text calls the colonial dummy a single-partner France effect"
# The exit date and the countries that left, from config/peers.json, for the dummy note.
EXIT_DATES = sorted(set(ECOWAS_EXITS.values()))
assert len(EXIT_DATES) == 1, f"the dummy note gives one ECOWAS exit date, found {EXIT_DATES}"
_exit = pd.Timestamp(EXIT_DATES[0])
EXIT_TEXT = f"{_exit.day} {_exit.strftime('%b')} {_exit.year}"
EXIT_NAMES = [PEERS_CFG["countries"][iso]["name"] for iso in sorted(ECOWAS_EXITS)]

dy = pd.read_csv(CLEAN / "policy_agreements_dyads_sen.csv", dtype=str)
desta_waemu = set(dy.loc[dy["base_treaty"] == "688", "partner_iso3"])
desta_ecowas = set(dy.loc[dy["base_treaty"] == "367", "partner_iso3"])
BLOC_CHECK = {
    "waemu_used": sorted(WAEMU),
    "ecowas_used": sorted(ECOWAS),
    "waemu_in_desta_not_used": sorted(desta_waemu - WAEMU),
    "waemu_used_not_in_desta": sorted(WAEMU - desta_waemu),
    "ecowas_in_desta_not_used": sorted(desta_ecowas - ECOWAS),
    "ecowas_used_not_in_desta": sorted(ECOWAS - desta_ecowas),
    "ecowas_exits_after_sample": ECOWAS_EXITS,
}
# The WTO's own list of ECOWAS members (Trade Policy Review of the WAEMU members, 2017, footnote 14, quoted in
# dummies.json) must equal the membership used for 2003 to 2024. Mauritania is the one partner DESTA's dyads file pairs
# with the ECOWAS treaty that the WTO list omits. DESTA's list of treaties records its withdrawal (entry 367_1), read
# below from data/clean/policy_agreements.csv, and the year must fall before the first sample year (DECISIONS.md G3.3).
WTO_ECOWAS = set(D["blocs"]["ecowas_members_wto_tpr_2017_fn14"])
assert WTO_ECOWAS == ECOWAS_ALL, f"ECOWAS membership used differs from the WTO list: {sorted(WTO_ECOWAS ^ ECOWAS_ALL)}"
NAME_OF = dy.drop_duplicates("partner_iso3").set_index("partner_iso3")["partner_name"].to_dict()


def country_name(iso: str) -> str:
    return NAME_OF.get(iso) or PEERS_CFG["countries"][iso]["name"]


DESTA_ONLY = BLOC_CHECK["ecowas_in_desta_not_used"]      # in DESTA's ECOWAS dyads but not in the WTO list
DESTA_MISSING = BLOC_CHECK["ecowas_used_not_in_desta"]   # in the WTO list but missing from DESTA's ECOWAS dyads
assert len(DESTA_ONLY) == 1 and len(DESTA_MISSING) == 1, "the dummy note names one partner on each side of the DESTA check"
DESTA_ONLY_NAME, DESTA_MISSING_NAME = country_name(DESTA_ONLY[0]), country_name(DESTA_MISSING[0])
_desta_years = sorted(dy.loc[dy["base_treaty"] == "367", "year_signed"].unique())
assert len(_desta_years) == 1, f"DESTA's ECOWAS dyads carry more than one signing year: {_desta_years}"
DESTA_ECOWAS_YEAR = _desta_years[0]

# DESTA's list of treaties (data/clean/policy_agreements.csv, cleaned from data/raw/desta/desta_list_of_treaties_02_03.csv)
# carries one ECOWAS withdrawal entry. Its year is read here, never typed, and the notes quote it with the entry number.
ag = pd.read_csv(CLEAN / "policy_agreements.csv", dtype=str, keep_default_na=False)
_wd = ag[(ag["base_treaty"] == "367") & (ag["entry_type"] == "withdrawal")]
assert len(_wd) == 1, f"DESTA's list of treaties carries {len(_wd)} ECOWAS withdrawal entries, the notes describe one"
_wd = _wd.iloc[0]
WITHDRAWAL = {"partner_iso3": DESTA_ONLY[0], "partner_name": DESTA_ONLY_NAME, "desta_number": _wd["desta_number"],
              "entry_name": _wd["agreement"], "year": int(_wd["year_signed"]), "base_treaty_signed": DESTA_ECOWAS_YEAR,
              "clean_file": "data/clean/policy_agreements.csv",
              "raw_file": "data/raw/desta/desta_list_of_treaties_02_03.csv"}
assert WITHDRAWAL["entry_name"].endswith(f"withdrawal {DESTA_ONLY_NAME}"), \
    f"the ECOWAS withdrawal entry is not {DESTA_ONLY_NAME}'s: {WITHDRAWAL['entry_name']}"
assert DESTA_ONLY[0] in _wd["members_iso3"].split(";"), "the withdrawal entry does not list the withdrawing partner"
assert WITHDRAWAL["year"] < Y0, \
    f"{DESTA_ONLY_NAME} withdrew in {WITHDRAWAL['year']}, inside or after the sample, so the ECOWAS dummy must vary by year"
# The quoted row in the saved raw list (latin-1, as the manifest notes). A quote check only, skipped if the file is absent.
_raw_list = ROOT / WITHDRAWAL["raw_file"]
if _raw_list.exists():
    _raw = pd.read_csv(_raw_list, dtype=str, keep_default_na=False, encoding="latin-1")
    _rr = _raw[_raw["number"] == WITHDRAWAL["desta_number"]]
    assert len(_rr) == 1 and _rr.iloc[0]["entry_type"] == "withdrawal" and int(_rr.iloc[0]["year"]) == WITHDRAWAL["year"] \
        and _rr.iloc[0]["name"] == WITHDRAWAL["entry_name"], "the clean withdrawal row does not match the saved DESTA list"
    WITHDRAWAL["raw_row_checked"] = True
else:
    WITHDRAWAL["raw_row_checked"] = False


# --------------------------------------------------------------------------- panel
def haversine_km(lat1, lon1, lat2, lon2):
    lat1, lon1, lat2, lon2 = map(np.radians, (lat1, lon1, lat2, lon2))
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = np.sin(dlat / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2) ** 2
    return 2 * EARTH_RADIUS_KM * np.arcsin(np.sqrt(a))


def build_panel(exporter: str) -> tuple[pd.DataFrame, dict]:
    """Partner x year grid for one exporter, exports filled with zero where BACI has no flow."""
    uni = UNIVERSE[UNIVERSE["partner_iso3"] != exporter]
    x = (bil[bil["exporter_iso3"] == exporter][["year", "importer_iso3", "value_kusd"]]
         .rename(columns={"importer_iso3": "partner_iso3", "value_kusd": "exports_kusd"}))
    p = uni.merge(x, on=["year", "partner_iso3"], how="left")
    p["exports_kusd"] = p["exports_kusd"].fillna(0.0)
    p = p.merge(GDP, left_on=["partner_iso3", "year"], right_on=["iso3", "year"], how="left").drop(columns="iso3")
    p = p.join(COORDS[["lat", "lon"]], on="partner_iso3")
    total_x = p["exports_kusd"].sum()
    drop_gdp = p["gdp_usd"].isna()
    drop_xy = p["lat"].isna()
    meta = {
        "exporter": exporter,
        "grid_partner_years": int(len(p)),
        "dropped_no_gdp_partner_years": int(drop_gdp.sum()),
        "dropped_no_gdp_export_share_pct": float(100 * p.loc[drop_gdp, "exports_kusd"].sum() / total_x),
        "dropped_no_coords_partner_years": int(drop_xy.sum()),
        "dropped_no_coords_export_share_pct": float(100 * p.loc[drop_xy, "exports_kusd"].sum() / total_x),
        "dropped_partners_no_coords": sorted(p.loc[drop_xy, "partner_iso3"].unique()),
        "dropped_partners_no_gdp": sorted(p.loc[drop_gdp, "partner_iso3"].unique()),
    }
    # The dropped partners that matter most for the exporter, by share of its exports (so the takeaways can name them).
    dr = p[drop_gdp | drop_xy]
    dr_share = (100 * dr.groupby("partner_iso3")["exports_kusd"].sum() / total_x).sort_values(ascending=False).head(5)
    dr_name = dr.sort_values("year").groupby("partner_iso3")["partner_name"].last()
    meta["dropped_partners_largest"] = [{"iso3": i, "name": str(dr_name[i]), "share_pct": float(v)} for i, v in dr_share.items()]
    p = p.dropna(subset=["gdp_usd", "lat", "lon"]).copy()
    assert not p.duplicated(["year", "partner_iso3"]).any(), f"duplicate partner-years in the {exporter} panel"
    meta["dropped_export_share_pct"] = float(100 * (1 - p["exports_kusd"].sum() / total_x))
    olat, olon = COORDS.loc[exporter, ["lat", "lon"]]
    p["dist_km"] = haversine_km(olat, olon, p["lat"].values, p["lon"].values)
    p["ln_gdp"] = np.log(p["gdp_usd"])
    p["ln_dist"] = np.log(p["dist_km"])
    p["x_musd"] = p["exports_kusd"] / 1000.0           # US$ million, for PPML and charts
    p["positive"] = (p["exports_kusd"] > 0).astype(int)
    meta.update({
        "partner_years": int(len(p)),
        "partners": int(p["partner_iso3"].nunique()),
        "years": f"{int(p['year'].min())}-{int(p['year'].max())}",
        "zero_partner_years": int((p["positive"] == 0).sum()),
        "zero_share_pct": float(100 * (p["positive"] == 0).mean()),
    })
    return p, meta


panel, META = build_panel(FOCUS)
panel["border"] = panel["partner_iso3"].isin(BORDER).astype(int)
panel["colony_fra"] = panel["partner_iso3"].isin(COLONY).astype(int)
panel["ecowas"] = panel["partner_iso3"].isin(ECOWAS).astype(int)
panel["waemu"] = panel["partner_iso3"].isin(WAEMU).astype(int)
panel["ssa"] = panel["partner_iso3"].isin(SSA).astype(int)
panel["region_code"] = panel["partner_iso3"].map(REGION_OF).fillna("")
for name, members in (("border", BORDER), ("colony_fra", COLONY), ("ecowas", ECOWAS), ("waemu", WAEMU)):
    missing = sorted(members - set(panel["partner_iso3"]))
    assert not missing, f"{name} partners missing from the panel: {missing}"
assert (panel.loc[panel["waemu"] == 1, "ecowas"] == 1).all(), "every WAEMU partner must also be ECOWAS"

pos = panel[panel["positive"] == 1].copy()
pos["ln_x"] = np.log(pos["exports_kusd"] * 1000.0)   # log of exports in US dollars

# --------------------------------------------------------------------------- models
F_CORE = "ln_gdp + ln_dist"
F_FULL = "ln_gdp + ln_dist + border + colony_fra + ecowas + waemu"
VARS = [
    ("ln_gdp", "log partner GDP (current US$)"),
    ("ln_dist", "log distance, Dakar to partner capital (km)"),
    ("border", f"Shares a land border with Senegal ({len(BORDER)} partners)"),
    ("colony_fra", f"France, former colonial power ({len(COLONY)} partner)"),
    ("ecowas", f"ECOWAS member ({len(ECOWAS)} partners in {Y0}-{Y1}, the {len(ECOWAS_ALL)} members minus Senegal)"),
    ("waemu", f"WAEMU member, also CFA franc common currency ({len(WAEMU)} partners)"),
]
DUMMIES = [v for v in F_FULL.split(" + ") if v not in F_CORE.split(" + ")]  # the dummies the full model adds


def groups_of(df: pd.DataFrame) -> np.ndarray:
    return pd.factorize(df["partner_iso3"])[0]


def fit_ols(df, rhs, year_fe=True, cov="cluster"):
    f = f"ln_x ~ {rhs}" + (" + C(year)" if year_fe else "")
    model = smf.ols(f, df)
    if cov == "cluster":
        return model.fit(cov_type="cluster", cov_kwds={"groups": groups_of(df)})
    return model.fit(cov_type="HC1")


def fit_ppml(df, rhs, cov="cluster"):
    f = f"x_musd ~ {rhs} + C(year)"
    model = smf.glm(f, df, family=sm.families.Poisson())
    if cov == "cluster":
        return model.fit(cov_type="cluster", cov_kwds={"groups": groups_of(df)})
    return model.fit(cov_type="HC1")


def stars(p: float) -> str:
    return next((s for level, s in STAR_LEVELS if p < level), "")


def p_from_z(res, k: str) -> float:
    """Two-sided p-value recomputed from coefficient / SE with the distribution statsmodels used (normal unless use_t)."""
    z = abs(float(res.params[k]) / float(res.bse[k]))
    if res.use_t:
        return float(2 * stats.t.sf(z, getattr(res, "df_resid_inference", res.df_resid)))
    return float(2 * stats.norm.sf(z))


def cov_settings(res) -> dict:
    """Covariance type and the small-sample settings behind the standard errors, for the rounding check in results.md."""
    kwds = {k: v for k, v in getattr(res, "cov_kwds", {}).items() if isinstance(v, (bool, int, float, str))}
    return {"cov_type": str(res.cov_type), "use_t": bool(res.use_t), **kwds}


def coef_table(res, res_hc1) -> dict:
    out = {}
    for k, _ in VARS:
        if k not in res.params.index:
            continue
        r, se_type = res, "clustered by partner"
        if k == "colony_fra":  # one partner = one cluster, the clustered SE is degenerate
            r, se_type = res_hc1, "HC1 robust (single-partner dummy)"
        b, se, p = float(r.params[k]), float(r.bse[k]), float(r.pvalues[k])
        p_check = p_from_z(r, k)  # the p-value the text quotes, recomputed from z, must be the same number
        assert abs(p - p_check) < 1e-9, f"{k}: statsmodels p {p} differs from the recomputed {p_check}"
        out[k] = {"coef": b, "se": se, "p": p, "z": b / se, "p_recomputed": p_check,
                  "ci_low": b - 1.96 * se, "ci_high": b + 1.96 * se, "se_type": se_type}
    return out


ols_core = fit_ols(pos, F_CORE)
ols_core_hc1 = fit_ols(pos, F_CORE, cov="HC1")
ols_full = fit_ols(pos, F_FULL)
ols_full_hc1 = fit_ols(pos, F_FULL, cov="HC1")
ppml_full = fit_ppml(panel, F_FULL)
ppml_full_hc1 = fit_ppml(panel, F_FULL, cov="HC1")
ppml_core = fit_ppml(panel, F_CORE)
ppml_core_hc1 = fit_ppml(panel, F_CORE, cov="HC1")
assert len(ols_full.fittedvalues) == len(pos) and len(ppml_full.fittedvalues) == len(panel)

pos["pred_core"] = ols_core.fittedvalues
pos["pred_full"] = ols_full.fittedvalues
pos["resid_core"] = pos["ln_x"] - pos["pred_core"]
pos["resid_full"] = pos["ln_x"] - pos["pred_full"]
panel["ppml_fit_musd"] = ppml_full.fittedvalues


def ppml_r2(res, y) -> float:
    return float(np.corrcoef(res.fittedvalues, y)[0, 1] ** 2)


MODELS = {
    "ols_core": {"label": "OLS, size and distance only", "estimator": "OLS on log exports, positive flows", "rhs": F_CORE,
                 "coef": coef_table(ols_core, ols_core_hc1), "nobs": int(ols_core.nobs), "r2": float(ols_core.rsquared),
                 "partners": int(pos["partner_iso3"].nunique())},
    "ols_full": {"label": "OLS, full (her template)", "estimator": "OLS on log exports, positive flows", "rhs": F_FULL,
                 "coef": coef_table(ols_full, ols_full_hc1), "nobs": int(ols_full.nobs), "r2": float(ols_full.rsquared),
                 "partners": int(pos["partner_iso3"].nunique())},
    "ppml_core": {"label": "PPML, size and distance only", "estimator": "Poisson pseudo-ML on exports in levels, zeros kept", "rhs": F_CORE,
                  "coef": coef_table(ppml_core, ppml_core_hc1), "nobs": int(ppml_core.nobs), "r2": ppml_r2(ppml_core, panel["x_musd"]),
                  "partners": int(panel["partner_iso3"].nunique())},
    "ppml_full": {"label": "PPML, full (keeps zeros)", "estimator": "Poisson pseudo-ML on exports in levels, zeros kept", "rhs": F_FULL,
                  "coef": coef_table(ppml_full, ppml_full_hc1), "nobs": int(ppml_full.nobs), "r2": ppml_r2(ppml_full, panel["x_musd"]),
                  "partners": int(panel["partner_iso3"].nunique())},
}

# Year-by-year cross sections (HC1 SEs, no clustering needed within a year)
YEARLY = []
for y in range(Y0, Y1 + 1):
    d = pos[pos["year"] == y]
    rc = fit_ols(d, F_CORE, year_fe=False, cov="HC1")
    rf = fit_ols(d, F_FULL, year_fe=False, cov="HC1")
    YEARLY.append({
        "year": y, "n": int(rc.nobs),
        "core_dist": float(rc.params["ln_dist"]), "core_dist_se": float(rc.bse["ln_dist"]),
        "core_gdp": float(rc.params["ln_gdp"]), "core_r2": float(rc.rsquared),
        "full_dist": float(rf.params["ln_dist"]), "full_dist_se": float(rf.bse["ln_dist"]),
        "full_gdp": float(rf.params["ln_gdp"]), "full_r2": float(rf.rsquared),
    })
YEARLY_DF = pd.DataFrame(YEARLY)

# Peers: the same core specification (comparable to the class slide) with each peer as exporter
PEER_LIST = [FOCUS] + list(PEERS_CFG["default_peers"])
PEERS = []
for e in PEER_LIST:
    pe, me = build_panel(e)
    pe = pe[pe["positive"] == 1].copy()
    pe["ln_x"] = np.log(pe["exports_kusd"] * 1000.0)
    r = fit_ols(pe, F_CORE)
    PEERS.append({
        "iso3": e, "name": "Senegal" if e == FOCUS else PEERS_CFG["countries"][e]["name"],
        "dist": float(r.params["ln_dist"]), "dist_se": float(r.bse["ln_dist"]),
        "gdp": float(r.params["ln_gdp"]), "gdp_se": float(r.bse["ln_gdp"]),
        "n": int(r.nobs), "r2": float(r.rsquared), "partners": int(pe["partner_iso3"].nunique()),
        "capital_point": str(COORDS.loc[e, "capital"]), "coord_check": str(COORDS.loc[e, "coord_check"]),
    })


# --------------------------------------------------------------------------- plain English
def pct_step(b: float) -> float:
    """Percent change in exports for a STEP_PCT percent higher regressor (log-log elasticity)."""
    return ((1 + STEP_PCT / 100) ** b - 1) * 100


def pct_double(b: float) -> float:
    return (2 ** b - 1) * 100


def ratio(b: float) -> float:
    return math.exp(b)


def sig_phrase(p: float) -> str:
    (clear1, _), (clear5, _), (border10, _) = STAR_LEVELS
    if p < clear1:
        return f"statistically clear (p below {clear1:g})"
    if p < clear5:
        return f"statistically clear (p below {clear5:g})"
    if p < border10:
        return f"borderline (p = {p:.2f})"
    return f"not distinguishable from zero (p = {p:.2f})"


def times_phrase(b: float) -> str:
    r = ratio(b)
    if r >= 1:
        return f"about {r:.1f} times"
    return f"about {(1 - r) * 100:.0f}% less than"


def plain(var: str, c: dict, coefs: dict) -> str:
    b, p = c["coef"], c["p"]
    if var == "ln_gdp":
        size = "almost one for one" if 0.8 <= b <= 1.2 else ("less than one for one" if b < 0.8 else "more than one for one")
        return (f"A partner with {STEP_PCT}% more GDP buys about {pct_step(b):.1f}% more from Senegal (elasticity {b:.2f}). "
                f"Exports scale {size} with partner size. Effect is {sig_phrase(p)}.")
    if var == "ln_dist":
        return (f"A partner {STEP_PCT}% farther from Dakar buys about {abs(pct_step(b)):.1f}% less (elasticity {b:.2f}). "
                f"Doubling the distance cuts exports by about {abs(pct_double(b)):.0f}%. Effect is {sig_phrase(p)}.")
    if var == "border":
        return (f"A land neighbour buys {times_phrase(b)} what its GDP, distance and bloc membership predict "
                f"(exp({b:.2f}) = {ratio(b):.2f}). Effect is {sig_phrase(p)}, with only {word(len(BORDER))} neighbours "
                f"behind it.")
    if var == "colony_fra":
        return (f"France buys {times_phrase(b)} what its size and distance predict (exp({b:.2f}) = {ratio(b):.2f}). "
                f"One partner carries this estimate, so it is really a France effect. Effect is {sig_phrase(p)}.")
    if var == "ecowas":
        return (f"An ECOWAS partner buys {times_phrase(b)} what its size and distance predict "
                f"(exp({b:.2f}) = {ratio(b):.2f}). Effect is {sig_phrase(p)}.")
    if var == "waemu":
        both = coefs["ecowas"]["coef"] + b
        return (f"A WAEMU partner, which also uses the CFA franc, buys {times_phrase(b)} more on top of the ECOWAS effect "
                f"(exp({b:.2f}) = {ratio(b):.2f}). ECOWAS plus WAEMU together: {ratio(both):.1f} times. "
                f"The extra WAEMU effect is {sig_phrase(p)}. Common currency and WAEMU membership are the same "
                f"partners, so this one number carries both.")
    return ""


for m in MODELS.values():
    for var, c in m["coef"].items():
        c["plain_english"] = plain(var, c, m["coef"])

# Arithmetic behind the percent effects and the p-values the text quotes, printed in results.md so a reader can
# re-derive them. The text uses the unrounded coefficients, so the same formula on the rounded ones can differ by 0.1.
PCT_ROWS = [{"model": key, "var": var, "coef": MODELS[key]["coef"][var]["coef"],
             "exact_pct": pct_step(MODELS[key]["coef"][var]["coef"]),
             "exact_pct_from_rounded_coef": pct_step(round(MODELS[key]["coef"][var]["coef"], 2)),
             "linear_approx_pct": MODELS[key]["coef"][var]["coef"] * STEP_PCT}
            for key in ("ols_core", "ols_full", "ppml_full") for var in ("ln_gdp", "ln_dist")]
COV_SETTINGS = {"ols_clustered": cov_settings(ols_full), "ols_hc1_france_row": cov_settings(ols_full_hc1),
                "ppml_clustered": cov_settings(ppml_full), "ppml_hc1_france_row": cov_settings(ppml_full_hc1)}


def benchmark_phrase(b: float) -> str:
    lo, hi = min(B_Y0, B_Y1), max(B_Y0, B_Y1)
    if b < lo:
        where = "steeper than both of Ramondo's world-sample estimates"
    elif b > hi:
        where = "flatter than both of Ramondo's world-sample estimates"
    else:
        where = "between Ramondo's two world-sample estimates"
    return (f"{where} ({B_Y0:.2f} for {BY0} and {B_Y1:.2f} for {BY1}, class slide 8) and about "
            f"{b / B_FEYRER:.1f} times Feyrer's Suez sea-distance estimate of {B_FEYRER:.2f} (slide 27)")


# --------------------------------------------------------------------------- helpers for charts
def rnd(x, nd=3):
    if x is None:
        return None
    x = float(x)
    return round(x, nd) if np.isfinite(x) else None


def fmt_coef(c: dict) -> str:
    """'coefficient (SE)' with significance stars, or with the p-value when the coefficient earns no star."""
    s = stars(c["p"])
    return f"{c['coef']:.2f} ({c['se']:.2f}){s}" if s else f"{c['coef']:.2f} ({c['se']:.2f}), p = {c['p']:.2f}"


def write_chart(cid: str, **fields) -> None:
    chart = {"id": cid, "section": "gravity"}
    chart.update(fields)
    chart.setdefault("rubric_rows", RUBRIC)
    chart["script"] = SCRIPT
    chart["pending_clearance"] = PENDING
    for key in ("note", "takeaway", "title", "subtitle"):
        if key in chart:
            assert ";" not in chart[key] and "—" not in chart[key], f"{cid}: no semicolons or em dashes in {key}"
    # Gate 3 (DECISIONS.md G3.18): footnotes stay under 1,500 characters and takeaways under 600.
    assert len(chart["note"]) < 1500, f"{cid}: the note has {len(chart['note'])} characters, keep it under 1,500"
    assert len(chart["takeaway"]) < 600, f"{cid}: the takeaway has {len(chart['takeaway'])} characters, keep it under 600"
    for s in chart["data"].get("series", []):
        # The app uses size and label on scatter charts only and warns about them elsewhere (app/src/lib/validate.ts).
        assert chart["type"] == "scatter" or not ({"size", "label"} & set(s)), f"{cid}: size and label are for scatter charts"
    (CHARTS / f"{cid}.json").write_text(json.dumps(chart, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote", f"charts/{cid}.json")


CHARTS.mkdir(exist_ok=True)
full = MODELS["ols_full"]["coef"]
core = MODELS["ols_core"]["coef"]
pp = MODELS["ppml_full"]["coef"]
ppc = MODELS["ppml_core"]["coef"]
n_pos, n_all = MODELS["ols_full"]["nobs"], MODELS["ppml_full"]["nobs"]

# --------------------------------------------------------------------------- data checks quoted in the notes
# BACI vs WDI for Senegal's goods trade (DECISIONS.md G1.5). trade_sen_baci_vs_wdi.csv holds two WDI series, the
# balance-of-payments goods series and the WTO-based merchandise series, and they give different gaps. The notes use
# the balance-of-payments one, as section 3 does, and name it. First confirm the file's columns are that series.
GAPF = pd.read_csv(CLEAN / "trade_sen_baci_vs_wdi.csv")
GAPF = GAPF[(GAPF["country_iso3"] == FOCUS) & GAPF["year"].between(Y0, Y1)].set_index("year")
_wdi = pd.read_csv(CLEAN / "macro_trade.csv", usecols=["iso3", "year", "indicator_code", "value"])
for _flow, _code in BOP_GOODS.items():
    _w = _wdi[(_wdi["iso3"] == FOCUS) & (_wdi["indicator_code"] == _code)].set_index("year")["value"]
    _j = pd.concat([_w, GAPF[f"wdi_bop_goods_{_flow}_usd"]], axis=1, join="inner").dropna()
    assert len(_j) and (_j.iloc[:, 0] - _j.iloc[:, 1]).abs().max() <= 1.0, f"the gap file's {_flow} column is not WDI {_code}"


def gap_summary(cols: tuple[str, str]) -> dict:
    """Years with both gaps, median export gap and range of the import gap, in percent (BACI / WDI minus 1)."""
    g = GAPF.dropna(subset=list(cols))
    return {"years": [int(g.index.min()), int(g.index.max())], "exports_median_pct": float(g[cols[0]].median()),
            "imports_min_pct": float(g[cols[1]].min()), "imports_max_pct": float(g[cols[1]].max())}


GAP = {"bop_goods": {**gap_summary(("gap_exports_vs_bop_pct", "gap_imports_vs_bop_pct")), "series": BOP_GOODS},
       "merchandise": gap_summary(("gap_exports_vs_wto_pct", "gap_imports_vs_wto_pct"))}
GB = GAP["bop_goods"]


def wb_vs_ne_km(iso: str) -> float:
    """Distance from the World Bank capital point to the Natural Earth capital the clean file pairs it with (a check only)."""
    r = COORDS.loc[iso]
    km = float(haversine_km(r["lat"], r["lon"], float(r["ne_capital_lat"]), float(r["ne_capital_lon"])))
    assert abs(km - float(r["wb_vs_ne_capital_km"])) < 0.5, f"{iso}: {km:.1f} km here, {r['wb_vs_ne_capital_km']} in the clean file"
    return km


# Coordinate caveats for two peers. Mali: both lists name Bamako, so the gap is a misplaced point. Cote d'Ivoire: the
# World Bank labels its point Yamoussoukro, but it sits a few km from Abidjan.
MLI_KM, CIV_KM = wb_vs_ne_km("MLI"), wb_vs_ne_km("CIV")
assert COORDS.loc["MLI", "capital"] == COORDS.loc["MLI", "ne_capital_name"], "Mali's caveat assumes one capital name"
assert COORDS.loc["CIV", "capital"] != COORDS.loc["CIV", "ne_capital_name"] and CIV_KM < 5, "Cote d'Ivoire's caveat changed"
MLI_AT = f"sits {MLI_KM:.0f} km from {COORDS.loc['MLI', 'ne_capital_name']}"
CIV_AT = f"is labelled {COORDS.loc['CIV', 'capital']} but sits at {COORDS.loc['CIV', 'ne_capital_name']}"
MAX_T = int(panel.groupby("partner_iso3").size().max())  # most years any partner appears, for the clustering note

# Gate 3 (DECISIONS.md G3.18) capped chart footnotes at 1,500 characters. The coefficients table carries the short notes
# below. The full versions (the _FULL strings) hold every fact the long footnote used to state and are written to
# results.md, and the page's "Data and limits" section and takeaways.md repeat them, so no fact is lost.
DATA_NOTE_FULL = (
    f"Sample: Senegal's goods exports to every country that appears as an importer in BACI, {Y0} to {Y1} "
    f"({META['partners']} partners, {META['partner_years']} partner-years, of which {META['zero_partner_years']} or "
    f"{META['zero_share_pct']:.0f}% record zero exports). OLS uses the {n_pos} positive flows, PPML uses all {n_all}. "
    f"Partners without World Bank coordinates or WDI GDP are dropped ({META['dropped_export_share_pct']:.2f}% of Senegal's "
    f"exports). Distance is the great-circle distance between Dakar and the partner capital from World Bank coordinates, "
    f"a fallback used pending the professor's approval of the CEPII Gravity dataset. Known coordinate issues: "
    f"Mali's World Bank point {MLI_AT}, and Cote d'Ivoire's point {CIV_AT}. "
    f"BACI values are mirror-reconciled from both partners' customs reports. Against WDI's balance-of-payments goods "
    f"series ({GB['series']['exports']} and {GB['series']['imports']}, {GB['years'][0]} to {GB['years'][1]}), they run "
    f"close for Senegal's exports (median gap {plus_minus(GB['exports_median_pct'])}), unlike imports, which are "
    f"{GB['imports_min_pct']:.0f}% to {GB['imports_max_pct']:.0f}% above WDI and are not used here. {Y0} is the first "
    f"complete BACI year for Senegal. {Y1} is the least complete BACI year and the year crude oil exports took off "
    f"(HS {CRUDE_HS4}, {CRUDE_LATEST:,.0f} million US$, against at most {CRUDE_PRE_MAX:.0f} million a year in "
    f"{Y0}-{Y1 - 1})."
)
DATA_NOTE = (
    f"Sample: Senegal's goods exports to every BACI importer, {Y0} to {Y1}: {META['partners']} partners, "
    f"{META['partner_years']} partner-years, {META['zero_partner_years']} ({META['zero_share_pct']:.0f}%) with zero exports. "
    f"Partners without World Bank coordinates or WDI GDP are dropped ({META['dropped_export_share_pct']:.2f}% of exports). "
    f"Distance: great-circle, Dakar to the partner capital (World Bank coordinates), a fallback until the professor clears "
    f"the CEPII Gravity dataset. BACI exports run close to WDI's balance-of-payments goods series (median gap "
    f"{plus_minus(GB['exports_median_pct'])}), while BACI imports are {GB['imports_min_pct']:.0f}% to "
    f"{GB['imports_max_pct']:.0f}% above it and are not used."
)
# Mauritania: DESTA's list of treaties records its ECOWAS withdrawal (WITHDRAWAL, read from the clean file above), so it is
# not an ECOWAS partner in the sample. Gate 3 wording (DECISIONS.md G3.3).
MRT_SENTENCE = (f"DESTA's list of treaties (entry {WITHDRAWAL['desta_number']}) records {WITHDRAWAL['partner_name']}'s ECOWAS "
                f"withdrawal in {WITHDRAWAL['year']}, so it is not an ECOWAS partner in our {Y0} to {Y1} sample.")
DUMMY_NOTE_FULL = (
    "Dummies: land border (Mauritania, Mali, Guinea, Guinea-Bissau, The Gambia, from the World Bank country overview and "
    "WTO TPR 2003), France as former colonial power (World Bank CPF FY20-24 and IEG 2006), ECOWAS and WAEMU membership "
    "from the WTO RTA database and BCEAO via config/peers.json, cross-checked with DESTA v2.3 and with the WTO's list of "
    f"the {len(ECOWAS_ALL)} ECOWAS members (WTO Trade Policy Review of the WAEMU members, 2017, footnote 14). ECOWAS "
    f"membership is as it stood in {Y0} to {Y1}: {and_list(EXIT_NAMES)} left only on {EXIT_TEXT}, {DESTA_MISSING_NAME} is a "
    f"member although DESTA omits it, and {DESTA_ONLY_NAME} is not an ECOWAS member in the WTO list although DESTA's dyads "
    f"pair it with the {DESTA_ECOWAS_YEAR} ECOWAS treaty and carry no withdrawal flag. {MRT_SENTENCE} "
    "Every WAEMU partner uses the CFA franc and no other partner does, so "
    "WAEMU membership and common currency are one dummy. A French-language dummy is not coded because no approved file "
    "carries official languages. It waits for the CEPII Gravity dataset, pending the professor's approval. Senegal's own "
    "GDP is absorbed by the year effects."
)
DUMMY_NOTE = (
    f"Dummies: land border, France as former colonial power, ECOWAS and WAEMU as they stood in {Y0} to {Y1} "
    f"({and_list(EXIT_NAMES)} left only on {EXIT_TEXT}). {MRT_SENTENCE} WAEMU membership and the CFA franc are one dummy. "
    "The French-language dummy is not coded."
)
SE_NOTE_FULL = (f"Standard errors in parentheses are clustered by partner (each partner appears up to {MAX_T} times). France is "
                "a single partner, so its row uses heteroskedasticity-robust (HC1) standard errors instead. "
                + ", ".join(f"{s} p below {level:g}" for level, s in STAR_LEVELS) + ". Cells without a star show the p-value.")
# The short version drops "cells without a star show the p-value" because those cells print "p = 0.14" themselves.
SE_NOTE = (f"Standard errors (in parentheses) are clustered by partner, up to {MAX_T} years each. France is one partner, so "
           "its row uses heteroskedasticity-robust (HC1) errors. "
           + ", ".join(f"{s} p below {level:g}" for level, s in STAR_LEVELS) + ".")
# The percent effects in the text use one exact formula for GDP and distance alike, on the unrounded coefficients.
_g, _d = full["ln_gdp"]["coef"], full["ln_dist"]["coef"]
PCT_NOTE = (f"Percent effects: {1 + STEP_PCT / 100:g} to the power of the unrounded coefficient, minus 1 "
            f"({_g:.4f} gives {pct_step(_g):.1f}%, {_d:.4f} gives {pct_step(_d):.1f}%).")
PCT_NOTE_FULL = (f"Percent effects for a {STEP_PCT}% step use the exact formula, {1 + STEP_PCT / 100:g} to the power of the "
                 f"unrounded coefficient minus 1, for GDP and distance alike: {_g:.4f} gives {pct_step(_g):.1f}% and {_d:.4f} gives "
                 f"{pct_step(_d):.1f}%.")
if f"{pct_step(round(_g, 2)):.1f}" != f"{pct_step(_g):.1f}":
    PCT_NOTE_FULL += (f" From the rounded {_g:.2f} the same formula gives {pct_step(round(_g, 2)):.1f}%, so the figure in the "
                      f"text comes from the unrounded coefficient.")
# Where the detail that left the footnote now lives: the dummy sources are in this chart's source list, the membership and
# coordinate checks in the page's Data and limits section, and the class benchmarks in this table's R squared row and
# takeaway and in the year-by-year and peer charts.
DETAIL_POINTER = "Sources are under the table. Membership checks and coordinate caveats: see Data and limits on this page."
# The sample and distance paragraph (DATA_NOTE) appears once, under the coefficients table. The other charts point to it.
CAVEAT_POINTER = "Sample and distance caveats: see the coefficients table."

# ---- Chart 1: coefficient table
rows = []
for var, label in VARS:
    rows.append([label,
                 fmt_coef(core[var]) if var in core else "",
                 fmt_coef(full[var]),
                 fmt_coef(pp[var]),
                 full[var]["plain_english"]])
rows += [
    ["Year effects", "yes", "yes", "yes", f"One dummy per year, {Y0} to {Y1}. They absorb Senegal's own GDP and world shocks."],
    ["Observations (partner-years)", str(MODELS["ols_core"]["nobs"]), str(MODELS["ols_full"]["nobs"]), str(MODELS["ppml_full"]["nobs"]),
     f"OLS drops the {META['zero_partner_years']} partner-years with zero exports because log(0) is undefined. PPML keeps them."],
    ["Partners", str(MODELS["ols_core"]["partners"]), str(MODELS["ols_full"]["partners"]), str(MODELS["ppml_full"]["partners"]), ""],
    ["R squared (PPML: squared correlation of fitted and actual exports)", f"{MODELS['ols_core']['r2']:.2f}", f"{MODELS['ols_full']['r2']:.2f}",
     f"{MODELS['ppml_full']['r2']:.2f}", f"Ramondo's world-sample OLS fits were {BENCH_EST[BY0]['r2']:.2f} ({BY0}) and {BENCH_EST[BY1]['r2']:.2f} ({BY1}), slide 8."],
]
dist_b = full["ln_dist"]["coef"]
takeaway_table = (
    f"Senegal's exports follow gravity: a partner with {STEP_PCT}% more GDP buys {pct_step(full['ln_gdp']['coef']):.1f}% more and a partner "
    f"{STEP_PCT}% farther away buys {abs(pct_step(dist_b)):.1f}% less (distance elasticity {dist_b:.2f} in the full OLS, "
    f"{pp['ln_dist']['coef']:.2f} in PPML, which keeps the zero flows and weights big flows more). "
    f"The OLS distance effect is {benchmark_phrase(dist_b)}, and sharing a border or WAEMU membership raises exports "
    f"several times over in both estimators ({ratio(full['border']['coef']):.0f} and {ratio(full['waemu']['coef']):.0f} times in OLS, "
    f"{ratio(pp['border']['coef']):.0f} and {ratio(pp['waemu']['coef']):.0f} times in PPML)."
)
write_chart(
    "gravity-coefficients",
    title=f"Gravity regression for Senegal's exports, {Y0}-{Y1}",
    subtitle="Dependent variable: Senegal's goods exports to each partner. Her Problem Set 1 Q2 template, pooled with year effects",
    type="table",
    units="elasticities for log variables, log points for dummies",
    data={"columns": ["Variable", "OLS, size and distance", "OLS, full (her template)", "PPML, full (keeps zeros)", "In plain English (full OLS)"],
          "rows": rows},
    sources=SOURCES_ALL,
    note=f"log(exports) = a + b1 log(GDP partner) + b2 log(distance) + c1 border + c2 France + c3 ECOWAS + c4 WAEMU + year effects. "
         f"No importer fixed effects (one exporter). {SE_NOTE} {PCT_NOTE} {DATA_NOTE} {DUMMY_NOTE} {DETAIL_POINTER}",
    takeaway=takeaway_table,
)

# ---- Chart 2: predicted vs observed (her method), latest year, pooled OLS full
d = pos[pos["year"] == LATEST].sort_values("x_musd", ascending=False)
pred_musd = np.exp(d["pred_full"]) / 1e6
obs_musd = d["x_musd"]
fit_r2_latest = float(np.corrcoef(d["pred_full"], d["ln_x"])[0, 1] ** 2)
lo, hi = float(min(pred_musd.min(), obs_musd.min())), float(max(pred_musd.max(), obs_musd.max()))
top3 = d.assign(ratio=np.exp(d["resid_full"])).nlargest(N_TOP_MARKETS, "x_musd")


def market_phrase(r) -> str:
    prod, share = main_product(r.partner_iso3, [LATEST])
    return f"{r.partner_name} at {r.ratio:.1f} times its prediction ({share:.0f}% of it {prod})"


far_above = int((d["resid_full"] > math.log(FAR_RATIO)).sum())
far_below = int((d["resid_full"] < -math.log(FAR_RATIO)).sum())
write_chart(
    "gravity-predicted-vs-observed",
    title=f"Predicted vs observed exports by partner, {LATEST}",
    subtitle="Prediction from the pooled full OLS. Points on the 45-degree line are exactly as gravity predicts",
    type="scatter",
    x_label="Predicted exports from the gravity model, US$ million (log scale)",
    y_label=f"Observed exports to partner, US$ million (log scale), {LATEST}",
    x_scale="log", y_scale="log",
    units="US$ million, current prices",
    data={"series": [
        {"name": f"Partners, {LATEST}", "iso3": FOCUS, "mode": "markers",
         "x": [rnd(v, 4) for v in pred_musd], "y": [rnd(v, 4) for v in obs_musd],
         "label": d["partner_iso3"].tolist(), "point_name": d["partner_name"].tolist(),
         "point_region": d["region_code"].tolist()},
        {"name": "45-degree line (observed = predicted)", "mode": "lines", "x": [rnd(lo, 4), rnd(hi, 4)], "y": [rnd(lo, 4), rnd(hi, 4)]},
    ]},
    sources=SOURCES_ALL,
    note=f"Her Problem Set 1 method plots predicted against observed trade. Our prediction uses partner GDP, distance, the {word(len(DUMMIES))} "
         f"dummies and the {LATEST} year effect from the pooled OLS (positive flows, {Y0}-{Y1}). The problem set swaps GDPs for "
         f"exporter and importer dummies at this step, which is not possible with one exporter. Squared correlation between "
         f"predicted and observed log exports in {LATEST}: {fit_r2_latest:.2f}. {CAVEAT_POINTER}",
    takeaway=(f"The gravity model explains {fit_r2_latest:.0%} of the variation in Senegal's log exports across {len(d)} partners in "
              f"{LATEST}, with {far_above} partners more than {word(FAR_RATIO)} times above their prediction and {far_below} more "
              f"than {word(FAR_RATIO)} times below. "
              f"The {word(N_TOP_MARKETS)} largest markets show how single commodities pull a few partners off the line: "
              + ", ".join(market_phrase(r) for r in top3.itertuples()) + "."),
)

# ---- Chart 3: exports vs distance, bubbles sized by GDP, latest year
biv = smf.ols("ln_x ~ ln_dist", d).fit(cov_type="HC1")
gmax = d["gdp_usd"].max()
size = 6 + 34 * np.sqrt(d["gdp_usd"] / gmax)
series = []
for flag, name in ((1, "Sub-Saharan Africa partners"), (0, "Other partners")):
    s = d[d["ssa"] == flag]
    series.append({"name": name, "iso3": FOCUS, "mode": "markers",
                   "x": [rnd(v, 1) for v in s["dist_km"]], "y": [rnd(v, 4) for v in s["x_musd"]],
                   "size": [rnd(v, 1) for v in size.loc[s.index]], "label": s["partner_iso3"].tolist(),
                   "point_name": s["partner_name"].tolist(), "gdp_usd_bn": [rnd(v / 1e9, 2) for v in s["gdp_usd"]]})
xs = np.array([d["dist_km"].min(), d["dist_km"].max()])
ys = np.exp(biv.params["Intercept"] + biv.params["ln_dist"] * np.log(xs)) / 1e6
series.append({"name": f"Fitted line, exports on distance only (slope {biv.params['ln_dist']:.2f})", "mode": "lines",
               "x": [rnd(v, 1) for v in xs], "y": [rnd(v, 4) for v in ys]})
near = d.nsmallest(N_NEAR, "dist_km")
ecow_x_share = float(100 * d.loc[d["ecowas"] == 1, "x_musd"].sum() / d["x_musd"].sum())
ecow_gdp_share = float(100 * d.loc[d["ecowas"] == 1, "gdp_usd"].sum() / d["gdp_usd"].sum())
write_chart(
    "gravity-distance-scatter",
    title=f"Senegal's exports fall with distance, {LATEST}",
    subtitle="Each bubble is a partner. Bubble area scales with partner GDP",
    type="scatter",
    x_label="Great-circle distance from Dakar to partner capital, km (log scale)",
    y_label=f"Senegal's exports to partner, US$ million (log scale), {LATEST}",
    x_scale="log", y_scale="log",
    units="US$ million, current prices, and km",
    data={"series": series},
    sources=SOURCES_CORE,
    note=f"Bubble size is proportional to the square root of partner GDP (current US$), so bubble area scales with GDP. The fitted line "
         f"is a simple regression of log exports on log distance for {LATEST} alone, without GDP or dummies, slope {biv.params['ln_dist']:.2f} "
         f"(HC1 standard error {biv.bse['ln_dist']:.2f}). The full model's distance elasticity, which holds GDP and the dummies fixed, "
         f"is {dist_b:.2f}. Sub-Saharan Africa follows the World Bank region list. {CAVEAT_POINTER}",
    takeaway=(f"Distance alone explains {biv.rsquared:.0%} of the spread in Senegal's {LATEST} exports across {len(d)} partners, and "
              f"the {word(N_NEAR)} nearest partners ({', '.join(near['partner_name'])}) are all West African. ECOWAS partners hold "
              f"{ecow_gdp_share:.1f}% of the GDP of Senegal's export markets but take {ecow_x_share:.0f}% of its exports, "
              f"which is gravity at work."),
)

# ---- Chart 4: distance elasticity by year vs class benchmarks
yd = YEARLY_DF
write_chart(
    "gravity-distance-elasticity-by-year",
    title="Distance elasticity of Senegal's exports, year by year, against the class benchmarks",
    subtitle="Cross-section OLS for each year. More negative means distance bites harder",
    type="line",
    x_label="Year",
    y_label="Coefficient on log distance (elasticity, unitless)",
    units="elasticity",
    data={"series": [
        {"name": "Senegal, size and distance only (comparable to class slide 8)", "iso3": FOCUS,
         "x": yd["year"].tolist(), "y": [rnd(v) for v in yd["core_dist"]]},
        {"name": "95% band, lower", "iso3": FOCUS, "x": yd["year"].tolist(), "y": [rnd(v) for v in yd["core_dist"] - 1.96 * yd["core_dist_se"]], "dash": "dot"},
        {"name": "95% band, upper", "iso3": FOCUS, "x": yd["year"].tolist(), "y": [rnd(v) for v in yd["core_dist"] + 1.96 * yd["core_dist_se"]], "dash": "dot"},
        {"name": "Senegal, full model (border, France, ECOWAS, WAEMU added)", "iso3": FOCUS,
         "x": yd["year"].tolist(), "y": [rnd(v) for v in yd["full_dist"]]},
        {"name": "Ramondo, world sample (class slide 8)", "x": [BY0, BY1], "y": [B_Y0, B_Y1], "mode": "markers+lines", "dash": "dash"},
        {"name": "Feyrer, Suez sea-distance estimate (class slide 27)", "x": [min(BY0, Y0), max(BY1, Y1)], "y": [B_FEYRER, B_FEYRER], "dash": "dash"},
    ]},
    sources=SOURCES_ALL,
    note=f"Each point is a separate OLS on that year's positive export flows, with HC1 standard errors. The core line uses log GDP and "
         f"log distance only, the same regressors as the class slide (which also has exporter GDP, absorbed here because Senegal is the "
         f"only exporter). Pooled {Y0}-{Y1} estimates with year effects: core {core['ln_dist']['coef']:.2f}, full {dist_b:.2f}, "
         f"PPML full {pp['ln_dist']['coef']:.2f}. {BENCH_TEXT} The class estimates are not our data and are shown only for comparison. "
         f"{CAVEAT_POINTER}",
    takeaway=(f"With size and distance only, Senegal's distance elasticity ranges from {yd['core_dist'].min():.2f} to "
              f"{yd['core_dist'].max():.2f} across years (pooled {core['ln_dist']['coef']:.2f}), which is "
              f"{benchmark_phrase(core['ln_dist']['coef'])}. Adding the border and bloc dummies moves the yearly average from "
              f"{yd['core_dist'].mean():.2f} to {yd['full_dist'].mean():.2f}, because part of what looks like distance is really "
              f"the West African neighbourhood."),
)

# ---- Chart 5: which partners buy more or less than gravity predicts (five-year window)
w = pos[pos["year"].isin(WINDOW)]
agg = (w.groupby(["partner_iso3", "partner_name"])
       .agg(x_musd=("x_musd", "sum"), resid_core=("resid_core", "mean"), resid_full=("resid_full", "mean"), years=("year", "count"))
       .reset_index())
agg = agg[agg["years"] >= MIN_RESID_YEARS].nlargest(N_RESID_PARTNERS, "x_musd").sort_values("resid_core", ascending=False)
agg["ratio_core"] = np.exp(agg["resid_core"])
agg["ratio_full"] = np.exp(agg["resid_full"])
agg["main_product"], agg["main_product_share_pct"] = zip(*[main_product(p_, WINDOW) for p_ in agg["partner_iso3"]])
over = agg.nlargest(3, "ratio_core")
neighbours = agg[agg["partner_iso3"].isin(BORDER | WAEMU | ECOWAS)].nlargest(3, "ratio_core")
write_chart(
    "gravity-partner-residuals",
    title=f"Who buys more than gravity predicts? Senegal's {N_RESID_PARTNERS} largest markets, {WINDOW[0]}-{WINDOW[-1]}",
    subtitle=f"Ratio of observed to predicted exports, averaged over {word(len(WINDOW))} years. 1 = exactly as predicted",
    type="bar",
    x_label="Partner (ISO3 code), ranked by the size-and-distance ratio",
    y_label="Observed / predicted exports (ratio, log scale)",
    y_scale="log",
    units="ratio",
    data={"series": [
        {"name": "Size and distance only", "iso3": FOCUS, "x": agg["partner_iso3"].tolist(), "y": [rnd(v) for v in agg["ratio_core"]],
         "point_name": agg["partner_name"].tolist(), "exports_musd_window": [rnd(v, 1) for v in agg["x_musd"]],
         "main_product": agg["main_product"].tolist(), "main_product_share_pct": [rnd(v, 1) for v in agg["main_product_share_pct"]]},
        {"name": "Full model (border, France, ECOWAS, WAEMU added)", "iso3": FOCUS, "x": agg["partner_iso3"].tolist(), "y": [rnd(v) for v in agg["ratio_full"]],
         "point_name": agg["partner_name"].tolist()},
    ]},
    sources=SOURCES_ALL,
    note=f"Ratio = exp(mean of log observed minus log predicted) over {WINDOW[0]}-{WINDOW[-1]}, from the pooled OLS models. Partners "
         f"ranked by total exports over the window, top {N_RESID_PARTNERS} shown, each with at least {word(MIN_RESID_YEARS)} years of positive exports. "
         f"The size-and-distance model has no dummies, so neighbours and bloc partners show up as large positive gaps. The full model "
         f"gives the border, France, ECOWAS and WAEMU dummies credit for part of those gaps. {CAVEAT_POINTER}",
    takeaway=(f"Relative to size and distance alone, the biggest gaps are "
              + ", ".join(f"{r.partner_name} ({r.ratio_core:.0f} times, {r.main_product_share_pct:.0f}% of it {r.main_product})"
                          for r in over.itertuples())
              + ", single commodities sold to a few distant buyers that no gravity variable captures. For the West African markets "
              "the border and bloc dummies close most of the gap: "
              + ", ".join(f"{r.partner_name} from {r.ratio_core:.1f} to {r.ratio_full:.1f} times" for r in neighbours.itertuples()) + "."),
)

# ---- Chart 6: distance elasticity, Senegal vs peers (core specification)
# Bar charts never draw the label field (the app warns about it, app/src/lib/validate.ts), so the 95% confidence interval of
# each exporter is stated in the note instead and kept in ci_low and ci_high.
peer_series = []
PEER_CI = {}
for pr in PEERS:
    lo_, hi_ = pr["dist"] - 1.96 * pr["dist_se"], pr["dist"] + 1.96 * pr["dist_se"]
    PEER_CI[pr["iso3"]] = (float(lo_), float(hi_))
    peer_series.append({"name": pr["name"], "iso3": pr["iso3"], "x": [pr["name"]], "y": [rnd(pr["dist"])],
                        "ci_low": [rnd(lo_)], "ci_high": [rnd(hi_)]})
peer_series.append({"name": f"Class benchmark, world sample {BY1} (slide 8)", "x": [f"World, {BY1} (class)"], "y": [B_Y1]})
sen_pr = next(p for p in PEERS if p["iso3"] == FOCUS)
others = [p for p in PEERS if p["iso3"] != FOCUS]
steeper = [p["name"] for p in others if p["dist"] < sen_pr["dist"]]
n_peers = word(len(PEERS))
if all(p["dist"] < B_Y1 for p in PEERS):
    bench_sentence = f"All {n_peers} are steeper than the class world-sample estimate of {B_Y1:.2f} for {BY1}"
elif all(p["dist"] > B_Y1 for p in PEERS):
    bench_sentence = f"All {n_peers} are flatter than the class world-sample estimate of {B_Y1:.2f} for {BY1}"
else:
    bench_sentence = f"They straddle the class world-sample estimate of {B_Y1:.2f} for {BY1}"
write_chart(
    "gravity-peer-distance-elasticity",
    title=f"How hard does distance bite? Senegal vs peers, {Y0}-{Y1}",
    subtitle="Coefficient on log distance from the same size-and-distance OLS run with each country as the exporter",
    type="bar",
    x_label="Exporter",
    y_label="Distance elasticity of exports (coefficient on log distance, unitless)",
    units="elasticity",
    peer_switcher=False,
    data={"series": peer_series},
    sources=SOURCES_CORE,
    note=f"Same specification for every exporter: log exports on log partner GDP and log distance from the exporter's capital, pooled "
         f"{Y0}-{Y1} with year effects, positive flows, standard errors clustered by partner. Partner universe is every BACI importer "
         f"with World Bank coordinates and WDI GDP. Coordinate caveats: "
         f"Cote d'Ivoire's World Bank point {CIV_AT}, and Mali's point {MLI_AT}. "
         f"These coordinates are a fallback pending the professor's approval of the CEPII Gravity dataset. {CAVEAT_POINTER} {BENCH_TEXT} "
         f"Each exporter's estimate, with its 95% confidence interval: " + " ".join(
             f"{p['name']}: {p['dist']:.2f} (SE {p['dist_se']:.2f}, 95% CI {PEER_CI[p['iso3']][0]:.2f} to {PEER_CI[p['iso3']][1]:.2f}), "
             f"GDP elasticity {p['gdp']:.2f}, R squared {p['r2']:.2f}, N {p['n']}." for p in PEERS),
    takeaway=(f"Senegal's distance elasticity of {sen_pr['dist']:.2f} compares with "
              + ", ".join(f"{p['name']} {p['dist']:.2f}" for p in others)
              + (f". Distance bites harder for {', '.join(steeper)} than for Senegal" if steeper else f". Distance bites hardest for Senegal among the {n_peers}")
              + f". {bench_sentence}, so for these West African exporters distance matters more than in the world average."),
)

# --------------------------------------------------------------------------- results files
RESULTS = {
    "task": "T2.4 gravity", "script": SCRIPT, "years": [Y0, Y1], "latest_cross_section": LATEST,
    "sample": META, "bloc_check": BLOC_CHECK,
    "models": MODELS, "yearly": YEARLY, "peers": PEERS,
    "latest_year_fit": {"year": LATEST, "r2_pred_vs_obs_full_ols": fit_r2_latest, "n_partners": int(len(d)),
                        "bivariate_distance_slope": float(biv.params["ln_dist"]), "bivariate_r2": float(biv.rsquared)},
    "benchmarks": {f"ramondo_{BY0}": B_Y0, f"ramondo_{BY1}": B_Y1, "feyrer": B_FEYRER, "source": BENCH["source"],
                   "lecture_date": LECTURE_DATES[0]},
    "benchmark_phrase_full_ols": benchmark_phrase(dist_b),
    "benchmark_phrase_core_ols": benchmark_phrase(core["ln_dist"]["coef"]),
    "data_checks": {
        "baci_vs_wdi_gap_pct": GAP,
        "crude_hs2709_musd": {"latest_year": Y1, "latest": CRUDE_LATEST, "earlier_years": [Y0, Y1 - 1],
                              "earlier_max": CRUDE_PRE_MAX, "earlier_max_year": int(CRUDE_PRE.idxmax()),
                              "earlier_years_with_exports": int((CRUDE_PRE > 0).sum())},
        "wb_point_vs_natural_earth_capital_km": {"MLI": MLI_KM, "CIV": CIV_KM},
        "max_years_per_partner": MAX_T,
        "ecowas_exit": {"date": EXIT_DATES[0], "countries": EXIT_NAMES},
        "ecowas_wto_tpr_2017_fn14_list_equals_membership_used": WTO_ECOWAS == ECOWAS_ALL,
        "ecowas_desta_differences": {"in_desta_not_in_wto_list": DESTA_ONLY, "in_wto_list_not_in_desta": DESTA_MISSING,
                                     "desta_treaty_year_signed": DESTA_ECOWAS_YEAR},
        "ecowas_withdrawal_desta_list_of_treaties": WITHDRAWAL,
        "chart_note_characters": {cid: len(json.loads((CHARTS / f"{cid}.json").read_text(encoding="utf-8"))["note"])
                                  for cid in sorted(p.stem for p in CHARTS.glob("gravity-*.json"))},
        "percent_effects_for_step": {"step_pct": STEP_PCT, "rows": PCT_ROWS},
        "covariance_settings": COV_SETTINGS,
    },
    "charts": sorted(p.name for p in CHARTS.glob("gravity-*.json")),
}


def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, (np.floating, float)):
        return rnd(o, 4)
    if isinstance(o, (np.integer,)):
        return int(o)
    return o


(HERE / "results.json").write_text(json.dumps(clean(RESULTS), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
panel_out = panel.drop(columns=["lat", "lon"]).merge(
    pos[["year", "partner_iso3", "ln_x", "pred_core", "pred_full", "resid_core", "resid_full"]],
    on=["year", "partner_iso3"], how="left")
panel_out.sort_values(["year", "partner_iso3"]).to_csv(HERE / "gravity_panel.csv", index=False, float_format="%.6g")

# Auto-generated summary the takeaways quote from
lines = [f"# Gravity results (auto-generated by {SCRIPT}, do not edit)", ""]
lines += [f"Sample: {META['partners']} partners, {META['partner_years']} partner-years {META['years']}, "
          f"{META['zero_partner_years']} zeros ({META['zero_share_pct']:.1f}%). Dropped {META['dropped_export_share_pct']:.3f}% of exports "
          f"(no coords: {META['dropped_partners_no_coords']}, no GDP: {META['dropped_partners_no_gdp']}). "
          "Largest dropped partners by share of Senegal's exports: "
          + ", ".join(f"{d['name']} ({d['iso3']}) {d['share_pct']:.2f}%" for d in META["dropped_partners_largest"]) + ".", ""]
lines += ["Bloc check vs DESTA: " + json.dumps(BLOC_CHECK), ""]
for key, m in MODELS.items():
    lines += [f"## {m['label']} ({key}): N = {m['nobs']}, partners = {m['partners']}, R2 = {m['r2']:.3f}", ""]
    for var, label in VARS:
        if var in m["coef"]:
            c = m["coef"][var]
            lines.append(f"- {label}: {c['coef']:.3f} (SE {c['se']:.3f}, p = {c['p']:.3f}, {c['se_type']}). {c['plain_english']}")
    lines.append("")
lines += ["## Year by year (core = GDP + distance, full = + dummies), HC1", ""]
lines.append(YEARLY_DF.round(3).to_string(index=False))
lines += ["", "## Peers, core specification", ""]
lines.append(pd.DataFrame(PEERS).round(3).to_string(index=False))
lines += ["", f"## Latest year {LATEST}: pred-vs-obs R2 {fit_r2_latest:.3f}, bivariate distance slope {biv.params['ln_dist']:.3f} (R2 {biv.rsquared:.3f})",
          "", f"Benchmark phrase (full OLS): {benchmark_phrase(dist_b)}", f"Benchmark phrase (core OLS): {benchmark_phrase(core['ln_dist']['coef'])}", ""]
lines += ["## Partner residual ratios (window)", "", agg.round(3).to_string(index=False), ""]
lines += [f"## Percent effects for a {STEP_PCT}% step (exact formula: {1 + STEP_PCT / 100:g} to the power of the coefficient, minus 1)", ""]
for r in PCT_ROWS:
    lines.append(f"- {r['model']} {r['var']}: coefficient {r['coef']:.4f}, exact {r['exact_pct']:.3f}% (shown {r['exact_pct']:.1f}%), "
                 f"same formula on the rounded {r['coef']:.2f}: {r['exact_pct_from_rounded_coef']:.3f}%, "
                 f"linear approximation {r['linear_approx_pct']:.3f}%.")
lines += ["", "## p-values quoted at two decimals (rounding check)", "",
          "Covariance settings read from the fitted results: " + json.dumps(COV_SETTINGS), ""]
for key in ("ols_full", "ppml_full"):
    for var, _ in VARS:
        c = MODELS[key]["coef"][var]
        lines.append(f"- {key} {var}: p = {c['p']:.4f} (z = {c['z']:.3f}, {c['se_type']}), recomputed from z: "
                     f"{c['p_recomputed']:.4f}, shown as {c['p']:.2f}.")
lines.append("")
GM = GAP["merchandise"]
lines += ["## Data checks quoted in the chart notes", "",
          f"- BACI vs WDI balance-of-payments goods ({GB['series']['exports']}, {GB['series']['imports']}), Senegal, "
          f"{GB['years'][0]}-{GB['years'][1]}: export gap median {GB['exports_median_pct']:.1f}%, import gap "
          f"{GB['imports_min_pct']:.1f}% to {GB['imports_max_pct']:.1f}%. These are the figures in the notes.",
          f"- BACI vs WDI merchandise (WTO-based), Senegal, {GM['years'][0]}-{GM['years'][1]}: export gap median "
          f"{GM['exports_median_pct']:.1f}%, import gap {GM['imports_min_pct']:.1f}% to {GM['imports_max_pct']:.1f}%. "
          f"Not in the notes, recorded to show the gap depends on the series.",
          f"- Crude oil (HS {CRUDE_HS4}) exports: {CRUDE_LATEST:,.1f} million US$ in {Y1}, at most {CRUDE_PRE_MAX:.1f} million "
          f"a year in {Y0}-{Y1 - 1} (peak {int(CRUDE_PRE.idxmax())}), with exports in {int((CRUDE_PRE > 0).sum())} of those "
          f"{len(CRUDE_PRE)} years.",
          f"- World Bank capital point vs the Natural Earth capital: Mali {MLI_KM:.1f} km, Cote d'Ivoire {CIV_KM:.1f} km.",
          f"- Most years any partner appears in the panel: {MAX_T}. Gravity lecture date (config/class_links.json): "
          f"{LECTURE_DATES[0]}. ECOWAS exit (config/peers.json): {and_list(EXIT_NAMES)}, {EXIT_DATES[0]}.",
          f"- ECOWAS withdrawal in DESTA's list of treaties ({WITHDRAWAL['clean_file']}, desta_number {WITHDRAWAL['desta_number']}): "
          f"'{WITHDRAWAL['entry_name']}', {WITHDRAWAL['year']}, partner {WITHDRAWAL['partner_iso3']}. Matches the saved raw row "
          f"in {WITHDRAWAL['raw_file']}: {WITHDRAWAL['raw_row_checked']}.",
          "- Chart note lengths (characters): " + ", ".join(f"{k} {v}" for k, v in RESULTS["data_checks"]["chart_note_characters"].items())
          + ".", ""]
lines += ["## Full footnote text (the coefficients table carries a short version since the Gate 3 cap of 1,500 characters)", "",
          f"- Standard errors: {SE_NOTE_FULL}", f"- Percent effects: {PCT_NOTE_FULL}", f"- {DATA_NOTE_FULL}", f"- {DUMMY_NOTE_FULL}",
          f"- {BENCH_TEXT}", ""]
(HERE / "results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
