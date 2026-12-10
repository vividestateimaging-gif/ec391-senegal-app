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

    # 5. Ranks re-derived with independent code (count of strictly better values plus one = rank method min). The world
    # group is the one the rank notes state: World Bank economies = regions.csv rows with a World Bank region, aggregates
    # excluded, with the IMF's own codes for Kosovo (UVK) and West Bank and Gaza (WBG) mapped to the World Bank's (XKX, PSE).
    # Before fix round 1 both this check and common.py used every is_aggregate == 0 row as it was, which lost those two
    # economies and counted Taiwan (number-verifier finding M3).
    imf = rd("t18_imf_datamapper_checks.csv")
    reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
    code_map = {"UVK": "XKX", "WBG": "PSE"}
    not_agg = reg["is_aggregate"].astype(str) == "0"
    has_region = reg["region"].astype(str).str.strip() != ""
    econ = set(reg.loc[not_agg & has_region, "iso3"])
    no_region = set(reg.loc[not_agg & ~has_region, "iso3"])
    ssa = set(reg.loc[not_agg & (reg["region_code"] == "SSF"), "iso3"])

    def ranked_values(ind: str, year: int) -> pd.Series:
        d = imf[(imf["indicator"] == ind) & (imf["year"] == year)].dropna(subset=["value"]).copy()
        d["iso3"] = d["iso3"].replace(code_map)
        if d["iso3"].duplicated().any():
            raise ValueError(f"{ind} {year}: duplicate codes after the IMF to World Bank code map")
        return d[d["iso3"].isin(econ)].set_index("iso3")["value"].astype(float)

    def rank(ind: str, year: int, higher_better: bool) -> tuple[int, int, int, int]:
        v = ranked_values(ind, year)
        sen = v["SEN"]
        better = (v > sen) if higher_better else (v < sen)
        vs = v[v.index.isin(ssa)]
        better_s = (vs > sen) if higher_better else (vs < sen)
        return int(better.sum()) + 1, len(v), int(better_s.sum()) + 1, len(vs)

    for label, ind, year, hb, got in (("debt 2025 (1 = lowest)", "GGXWDG_NGDP", 2025, False, ex["rank_debt"]),
                                      ("debt 2023 (1 = lowest)", "GGXWDG_NGDP", 2023, False, ex["rank_debt_pre"]),
                                      ("current account 2025 (1 = highest)", "BCA_NGDPD", 2025, True, ex["rank_ca"]),
                                      ("current account 2023 (1 = highest)", "BCA_NGDPD", 2023, True, ex["rank_ca_pre"]),
                                      ("growth 2025 (1 = fastest)", "NGDP_RPCH", 2025, True, gr["rank_growth"]),
                                      ("inflation 2025 (1 = lowest)", "PCPIPCH", 2025, False, peg["rank_infl"]),
                                      ("inflation 2024 (1 = lowest)", "PCPIPCH", 2024, False, peg["rank_infl_prev"])):
        g, gn, r, rn = rank(ind, year, hb)
        check(f"rank {label} = {g} of {gn} global, {r} of {rn} SSA",
              (g, gn, r, rn) == (got["global"], got["global_n"], got["regional"], got["regional_n"]),
              f"facts {got['global']} of {got['global_n']}, {got['regional']} of {got['regional_n']}")
    check("debt rank in chart = facts", chart("s9-debt")["rank"]["global"] == ex["rank_debt"]["global"])
    grp = set(ranked_values("GGXWDG_NGDP", 2025).index)
    check("world rank group counts Kosovo (XKX) and West Bank and Gaza (PSE) and leaves out every regions.csv row without a World Bank region",
          {"XKX", "PSE"} <= grp and not (grp & no_region), f"left out: {sorted(no_region & set(imf['iso3'].replace(code_map)))}")
    raw_debt = json.loads((ROOT / "data" / "raw" / "imf" / "datamapper" / "imf_datamapper_GGXWDG_NGDP.json").read_text(encoding="utf-8"))
    raw_codes = set(raw_debt["values"]["GGXWDG_NGDP"]) if "values" in raw_debt else set()
    check("the raw IMF debt file carries the IMF codes UVK and WBG (so the map is needed) and no XKX or PSE",
          {"UVK", "WBG"} <= raw_codes and not ({"XKX", "PSE"} & raw_codes), f"{len(raw_codes)} codes")
    for cid in ("s9-current-account", "s9-debt", "s9-growth-split", "s9-inflation-gap"):
        rk = chart(cid)["rank"]
        check(f"{cid} rank text in note and takeaway matches its rank field",
              f"{rk['global']} of {rk['global_n']} worldwide" in chart(cid)["note"] and f"{rk['global']} of {rk['global_n']} worldwide" in chart(cid)["takeaway"])

    # 5b. GDP-basis footnote (number-verifier section 3 item 1): the fiscal chart carries the same footnote as debt and the
    # current account, and the IMF 2019 revenue plan is quoted with its qualifiers from the checked paragraph 35 quote.
    fn = chart("s9-fiscal-balance")["note"]
    check("s9-fiscal-balance carries the GDP-basis footnote (same wording as s9-debt)",
          "Other pages on this site divide by World Bank WDI GDP. This chart is an exception" in fn and "on its own GDP" in fn)
    # The two tables that repeat IMF and World Bank ratios carry the same footnote (final recheck: the watch table was the one
    # section 9 chart without it), and the watch takeaway dates its debt reading.
    for cid in ("s9-ghana-before-after", "s9-what-to-watch"):
        wn = chart(cid)["note"]
        check(f"{cid} carries the GDP-basis footnote (same wording as s9-debt) for the IMF and World Bank ratios it repeats",
              "Other pages on this site divide by World Bank WDI GDP. This chart is an exception" in wn and "on its own GDP" in wn)
    check("s9-what-to-watch takeaway gives the year next to its debt reading",
          re.search(r"debt near \d+% of GDP in 2025", chart("s9-what-to-watch")["takeaway"]) is not None)
    tlq = rd("s9_case_timeline.csv").set_index("event_id")   # section 7 below reloads the same file for its own checks
    p35 = str(tlq.loc["imf_2019_revenue_peak_2030", "quote"])
    mp = re.search(r"around (\d+(?:\.\d+)?) percent of GDP at peak production in (\d{4})", p35)
    ma = re.search(r"average about (\d+(?:\.\d+)?) percent of GDP per year over a (\d+)-year period", p35)
    ft = chart("s9-fiscal-balance")["takeaway"]
    watch_rows = " ".join(cell for row in chart("s9-what-to-watch")["data"]["rows"] for cell in row if isinstance(cell, str))
    tk_text = (HERE / "takeaways.md").read_text(encoding="utf-8")
    page_text = (ROOT / "content" / "s9.md").read_text(encoding="utf-8")
    check("IMF 2019 revenue plan: peak, peak year, 25-year average and horizon from the checked paragraph 35 quote are in the fiscal note, takeaway, watch table, takeaways.md and the page",
          mp is not None and ma is not None and all(all(x in t for x in (f"{mp.group(1)}%", mp.group(2), f"{ma.group(1)}%", ma.group(2)))
                                                    for t in (fn, ft, watch_rows, tk_text, page_text)),
          f"{mp.groups() if mp else None} {ma.groups() if ma else None}")
    row_q = str(tlq.loc["imf_2019_revenue_projection", "quote"])
    first_cells = re.findall(r"(\d+(?:\.\d+)?)%", row_q)
    check("IMF 2019 revenue plan: the Table 3 cells (0.5, 0.9, 1.6) are in the fiscal note and the page",
          len(first_cells) == 3 and all(f"{v}%" in fn and f"{v}%" in page_text for v in first_cells), ", ".join(first_cells))
    check("no s9 text presents the Table 3 range as a yearly figure or calls the spending effect small by design",
          not any(s in fn + ft + watch_rows + tk_text + page_text for s in ("0.5 to 1.6% of GDP a year", "small by design")))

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
    check("17 section 9 chart files (14 plus the three Ghana comparison charts)", len(files) == 17, str(len(files)))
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
    # Row X2 is answered under the rubric row's own title, not its id (Gate 2, D11). The title is read from the checklist.
    rub = (ROOT / "RUBRIC-CHECKLIST.md").read_text(encoding="utf-8")
    mx2 = re.search(r"^\| X2 \| ([^|]+?) \|", rub, flags=re.M)
    x2_title = mx2.group(1).strip() if mx2 else None
    check("takeaways.md answers 9.1, 9.2 and X2 (X2 under its title, not its id)",
          bool(x2_title) and all(h in tk for h in ("## 9.1", "## 9.2", f"## {x2_title}")) and "## X2" not in tk, str(x2_title))

    # 8a. No internal id in s9 reader-facing text (F-20261118-4). Own pattern, independent of common.py's guard.
    page = (ROOT / "content" / "s9.md").read_text(encoding="utf-8")
    ids = re.compile(r"\b(?:G\d\.\d+|T\d\.\d+[a-z]?|D-ANSD|D\d{1,2}|X\d+|F-\d{8}-\d+|Wave \d+|Gate \d+)\b")

    def strings(obj):
        if isinstance(obj, dict):
            for k, v in obj.items():
                if k not in ("pending_clearance", "rubric_rows", "url", "script"):
                    yield from strings(v)
        elif isinstance(obj, list):
            for v in obj:
                yield from strings(v)
        elif isinstance(obj, str):
            yield obj

    id_hits = sorted({f"{p.stem}: {m}" for p in files for s in strings(json.loads(p.read_text(encoding="utf-8")))
                      for m in ids.findall(s)})
    id_hits += sorted({f"takeaways.md: {m}" for m in ids.findall(tk)}) + sorted({f"content/s9.md: {m}" for m in ids.findall(page)})
    check("no internal id (G1.x, T1.x, D-numbers, X-ids, Wave N, Gate N ...) in s9 charts, takeaways.md or content/s9.md",
          not id_hits, ", ".join(id_hits))

    # 8a2. Owners and partners (F-20261118-4). BCEAO's 2024 report names the Sangomar partners, so no s9 text may say that no
    # approved source names them, and the page must name the same firms as the checked quote.
    tlq = tl.set_index("event_id")
    partners_quote = str(tlq.loc["partners_2024_sangomar", "quote"]) if "partners_2024_sangomar" in tlq.index else ""
    firms = re.search(r"les partenaires (.+?) totalisent", partners_quote)
    firm_names = [x.strip() for x in re.split(r",| et ", firms.group(1))] if firms else []
    tl_note = chart("s9-timeline")["note"]
    check("page names the Sangomar partners exactly as BCEAO's checked quote does",
          len(firm_names) == 3 and all(n in page for n in firm_names), ", ".join(firm_names))
    check("no s9 text says no approved source gives the operators' names",
          not any(s in page + tl_note + tk for s in ("operators' names", "operator names")))
    owners_ok = all(e in tlq.index and str(tlq.loc[e, "check"]) == "quote present in raw file"
                    for e in ("owners_2019_sangomar", "owners_2019_gta", "partners_2024_sangomar"))
    check("owner and partner rows are in the timeline file with checked quotes", owners_ok)

    # 8a3. ANSD December totals (Gate 2, D6): the chart note and the page name the posting the clean file keeps as main value.
    two = a[(a["series"] == "exports_total") & (a["measure"] == "value") & (a["version_note"].fillna("") != "")]
    posted = sorted(set(two["posted_month"].astype(str)))
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    posted_label = f"{months[int(posted[0][5:7]) - 1]} {posted[0][:4]}" if len(posted) == 1 else None
    ramp_note = chart("s9-monthly-ramp")["note"]
    check("the posting used for ANSD's two-version month is named in s9-monthly-ramp, takeaways.md and content/s9.md",
          bool(posted_label) and all(f"posted in {posted_label}" in t for t in (ramp_note, tk, page)), str(posted_label))
    check("content/s9.md no longer calls the GDP basis or the ANSD version open",
          not any(s in page for s in ("listed for the group's review", "still under review", "## X2")))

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

    # 8c. The BCEAO March 2026 LNG statement (Cayden's decision 3): its row is in the timeline file with a checked quote, and the
    # monthly ramp chart carries the paragraph and page so the page sentence can cite that chart.
    tlq2 = tl.set_index("event_id")
    # pdf_page is read as a float because other rows leave it blank, so compare it as a number, not as the string "44"
    lng_row = tlq2.loc["lng_shipments_2025_bceao"] if "lng_shipments_2025_bceao" in tlq2.index else None
    check("timeline file has BCEAO's March 2026 LNG shipment row with a checked quote on PDF page 44",
          lng_row is not None and str(lng_row["check"]) == "quote present in raw file" and float(lng_row["pdf_page"]) == 44,
          "no row" if lng_row is None else f"check={lng_row['check']!s}, pdf_page={lng_row['pdf_page']!s}")
    ramp_text = json.dumps(chart("s9-monthly-ramp"), ensure_ascii=False)
    check("s9-monthly-ramp names BCEAO's March 2026 report, paragraph 112, PDF page 44, and quotes it",
          "paragraph 112" in ramp_text and "PDF page 44" in ramp_text and "expéditions de gaz naturel liquéfié" in ramp_text)
    check("content/s9.md credits BCEAO's March 2026 report with the first LNG shipments, next to ANSD",
          "March 2026" in page and "paragraph 112" in page and "ANSD" in page)

    # 10. Ghana comparison (Cayden's decision 6), re-derived without common.py. Ghana's first full year of oil is the year the
    # World Bank names (timeline row, quote checked) and the first year WDI oil rents exceed 1% of GDP, and the BACI fuel share
    # in that year re-derives from the world HS2 table.
    gh = facts("ghana")
    check("Ghana's first full year of oil = the World Bank's year in the timeline file",
          str(tlq2.loc["ghana_oil_start_2011", "date"]) == str(gh["gha_full"]) and str(tlq2.loc["ghana_oil_start_2011", "check"]) == "quote present in raw file")
    rents = wdi[(wdi["indicator"] == "NY.GDP.PETR.RT.ZS") & (wdi["iso3"] == "GHA")].dropna(subset=["value"])
    first_rents = int(rents[rents["value"].astype(float) > 1.0]["year"].min())
    check("Ghana's first full year of oil = first year WDI oil rents exceed 1% of GDP", first_rents == gh["gha_full"], str(first_rents))
    hs2 = pd.read_parquet(CLEAN / "trade_world_hs2.parquet", columns=["year", "exporter_iso3", "hs2", "export_value_kusd", "is_world_total"])
    g11 = hs2[(hs2["exporter_iso3"] == "GHA") & (hs2["year"] == gh["gha_full"]) & (~hs2["is_world_total"].astype(bool))]
    share11 = float(g11.loc[g11["hs2"] == "27", "export_value_kusd"].sum() / g11["export_value_kusd"].sum() * 100)
    ghana_line = series("s9-ghana-oil-exports", "Ghana (BACI)")
    check("s9-ghana-oil-exports: Ghana's fuel share at year 0 = BACI world table", close(ghana_line["y"][ghana_line["x"].index(0)], share11, 0.01), f"{share11:.2f}")
    sen_line = next(s for s in chart("s9-ghana-oil-exports")["data"]["series"] if s["iso3"] == "SEN")
    e25f = ct[(ct["flow"] == "export") & (ct["partner"] == "World") & (ct["year"] == 2025)].set_index("cmd_code")["value_usd"]
    check("s9-ghana-oil-exports: Senegal's year 0 = chapter 27 share in Senegal's own 2025 report",
          close(sen_line["y"][sen_line["x"].index(0)], e25f["27"] / e25f["TOTAL"] * 100, 0.01))
    reer_g = next(s for s in chart("s9-ghana-real-rate")["data"]["series"] if s["iso3"] == "GHA" and "real" in s["name"])
    check("s9-ghana-real-rate: Ghana's real rate = 100 at year 0 (rebased)", close(reer_g["y"][reer_g["x"].index(0)], 100.0, 0.001))
    rev11 = float(imf[(imf["indicator"] == "GGRXG_GDP") & (imf["iso3"] == "GHA") & (imf["year"] == gh["gha_full"])]["value"].iloc[0])
    tbl = chart("s9-ghana-before-after")["data"]
    rev_row = next(r for r in tbl["rows"] if r[0].startswith("Government revenue"))
    check("s9-ghana-before-after: Ghana's first-full-year revenue cell = IMF file", close(float(rev_row[2]), rev11, 0.05), f"{rev11}")
    check("Ghana charts carry iso3 GHA and SEN series and rubric rows X2 and 9.2",
          all({s["iso3"] for s in chart(cid)["data"]["series"]} == {"GHA", "SEN"} for cid in ("s9-ghana-oil-exports", "s9-ghana-real-rate"))
          and all(set(chart(cid)["rubric_rows"]) == {"X2", "9.2"} for cid in ("s9-ghana-oil-exports", "s9-ghana-real-rate", "s9-ghana-before-after")))
    check("takeaways.md and content/s9.md carry the Ghana comparison", "Ghana" in tk and "s9-ghana-before-after" in page and "s9-ghana-oil-exports" in page)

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
