"""Independent re-check of section 9 headline numbers, straight from data/clean/, without common.py.

Re-derives each number a second way (own loaders, own rank code, T1.8's and D-ANSD's independent files) and compares
with charts/s9-*.json and analysis/s9/facts/*.json. Also checks text rules, sources against data/MANIFEST.csv, iso3 on
every series and the manifest's line endings. Prints PASS/FAIL per check. Exit code 1 if any check fails.
Run: .venv/bin/python analysis/s9/check_numbers.py
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CLEAN = ROOT / "data" / "clean"
CHARTS = ROOT / "charts"
FACTS = HERE / "facts"
fails = 0


def check(label: str, ok: bool, detail: str = "") -> None:
    global fails
    print(("PASS " if ok else "FAIL ") + label + (f"  [{detail}]" if detail else ""))
    if not ok:
        fails += 1


def close(a, b, tol=0.05) -> bool:
    return a is not None and b is not None and abs(float(a) - float(b)) <= tol


def rd(name: str, **kw) -> pd.DataFrame:
    return pd.read_csv(CLEAN / name, keep_default_na=False, na_values=[""], **kw)


def facts(name: str) -> dict:
    return json.loads((FACTS / f"{name}.json").read_text(encoding="utf-8"))


def chart(cid: str) -> dict:
    return json.loads((CHARTS / f"{cid}.json").read_text(encoding="utf-8"))


def series(cid: str, name: str) -> dict:
    return next(s for s in chart(cid)["data"]["series"] if s["name"] == name)


def main() -> int:
    oil, mo, peg, gr, ex = (facts(n) for n in ("oil_arrival", "monthly", "peg", "growth", "external"))
    qm = rd("t18_case_study_quick_metrics.csv")

    def quick(metric: str, year: int) -> float:
        return float(qm[(qm["metric"] == metric) & (qm["year"] == year)]["value"].iloc[0])

    # 1. Comtrade 2025 crude plus gas share, re-derived and against T1.8's independent quick metric
    ct = rd("trade_sen_comtrade_preview.csv", dtype={"cmd_code": str})
    e25 = ct[(ct["flow"] == "export") & (ct["partner"] == "World") & (ct["year"] == 2025)].set_index("cmd_code")["value_usd"]
    share25 = (e25["2709"] + e25["2711"]) / e25["TOTAL"] * 100
    check("2025 crude+gas share of exports (Comtrade) = facts", close(share25, oil["comtrade"]["2025"]["crude_gas_pct"], 0.01), f"{share25:.3f}")
    check("2025 crude+gas share = T1.8 quick metric", close(share25, quick("crude_plus_gas_share_pct", 2025), 0.01))
    check("2025 total exports (Comtrade) = facts", close(e25["TOTAL"] / 1e9, oil["comtrade"]["2025"]["total_bn"], 0.001))
    mix = series("s9-export-mix", "Crude oil (HS 2709)")
    check("s9-export-mix 2025 crude bar = Comtrade 2709", close(mix["y"][-1], e25["2709"] / 1e9, 0.001))

    # 2. BACI 2024 crude from the fuels file against the parquet-based facts and the s3 chart's number
    fu = rd("trade_sen_fuels_hs27.csv", dtype={"hs_code": str})
    b24 = fu[(fu["source"].str.startswith("CEPII")) & (fu["year"] == 2024) & (fu["hs_code"] == "2709") & (fu["partner"] == "World")]["value_usd"].iloc[0] / 1e9
    check("BACI 2024 crude (fuels file) = facts (parquet)", close(b24, oil["baci"]["2024"]["crude_bn"], 0.001), f"{b24:.3f} bn")
    check("BACI 2024 crude bar in s9-export-mix", close(mix["y"][mix["x"].index("2024")], b24, 0.001))
    s3 = chart("s3-fuel-export-share")["takeaway"]
    check("s3-fuel-export-share quotes the same BACI 2024 crude (0.92 bn)", f"{b24:.2f}" in s3, f"{b24:.2f}")
    hs27_24 = fu[(fu["source"].str.startswith("CEPII")) & (fu["year"] == 2024) & (fu["hs_code"] == "27") & (fu["partner"] == "World")]["share_of_total_exports_pct"].iloc[0]
    check("BACI 2024 fuel share = T1.2's share column", close(hs27_24, oil["baci"]["2024"]["fuel_pct"], 0.05), f"{hs27_24}")

    # 3. ANSD annual sums against D-ANSD's independent cross-check file
    a = rd("ansd_bmsce_monthly.csv")
    cr25 = a[(a["series"] == "exports_crude_oil") & (a["measure"] == "value") & (a["year"] == 2025)]["value_std"].sum()
    check("ANSD 2025 crude value = facts", close(cr25, mo["years"]["2025"]["crude_bn"], 0.01), f"{cr25:.1f} bn FCFA")
    cc = rd("ansd_bmsce_annual_crosscheck.csv")
    row = cc[(cc["year"] == 2025) & (cc["ansd_item"] == "exports_crude_oil")]
    if len(row):
        check("ANSD 2025 crude = D-ANSD cross-check file", close(row["ansd_value_bn_fcfa"].iloc[0], cr25, 0.01))
    tot25 = a[(a["series"] == "exports_total") & (a["measure"] == "value") & (a["year"] == 2025)]["value_std"].sum()
    check("ANSD 2025 total exports = facts", close(tot25, mo["years"]["2025"]["exports_bn"], 0.01))
    lng_first = a[(a["series"] == "exports_lng") & (a["measure"] == "value") & (a["value_std"] > 0)]["period"].min()
    check("first LNG month = facts", lng_first == mo["lng_first_month"], lng_first)
    ramp = series("s9-monthly-ramp", "Crude oil")
    sep24 = a[(a["series"] == "exports_crude_oil") & (a["measure"] == "value") & (a["period"] == "2024-09")]["value_std"].iloc[0]
    check("s9-monthly-ramp Sep 2024 crude bar = ANSD", close(ramp["y"][ramp["x"].index("2024-09")], sep24, 0.001))

    # 4. Exchange rates and inflation against T1.8's independent computation
    check("REER change 2022-2025 = T1.8 quick metric", close(peg["changes"]["reer_pct"], quick("imf_REER_change_2022_2025_pct", 2025), 0.01))
    check("NEER change 2022-2025 = T1.8 quick metric", close(peg["changes"]["neer_pct"], quick("imf_NEER_change_2022_2025_pct", 2025), 0.01))
    check("bilateral RER 2025 = T1.8 quick metric", close(peg["bilateral"]["2025"], quick("bilateral_RER_vs_euro_area_2010eq100", 2025), 0.05))
    check("bilateral RER 2023 = T1.8 quick metric", close(peg["bilateral"]["2023"], quick("bilateral_RER_vs_euro_area_2010eq100", 2023), 0.05))
    check("inflation gap 2025 = T1.8 quick metric", close(peg["gap"]["2025"], quick("wdi_inflation_gap_SEN_minus_EMU", 2025), 0.01))
    # the cumulated Senegal CPI (from inflation rates) must match WDI's own CPI index, and the France line must re-derive
    wdi = rd("t18_wdi_casestudy_checks.csv")
    cpi = wdi[wdi["indicator"] == "FP.CPI.TOTL"].pivot(index="iso3", columns="year", values="value")
    sen_idx = cpi.loc["SEN", 2025] / cpi.loc["SEN", 2010] * 100
    check("cumulated Senegal CPI 2025 = WDI CPI index (within 1 point)", close(peg["cpi_sen"]["2025"], sen_idx, 1.0),
          f"cumulated {peg['cpi_sen']['2025']:.2f} vs index {sen_idx:.2f}")
    fra_based = cpi.loc["SEN", 2025] / cpi.loc["FRA", 2025] * 100
    check("bilateral RER vs France 2025 = facts", close(peg["bilateral_fra"]["2025"], fra_based, 0.01), f"{fra_based:.1f}")
    fra_series = series("s9-rer-under-peg", "Bilateral real rate vs France (check, WDI CPI indexes)")
    check("France line in chart = facts", close(fra_series["y"][-1], fra_based, 0.01))

    # 5. Ranks re-derived with independent code (count of strictly better values plus one = rank method min)
    imf = rd("t18_imf_datamapper_checks.csv")
    reg = rd("regions.csv")
    reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
    econ = set(reg.loc[reg["is_aggregate"].astype(str) == "0", "iso3"])
    ssa = set(reg.loc[(reg["is_aggregate"].astype(str) == "0") & (reg["region_code"] == "SSF"), "iso3"])

    def rank(ind: str, year: int, higher_better: bool) -> tuple[int, int, int, int]:
        d = imf[(imf["indicator"] == ind) & (imf["year"] == year)].dropna(subset=["value"])
        v = d[d["iso3"].isin(econ)].set_index("iso3")["value"].astype(float)
        sen = v["SEN"]
        better = (v > sen) if higher_better else (v < sen)
        vs = v[v.index.isin(ssa)]
        better_s = (vs > sen) if higher_better else (vs < sen)
        return int(better.sum()) + 1, len(v), int(better_s.sum()) + 1, len(vs)

    for label, ind, year, hb, got in (("debt 2025 (1 = lowest)", "GGXWDG_NGDP", 2025, False, ex["rank_debt"]),
                                      ("current account 2025 (1 = highest)", "BCA_NGDPD", 2025, True, ex["rank_ca"]),
                                      ("growth 2025 (1 = fastest)", "NGDP_RPCH", 2025, True, gr["rank_growth"]),
                                      ("inflation 2025 (1 = lowest)", "PCPIPCH", 2025, False, peg["rank_infl"])):
        g, gn, r, rn = rank(ind, year, hb)
        check(f"rank {label} = {g} of {gn} global, {r} of {rn} SSA",
              (g, gn, r, rn) == (got["global"], got["global_n"], got["regional"], got["regional_n"]),
              f"facts {got['global']} of {got['global_n']}, {got['regional']} of {got['regional_n']}")
    check("debt rank in chart = facts", chart("s9-debt")["rank"]["global"] == ex["rank_debt"]["global"])

    # 6. World Bank MPO and BCEAO values straight from their clean files
    mpo = rd("t16_sen_mpo_vintages.csv")
    g26 = float(mpo[(mpo["mpo_edition"] == "2026-04") & (mpo["variable"] == "real_gdp_growth_pct") & (mpo["year"] == 2026)]["value"].iloc[0])
    check("World Bank 2026 growth forecast = facts", close(g26, gr["wb_growth"]["2026"], 0.001), f"{g26}")
    ca25wb = float(mpo[(mpo["mpo_edition"] == "2026-04") & (mpo["variable"] == "current_account_pct_gdp") & (mpo["year"] == 2025)]["value"].iloc[0])
    check("World Bank 2025 current account = facts", close(ca25wb, ex["ca_wb"]["2025"], 0.001))
    bc = rd("policy_national_bceao.csv")
    ca24 = float(bc[(bc["table"] == "T1_current_account") & (bc["item"] == "current_account_pct_gdp") & (bc["year"] == "2024")]["value"].iloc[0])
    check("BCEAO 2024 current account = facts", close(ca24, ex["ca_bceao"]["2024"], 0.001), f"{ca24}")
    imf_ca25 = float(imf[(imf["indicator"] == "BCA_NGDPD") & (imf["iso3"] == "SEN") & (imf["year"] == 2025)]["value"].iloc[0])
    check("IMF 2025 current account = facts", close(imf_ca25, ex["ca"]["2025"], 0.001))
    nonoil25 = float(imf[(imf["indicator"] == "NGDPXO_RPCH") & (imf["iso3"] == "SEN") & (imf["year"] == 2025)]["value"].iloc[0])
    check("IMF 2025 non-oil growth = facts and = press release 2.2", close(nonoil25, gr["nonoil"]["2025"], 0.001) and round(nonoil25, 1) == 2.2)

    # 7. Dates: first oil and first gas from policy_case_facts (T1.5, verified quotes)
    cf = rd("policy_case_facts.csv").set_index("fact_id")
    check("first oil date = policy_case_facts", mo["first_oil"]["date"] == cf.loc["oil_first_oil_sangomar", "date_or_period"] == "2024-06-11")
    check("first GTA well date = policy_case_facts", mo["first_gas"]["date"] == cf.loc["gas_gta_first_well", "date_or_period"] == "2024-12-31")
    tl = rd("s9_case_timeline.csv")
    check("timeline clean file: every row checked", (tl["check"] == "quote present in raw file").all() and len(tl) >= 15, f"{len(tl)} rows")

    # 8. Chart hygiene: text rules, iso3, rubric rows, sources in the manifest, scripts exist
    man = pd.read_csv(ROOT / "data" / "MANIFEST.csv", dtype=str, keep_default_na=False)
    urls = set(man["url"]) | set(rd("policy_national_bceao.csv")["source_url"]) | set(rd("policy_case_facts.csv")["source_url"].dropna())
    files = sorted(CHARTS.glob("s9-*.json"))
    check("14 section 9 chart files", len(files) == 14, str(len(files)))
    bad_text, bad_iso, bad_rows, bad_src, bad_script = [], [], [], [], []
    for p in files:
        ch = json.loads(p.read_text(encoding="utf-8"))
        texts = [ch.get(k, "") for k in ("title", "subtitle", "note", "takeaway", "x_label", "y_label", "units")]
        if ch["type"] == "table":
            texts += [cell for row in ch["data"]["rows"] for cell in row if isinstance(cell, str)]
        else:
            texts += [s["name"] for s in ch["data"]["series"]]
            if any(not s.get("iso3") for s in ch["data"]["series"]):
                bad_iso.append(p.name)
        if any(("—" in t or "–" in t or ";" in t) for t in texts if t):
            bad_text.append(p.name)
        if not set(ch["rubric_rows"]) <= {"9.1", "9.2", "X2"}:
            bad_rows.append(p.name)
        if any(s["url"] not in urls for s in ch["sources"]):
            bad_src.append(p.name)
        if not (ROOT / ch["script"]).exists():
            bad_script.append(p.name)
    check("no em dash, en dash or semicolon in any s9 chart text", not bad_text, ", ".join(bad_text))
    check("iso3 on every series", not bad_iso, ", ".join(bad_iso))
    check("rubric rows within 9.1, 9.2, X2", not bad_rows, ", ".join(bad_rows))
    check("every source URL is in MANIFEST.csv or a clean file's source_url", not bad_src, ", ".join(bad_src))
    check("every chart script exists", not bad_script, ", ".join(bad_script))
    tk = (HERE / "takeaways.md").read_text(encoding="utf-8")
    check("takeaways.md has no em dash, en dash or semicolon", not any(ch_ in tk for ch_ in ("—", "–", ";")))
    check("takeaways.md answers 9.1, 9.2 and X2", all(h in tk for h in ("## 9.1", "## 9.2", "## X2")))

    # 8b. The end-2023 debt revision (IMF press release 25/282): both figures must be the ones in the checked quote, and the
    # text must credit the revision to the outside audit firm's reconciliation that followed the Court of Auditors' report,
    # never to "the 2025 audit" (T3.1 candidate 5, fixed in T3.3). Section 1 gives the Court's own 99.7% figure.
    rev = tl.set_index("event_id").loc["debt_revision_2023"]
    m = re.search(r"from (\d+(?:\.\d+)?) percent to (\d+(?:\.\d+)?) percent", str(rev["quote"]))
    dt, dn = chart("s9-debt")["takeaway"], chart("s9-debt")["note"]
    check("s9-debt takeaway and note carry both revision figures from the checked quote",
          m is not None and all(f"{v}%" in dt and f"{v}%" in dn for v in m.groups()), f"{m.groups() if m else None}")
    check("s9-debt and takeaways.md credit the revision to the audit firm's reconciliation after the Court of Auditors' report",
          all(s in dt and s in dn and s in tk for s in ("audit firm", "Court of Auditors")))
    check("no s9 text says 'the 2025 audit' or 'after an audit'",
          not any(s in dt + dn + tk for s in ("the 2025 audit", "after an audit", "audited")))

    # 9. Manifest: the new clean file row exists and CRLF endings survived the append
    raw = (ROOT / "data" / "MANIFEST.csv").read_bytes()
    lines = raw.split(b"\n")
    body = [l for l in lines if l]
    check("MANIFEST.csv row for s9_case_timeline.csv", any(l.startswith(b"data/clean/s9_case_timeline.csv,") for l in body))
    no_cr = sum(1 for l in body if not l.endswith(b"\r"))
    check("MANIFEST.csv keeps CRLF on every line", no_cr == 0, f"{no_cr} lines without CR")

    print(f"\n{fails} check(s) failed" if fails else "\nall checks passed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
