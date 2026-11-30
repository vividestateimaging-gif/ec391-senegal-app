"""Section 6, rows 6.3 and 6.5: FDI by sector, and what foreign firms are looking for.

No source publishes Senegal's FDI stock by sector, inward or outward. The search covered BCEAO's balance of payments
reports for Senegal and for WAEMU, BCEAO's study of FDI in WAEMU, the OECD's FDI statistics by industry, the IMF's
direct investment positions and UNCTADstat (searched() lists them from data/MANIFEST.csv for the page). Two partial
answers exist, both from BCEAO:

- Senegal, flows (data/clean/fdi_sector_flows.csv): the latest year's FDI debt inflows (intercompany loans) split
  across eight sectors. BCEAO's text calls the six largest "net FDI flows", but with fishing and services, which only
  BCEAO's chart shows, they add up to the debt-instrument total, not to net FDI. So every share here is of debt
  inflows. The script stops if the sectors stop adding up to that total, or the total stops matching the debt line
  of BCEAO's annex (data/clean/fdi_components.csv).
- WAEMU, stock (data/clean/fdi_sector_stock.csv): the bloc's inward FDI stock by sector, in percent. A year whose rows
  are all flagged carry_over_suspected (the 2024 edition repeats end-2023) is left out, after checking that it really
  repeats the year before.

The motive table is our grouping of BCEAO's sector names, approved for the six names in BCEAO's text. Fishing and
services appear only in BCEAO's chart, so they are shown as not assigned to a motive until the grouping covers them.
The old data/clean/fdi_by_sector.csv (six sectors framed as net FDI) is no longer read.

Writes charts/s6-flows-by-sector.json, charts/s6-waemu-stock-by-sector.json, charts/s6-fdi-motives.json and
analysis/s6/facts/sectors.json.
Run: .venv/bin/python analysis/s6/sectors.py   (after instruments.py and sources.py)
"""
from __future__ import annotations

import re

import pandas as pd

import citations as ci
import common as c

SCRIPT = "analysis/s6/sectors.py"
FLOWS = "fdi_sector_flows.csv"
STOCK = "fdi_sector_stock.csv"
SEC_IND = "fdi_inflow_debt_instruments_by_sector"
TOT_IND = "fdi_inflow_debt_instruments_total"
WAEMU_SHARE_IND = "share_of_waemu_gross_fdi_inflows"
STOCK_SEC_IND = "fdi_inward_stock_share_by_sector"
STOCK_INS_IND = "fdi_inward_stock_share_by_instrument"
PICTURE = "read_from_picture"
CARRY = "carry_over_suspected"
COMPUTED = "computed"
WAEMU = "WAEMU"
EXTRACTIVE = "Extractive industries"
DEBT, EQUITY = "debt instruments", "equity"
SUM_TOL = 0.05      # billions of CFA francs or percentage points: BCEAO publishes one decimal

# Our grouping of BCEAO's sector names into the class motives (resource-, market- and efficiency-seeking FDI).
# The first six are the names in BCEAO's text, the grouping approved for the site. Fishing and services appear only
# in BCEAO's chart, so they stay "unassigned" until the grouping covers them.
MOTIVE = {
    "Hydrocarbons": "resource",
    "Mining": "resource",
    "Telecommunications services": "market",
    "Construction": "market",
    "Energy": "market",
    "Industry": "unclear",
    "Fishing": "unassigned",
    "Services": "unassigned",
}
MOTIVE_ORDER = ("resource", "market", "unclear", "unassigned")
SHORT = {"Telecommunications services": "telecoms"}   # sector names inside a sentence


def pages_text(pages: list[int]) -> str:
    return "PDF p." + " and p.".join(str(p) for p in pages)


def short_list(sectors: list[str]) -> str:
    """['Hydrocarbons', 'Mining'] -> 'hydrocarbons and mining'."""
    return c.names_list([SHORT.get(s, s.lower()) for s in sectors])


def cell_list(sectors: list[str]) -> str:
    """['Telecommunications services', 'Construction'] -> 'Telecommunications services, construction'."""
    return ", ".join([sectors[0]] + [s.lower() for s in sectors[1:]])


def searched() -> dict:
    """What was searched for a sector split of Senegal's FDI: the raw files listed in data/MANIFEST.csv."""
    files = c.manifest()["file"]

    def years(pattern: str) -> list[int]:
        return sorted({int(y) for y in files.str.extract(pattern)[0].dropna()})

    sen = years(r"^data/raw/bceao/bceao_bdp_peg_senegal_(\d{4})\.pdf$")
    reg = years(r"^data/raw/bceao/fdi_sector/bceao_bdp_peg_regionales_uemoa_(\d{4})\.pdf$")
    study = files.str.extract(r"^data/raw/bceao/fdi_sector/bceao_ide_uemoa_(\d{4})_(\d{4})\.pdf$").dropna()
    oecd = int(files.str.startswith("data/raw/oecd_fdi/fdi_industry/").sum())
    dip = bool((files == "data/raw/imf/imf_dip_SEN_all_indicators.csv").any())
    unc = bool((files == "data/raw/unctadstat/US_FdiFlowsStock.csv").any())
    if not (sen and reg and len(study) and oecd and dip and unc):
        raise ValueError("a searched source has no row in data/MANIFEST.csv, so the 'we searched' sentence would be wrong")
    s0, s1 = (int(v) for v in study.iloc[0])
    return {
        "senegal_report_years": sen,
        "senegal_years_missing": [y for y in range(sen[0], sen[-1] + 1) if y not in sen],
        "waemu_report_years": reg,
        "study_years": [s0, s1],
        "text": (f"BCEAO's balance of payments reports for Senegal ({c.years_text(sen)}) and for the WAEMU bloc "
                 f"({c.years_text(reg)}), BCEAO's study of FDI in WAEMU over {s0}-{s1}, the OECD's FDI statistics by "
                 f"industry, the IMF's direct investment positions (formerly CDIS) and UNCTADstat"),
    }


def senegal_flows() -> dict:
    """Senegal's FDI debt inflows by sector for the latest year, checked against the total and BCEAO's annex."""
    fl = c.load(FLOWS)
    sen = fl[(fl["iso3"] == c.FOCUS) & (fl["indicator"] == SEC_IND)]
    year = int(sen["year"].max())
    sec = sen[sen["year"] == year].sort_values("value", ascending=False).reset_index(drop=True)
    tot = float(fl.loc[(fl["iso3"] == c.FOCUS) & (fl["indicator"] == TOT_IND) & (fl["year"] == year), "value"].iloc[0])
    if set(sec["sector_en"]) != set(MOTIVE):
        raise ValueError(f"sector names changed: {sorted(sec['sector_en'])}. Update MOTIVE (our grouping) first.")
    if abs(float(sec["value"].sum()) - tot) > SUM_TOL:
        raise ValueError(f"the {len(sec)} sectors add up to {sec['value'].sum():.1f}, not the debt total {tot}")

    # BCEAO's annex for the same year (XOF millions): the debt line must equal the sector total
    fc = c.load("fdi_components.csv")
    b = fc[fc["source"].str.startswith("BCEAO") & (fc["iso3"] == c.FOCUS) & (fc["year"] == year)]

    def annex(measure: str, instrument: str) -> float:
        return float(b.loc[(b["measure"] == measure) & (b["instrument"] == instrument), "value"].iloc[0]) / 1000

    gross = annex("bop_di_inflow", "total")
    annex_debt = annex("bop_di_inflow", "debt_instruments")
    net = -annex("bop_di_net_assets_minus_liabilities", "total")     # net FDI = liabilities minus assets
    if abs(annex_debt - tot) > SUM_TOL:
        raise ValueError(f"sector total {tot} is not BCEAO's annex debt inflow {annex_debt:.1f}")
    if abs(net - tot) <= SUM_TOL:
        raise ValueError("net FDI equals the debt total, so the debt-inflow label would need a second look")

    sec["share"] = sec["value"] / tot * 100
    sec["motive"] = sec["sector_en"].map(MOTIVE)
    sec["picture"] = sec["flag"].fillna("").str.contains(PICTURE)
    pic, txt = sec[sec["picture"]], sec[~sec["picture"]]
    ind_other = sec.loc[sec["sector_en"] == "Industry", "sector_fr_other"].fillna("")
    return {
        "year": year, "unit": sec["unit"].iloc[0], "total": tot, "gross": gross, "net": net,
        "debt_share": annex_debt / gross * 100, "rate": float(c.xr_lcu_per_usd().at[c.FOCUS, year]),
        "sec": sec, "text_sectors": list(txt["sector_en"]), "picture_sectors": list(pic["sector_en"]),
        "text_pages": sorted({int(p) for p in txt["pdf_page"]}), "picture_pages": sorted({int(p) for p in pic["pdf_page"]}),
        "chart_numbers": sorted({int(n) for t in pic["table_or_chart"] for n in re.findall(r"Graphique (\d+)", t)}),
        "industry_and_others": bool(ind_other.str.lower().str.contains("autres").any()),
    }


def waemu_stock() -> dict:
    """WAEMU's inward FDI stock by sector and by instrument, years that are not a carry-over."""
    st = c.load(STOCK)
    st = st[st["area"] == WAEMU]
    ws = st[st["indicator"] == STOCK_SEC_IND]
    wi = st[st["indicator"] == STOCK_INS_IND]

    def flagged(d: pd.DataFrame) -> pd.Series:
        return d["flag"].fillna("").str.contains(CARRY)

    years = sorted(int(y) for y in ws["year"].unique())
    carry = [y for y in years if flagged(ws[ws["year"] == y]).all() and flagged(wi[wi["year"] == y]).all()]
    for y in carry:
        # a flagged year must repeat the year before, sectors and instruments alike, or the flag is wrong
        for d, key in ((ws, "sector_en"), (wi, "instrument")):
            cur = d[d["year"] == y].set_index(key)["value"].sort_index()
            prev = d[d["year"] == y - 1].set_index(key)["value"].sort_index()
            if list(cur.index) != list(prev.index) or (cur - prev).abs().max() > 1e-9:
                raise ValueError(f"WAEMU {y} is flagged as a carry-over but does not repeat {y - 1}")
    keep = [y for y in years if y not in carry]
    for y in keep:
        total = float(ws.loc[ws["year"] == y, "value"].sum())
        split = float(wi.loc[wi["year"] == y, "value"].sum())
        if abs(total - 100) > SUM_TOL or abs(split - 100) > SUM_TOL:
            raise ValueError(f"WAEMU {y}: sectors add up to {total:.1f}%, equity and debt to {split:.1f}%")

    last = keep[-1]
    lw = ws[ws["year"] == last]
    other = lw.loc[lw["flag"].fillna("").str.contains(COMPUTED), "sector_en"].iloc[0]
    named = list(lw[lw["sector_en"] != other].sort_values("value", ascending=False)["sector_en"])
    earlier = sorted(s for s in ws.loc[ws["year"].isin(keep), "sector_en"].unique() if s not in named and s != other)
    order = named + earlier + [other]
    tab = ws[ws["year"].isin(keep)].pivot(index="sector_en", columns="year", values="value")
    late = [s for s in named if pd.isna(tab.at[s, keep[0]])]
    late_from = sorted({min(y for y in keep if pd.notna(tab.at[s, y])) for s in late})
    debt = wi[(wi["instrument"] == DEBT) & wi["year"].isin(keep)].set_index("year")["value"]
    area_name = str(st["area_name"].iloc[0])
    m = re.search(r"\((\d+) member", area_name)
    members = len(c.peers_config()["bloc_facts"][WAEMU]["members"])
    if not m or int(m.group(1)) != members:
        raise ValueError(f"WAEMU membership in the clean file ({area_name}) differs from config/peers.json ({members})")

    fl = c.load(FLOWS)
    sh = fl[(fl["iso3"] == c.FOCUS) & (fl["indicator"] == WAEMU_SHARE_IND)]
    sen_share = {int(r.year): float(r.value) for r in sh.itertuples()}

    def src(y: int) -> dict:
        rows = st[st["year"] == y]
        if y in sen_share:
            rows = pd.concat([rows, sh[sh["year"] == y]])
        files = rows["source_file"].unique()
        if len(files) != 1:
            raise ValueError(f"WAEMU {y} rows come from more than one file: {list(files)}")
        if y in carry:
            what = f"section 2.3.1, the same paragraph, which repeats the end-{y - 1} shares"
        else:
            what = "section 2.3.1, inward FDI stock by sector and by instrument"
            if y in sen_share:
                what += ", and Senegal's share of the bloc's gross FDI inflows"
        pages = sorted({int(p) for p in rows["pdf_page"]})
        return c.source(files[0], f"{rows['source'].iloc[0]}: {what} ({pages_text(pages)})")

    return {
        "years": keep, "carry_years": carry, "last": last, "order": order, "other": other, "named_last": named,
        "late": late, "late_from": late_from, "tab": tab, "debt": {int(y): float(v) for y, v in debt.items()},
        "members": members, "senegal_share_of_inflows": sen_share,
        "n_named": {y: int(tab[y].notna().sum()) - 1 for y in keep},
        "sources": [src(y) for y in keep + carry],
    }


def main() -> None:
    f = c.fmt
    ins = c.read_facts("instruments")
    src = c.read_facts("sources")
    srch = searched()
    s = senegal_flows()
    w = waemu_stock()
    year, tot, sec = s["year"], s["total"], s["sec"]
    shares = dict(zip(sec["sector_en"], sec["share"]))

    by_motive = {}
    for m in MOTIVE_ORDER:
        names_m = [k for k, v in MOTIVE.items() if v == m]
        val = float(sec.loc[sec["sector_en"].isin(names_m), "value"].sum())
        by_motive[m] = {"sectors": names_m, "value": val, "share": val / tot * 100}
    if by_motive["resource"]["share"] <= by_motive["market"]["share"]:
        raise ValueError("resource-seeking no longer leads, so the 'mainly resource-seeking' sentences are wrong")

    tab, k0, kl = w["tab"], w["years"][0], w["last"]
    ext0, ext1 = float(tab.at[EXTRACTIVE, k0]), float(tab.at[EXTRACTIVE, kl])
    if w["named_last"][0] != EXTRACTIVE:
        raise ValueError("extractive industries are no longer the largest WAEMU sector")
    sh = w["senegal_share_of_inflows"]
    sh_y = sorted(sh)
    # "50.2% of the bloc's gross FDI inflows in 2021 and 48.1% in 2022"
    sh_txt = c.names_list([f"{f(sh[sh_y[0]])}% of the bloc's gross FDI inflows in {sh_y[0]}"]
                          + [f"{f(sh[y])}% in {y}" for y in sh_y[1:]])

    facts = {
        "year": year, "unit": s["unit"], "total": tot, "total_usd_m": tot * 1000 / s["rate"], "rate": s["rate"],
        "gross_inflow_bn": s["gross"], "net_fdi_bn": s["net"], "debt_share_of_gross": s["debt_share"],
        "n_sectors": len(sec), "text_sectors": s["text_sectors"], "picture_sectors": s["picture_sectors"],
        "text_pages": s["text_pages"], "picture_pages": s["picture_pages"], "chart_numbers": s["chart_numbers"],
        "sectors": [{"sector": r.sector_en, "value": float(r.value), "share": float(r.share),
                     "usd_m": float(r.value) * 1000 / s["rate"], "motive": r.motive, "from_picture": bool(r.picture)}
                    for r in sec.itertuples()],
        "by_motive": by_motive,
        "waemu": {"years": w["years"], "carry_years": w["carry_years"], "members": w["members"],
                  "order": w["order"], "other": w["other"], "late": w["late"], "late_from": w["late_from"],
                  "n_named": {str(y): n for y, n in w["n_named"].items()},
                  "shares": {sct: {str(y): (None if pd.isna(tab.at[sct, y]) else float(tab.at[sct, y])) for y in w["years"]}
                             for sct in w["order"]},
                  "debt_share": {str(y): v for y, v in w["debt"].items()},
                  "extractive_first": ext0, "extractive_last": ext1,
                  "senegal_share_of_inflows": {str(y): v for y, v in sh.items()}},
        "searched": srch,
    }
    c.write_facts("sectors", facts)

    # ------------------------------------------------------------ chart: Senegal, FDI debt inflows by sector
    res, mkt = by_motive["resource"], by_motive["market"]
    top1, top2 = sec["sector_en"].iloc[0], sec["sector_en"].iloc[1]
    pic_names = short_list(s["picture_sectors"])
    chart_no = " and ".join(str(n) for n in s["chart_numbers"])
    usd = tot * 1000 / s["rate"]
    missing = srch["senegal_years_missing"]
    # the second cite names only its page when it is in the same report as the first
    same_report = ci.CITES["bceao2024_extractive"][0] == ci.CITES["bceao2024_sectors"][0]
    ext_cite = f"PDF p.{c.cpage('bceao2024_extractive')}" if same_report else c.cite("bceao2024_extractive")
    c.write_chart({
        "id": "s6-flows-by-sector",
        "title": f"Where FDI debt inflows went in {year}: intercompany loans by sector",
        "subtitle": (f"Share of the {f(tot)} billion CFA francs of FDI debt inflows, {f(s['debt_share'])}% of gross FDI "
                     f"inflows. The only sector split for Senegal"),
        "type": "bar",
        "x_label": "Sector (BCEAO's names)",
        "y_label": f"Share of {year} FDI debt inflows, %",
        "units": f"percent of FDI debt inflows in {year}",
        "data": {"series": [{"name": f"Senegal, {year} FDI debt inflows", "iso3": c.FOCUS,
                             "x": list(sec["sector_en"]), "y": [float(v) for v in sec["share"]]}]},
        "sources": [c.src_bceao(year, f"FDI debt inflows by sector, financial account text ({pages_text(s['text_pages'])}) "
                                      f"and chart {chart_no} ({pages_text(s['picture_pages'])}), and the annex table of "
                                      f"direct investment flows ({c.bceao_annex_pages('bop_di_inflow')})"),
                    c.src_xr()],
        # Under 1,500 characters (Gate 3 decision G3.18): the same facts as the 1,606-character note of Nov 29, in fewer
        # words. Both cited passages are in the same BCEAO report, so the second cite gives only its page.
        "note": (f"FDI debt inflows are loans from foreign parents and other group firms to their Senegalese affiliates, net "
                 f"of repayments. BCEAO's {c.num_word(len(sec))} sectors for {year}, in billion CFA "
                 f"francs: {', '.join(f'{r.sector_en.lower()} {f(r.value)}' for r in sec.itertuples())}. "
                 f"They sum to {f(tot)} billion ({f(usd)} million US dollars at WDI's {year} rate), equal to the "
                 f"debt line of BCEAO's annex and {f(s['debt_share'])}% of gross FDI inflows ({f(s['gross'])} "
                 f"billion). Equity, the rest of FDI, has no sector split. BCEAO's text ({c.cite('bceao2024_sectors')}) "
                 f"calls the {c.num_word(len(s['text_sectors']))} largest net FDI flows, but with {pic_names} they sum "
                 f"to the debt total, not net FDI ({f(s['net'])} billion), so shares are of debt inflows. "
                 f"{pic_names[:1].upper() + pic_names[1:]} appear only in BCEAO's chart {chart_no} "
                 f"({pages_text(s['picture_pages'])}), a picture read by eye, checked against the total."
                 + (" The chart calls industry 'industry and others'." if s["industry_and_others"] else "")
                 + f" This is one year of flows. No source publishes Senegal's FDI stock by sector, inward "
                 f"or outward. We searched {srch['text']}"
                 + (f" (BCEAO's {c.years_text(missing)} report for Senegal could not be downloaded)." if missing else ".")
                 + f" BCEAO links extractive flows to the Boto mine and the Grand Tortue Ahmeyim field, and telecoms "
                 f"flows to the national digital strategy ({ext_cite})."),
        "takeaway": (f"In {year}, {SHORT.get(top1, top1.lower())} ({f(shares[top1])}%) and "
                     f"{SHORT.get(top2, top2.lower())} ({f(shares[top2])}%) took the largest shares of FDI debt inflows, the "
                     f"loans foreign parent companies made to their Senegalese affiliates. Extractives "
                     f"({short_list(res['sectors'])}) took {f(res['share'])}% and sectors that sell to Senegal's own market "
                     f"({short_list(mkt['sectors'])}) {f(mkt['share'])}%."),
        "rubric_rows": ["6.3", "6.5"],
        "script": SCRIPT,
    })

    # ------------------------------------------------------------ chart: WAEMU inward FDI stock by sector
    late_txt = ""
    if w["late"]:
        late_txt = (f" {short_list(w['late']).capitalize()} {'is' if len(w['late']) == 1 else 'are'} named only from end-"
                    f"{' and end-'.join(str(y) for y in w['late_from'])}, and before that "
                    f"{'it sits' if len(w['late']) == 1 else 'they sit'} inside other sectors.")
    carry_txt = " ".join(f"BCEAO's {y} edition repeats every end-{y - 1} share, sectors and the equity and debt split "
                         f"alike, so end-{y} is left out as a likely copy, not new data." for y in w["carry_years"])
    second, third = w["named_last"][1], w["named_last"][2]
    c.write_chart({
        "id": "s6-waemu-stock-by-sector",
        "title": f"WAEMU's inward FDI stock by sector, end-{k0} to end-{kl}: the bloc, not Senegal",
        "subtitle": (f"Share of the inward FDI stock of the {c.num_word(w['members'])} WAEMU members together. BCEAO does "
                     f"not split it by member, and no source gives Senegal's own stock by sector"),
        "type": "stacked_bar",
        "x_label": "End of year",
        "y_label": "Share of WAEMU's inward FDI stock, %",
        "units": "percent of the WAEMU inward FDI stock",
        # Sector series carry the bloc's code. The computed remainder carries none, so the app draws it as a gray
        # reference, like "Not specified" elsewhere in this section.
        "data": {"series": [{"name": sct, **({"country": False} if sct == w["other"] else {"iso3": WAEMU}),
                             "x": w["years"],
                             "y": [None if pd.isna(tab.at[sct, y]) else float(tab.at[sct, y]) for y in w["years"]]}
                            for sct in w["order"]]},
        "sources": w["sources"],
        "note": (f"BCEAO's regional balance of payments reports give the inward FDI stock of the "
                 f"{c.num_word(w['members'])} WAEMU members together by sector, as shares at the end of each year. They "
                 f"do not split it by member, so this is the bloc, not Senegal. Senegal received {sh_txt}, so the "
                 f"bloc's recent mix leans on Senegal's, but it is not the same. BCEAO names "
                 f"{c.num_word(w['n_named'][k0])} sectors for end-{k0} and {c.num_word(w['n_named'][kl])} for end-{kl}."
                 f"{late_txt} {w['other']} is 100 minus the named shares, so it is not the same group every year. "
                 f"{carry_txt} Intercompany debt rose from {f(w['debt'][k0])}% of the bloc's stock at the end of {k0} to "
                 f"{f(w['debt'][kl])}% at the end of {kl}."),
        "takeaway": (f"Across the WAEMU bloc, extractive industries rose from {f(ext0)}% of the inward FDI stock at the end "
                     f"of {k0} to {f(ext1)}% at the end of {kl}, ahead of {second.lower()} ({f(float(tab.at[second, kl]))}%) "
                     f"and {third.lower()} ({f(float(tab.at[third, kl]))}%). This is the bloc, not Senegal, which received "
                     f"{sh_txt}."),
        "rubric_rows": ["6.3", "6.5"],
        "script": SCRIPT,
    })

    # ------------------------------------------------------------ table: what foreign firms are looking for
    rmk = src["rise"]
    new_txt = (f", and {c.names_list([c.nm(k) for k in rmk['new_listed']])}, not listed separately in {rmk['from_year']}, "
               f"held large stakes by {rmk['to_year']}" if rmk["new_listed"] else "")
    un = by_motive["unassigned"]
    rows = [
        ["Resource-seeking (oil, gas and minerals)", cell_list(res["sectors"]), f(res["share"]),
         (f"Intercompany debt was more than half of FDI inflows every year since {ins['debt_over_half_since']}, and BCEAO says "
          f"the loans went mostly to oil and gas projects ({c.cite('bceao2021_summary')}). BCEAO links {year} extractive flows "
          f"to the Boto mine and the Grand Tortue Ahmeyim field. In Senegal's own reports, holdings recorded under "
          f"{c.names_list([c.nm(k) for k in rmk['grew']])} rose fastest from {rmk['from_year']} to {rmk['to_year']}{new_txt}. "
          f"Across the WAEMU bloc, extractive industries rose from {f(ext0)}% of the inward FDI stock at the end of {k0} to "
          f"{f(ext1)}% at the end of {kl}.")],
        ["Market-seeking (horizontal FDI, selling in Senegal)", cell_list(mkt["sectors"]), f(mkt["share"]),
         (f"These sectors mostly sell to buyers in Senegal. BCEAO links telecoms to the national digital "
          f"strategy ({c.cite('bceao2024_telecoms')}) and also names banks and hotels ({c.cite('bceao2022_text')}).")],
        ["Unclear", cell_list(by_motive["unclear"]["sectors"]), f(by_motive["unclear"]["share"]),
         "BCEAO does not say whether these plants sell at home or export"
         + (", and its chart calls the sector industry and others" if s["industry_and_others"] else "")
         + ", so we do not assign a motive."],
        ["Efficiency-seeking (vertical FDI, an export platform as with Intel in Costa Rica)", "None named", "not identified",
         "No sector in BCEAO's list points to foreign firms using Senegal as a low-cost base to export."],
        ["Not assigned to a motive", cell_list(un["sectors"]), f(un["share"]),
         (f"{'This sector appears' if len(un['sectors']) == 1 else 'These two sectors appear'} only in BCEAO's chart, not "
          f"in the report's text, which our grouping follows, so we leave {'it' if len(un['sectors']) == 1 else 'them'} "
          f"unassigned.")],
    ]
    c.write_chart({
        "id": "s6-fdi-motives",
        "title": "What foreign firms are looking for in Senegal",
        "subtitle": f"Our reading of BCEAO's {year} sector split and the {ins['build_years'][0]}-{ins['build_years'][1]} build-up",
        "type": "table",
        "units": f"percent of {year} FDI debt inflows",
        "data": {"columns": ["Motive (class concept)", f"Sectors in BCEAO's {year} split",
                             f"Share of {year} FDI debt inflows, %", "Evidence"], "rows": rows},
        "sources": [c.src_bceao(year, f"FDI debt inflows by sector, financial account text ({pages_text(s['text_pages'])}) "
                                      f"and chart {chart_no} ({pages_text(s['picture_pages'])})"),
                    c.src_bceao_cites(["bceao2021_summary", "bceao2021_text"], "summary and financial account text"),
                    c.src_bceao_cites(["bceao2022_summary", "bceao2022_text"], "summary and financial account text"),
                    c.src_bop(), c.src_dip()] + w["sources"],
        "note": (f"The motive for each sector is our grouping of BCEAO's sector names, not BCEAO's. Resource-seeking firms go "
                 f"where the oil, gas or ore is. Market-seeking firms (horizontal multinationals) produce in Senegal to sell "
                 f"there. Efficiency-seeking firms (vertical multinationals) move one stage of production to cut costs and "
                 f"export. Shares are of BCEAO's {year} FDI debt inflows into Senegal ({f(tot)} billion CFA francs, "
                 f"{f(s['debt_share'])}% of gross FDI inflows), the only sector split. Equity is not split by sector. One "
                 f"year of sector flows is a thin base, so the debt and investor-country evidence carries much of the "
                 f"argument."),
        "takeaway": (f"Foreign firms in Senegal are mainly resource-seeking, with a market-seeking second leg: extractives took "
                     f"{f(res['share'])}% of {year} FDI debt inflows and the oil and gas build-up was financed by "
                     f"parent-company loans, while {short_list(mkt['sectors'])}, which sell to Senegal's own market, took "
                     f"{f(mkt['share'])}%. Nothing in the data shows the export-platform FDI of the Costa Rica and Intel case."),
        "rubric_rows": ["6.5", "6.3"],
        "script": SCRIPT,
    })
    print("sectors:", year, "debt total", tot, {k: round(v["share"], 1) for k, v in by_motive.items()},
          "| WAEMU years", w["years"], "left out", w["carry_years"], "extractives", ext0, "->", ext1)


if __name__ == "__main__":
    main()
