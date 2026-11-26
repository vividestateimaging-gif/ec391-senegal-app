"""Independent re-check of section 6 headline numbers, straight from data/clean/, without common.py.

Re-derives each number a second way (own loaders, own rank code) and compares with charts/s6-*.json and
analysis/s6/facts/*.json. Also checks the sources against data/MANIFEST.csv and the text rules.
Prints PASS/FAIL per check. Exit code 1 if any check fails.
Run: .venv/bin/python analysis/s6/check_numbers.py
"""
from __future__ import annotations

import json
import pathlib
import sys

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CLEAN = ROOT / "data" / "clean"
CHARTS = ROOT / "charts"
FACTS = HERE / "facts"
sys.path.insert(0, str(HERE))
import exclusions as ex  # noqa: E402  (the rule's definition, not its code)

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
    reg = pd.read_csv(CLEAN / "regions.csv", keep_default_na=False)
    agg = set(reg.loc[reg["is_aggregate"].astype(str) == "1", "iso3"])
    wb = set(reg["iso3"]) - agg
    ssa = set(reg.loc[(reg["is_aggregate"].astype(str) == "0") & (reg["region_code"] == "SSF"), "iso3"])
    check("Namibia kept as NA in regions.csv", "NA" in set(reg["iso2"]))

    fs = rd("fdi_flows_stocks.csv", dtype={"unctad_code": str})
    eco = fs[(fs["row_type"] == "economy") & (fs["unit"] == "USD millions, current prices")]
    macro = rd("macro_gdp.csv")
    gdp = macro[macro["indicator_code"] == "NY.GDP.MKTP.CD"].set_index(["iso3", "year"])["value"]
    soc = rd("macro_social.csv")
    pop = soc[soc["indicator_code"] == "SP.POP.TOTL"].set_index(["iso3", "year"])["value"]

    def ratio(measure: str, year: int) -> pd.Series:
        d = eco[(eco["measure"] == measure) & (eco["year"] == year)].set_index("iso3")["value"].dropna()
        out = {}
        for iso, v in d.items():
            g = gdp.get((iso, year))
            if g is not None and pd.notna(g) and g != 0:
                out[iso] = v * 1e6 / g * 100
        return pd.Series(out)

    def ranks(values: pd.Series, year: int, rule: bool) -> tuple[int, int, int, int]:
        v = values[values.index.isin(wb)]
        if rule:
            keep = []
            for iso in v.index:
                p = pop.get((iso, year))
                if p is None or pd.isna(p) or p < ex.POP_MIN or iso in ex.financial_centre_isos():
                    continue
                keep.append(iso)
            v = v[keep]
        s = v["SEN"]
        g = int((v > s).sum()) + 1
        vs = v[v.index.isin(ssa)]
        r = int((vs > s).sum()) + 1
        return g, len(v), r, len(vs)

    inf = facts("inflows")
    # --- 6.1 inflows over WDI GDP
    for y in (2023, 2024, 2025):
        r = ratio("inflow", y)
        check(f"SEN inflow % WDI GDP {y}", close(r["SEN"], inf["sen"][str(y)], 0.001), f"{r['SEN']:.4f} vs {inf['sen'][str(y)]}")
    s = series("s6-inflows-gdp", "Senegal")
    check("chart s6-inflows-gdp Senegal ends at the last final year", s["x"][-1] == inf["last_final"])
    check("chart value 2024 equals recomputation", close(s["y"][-1], ratio("inflow", 2024)["SEN"], 0.001))
    p = series("s6-inflows-gdp", "Senegal, 2025 preliminary")
    check("preliminary segment is 2024-2025", p["x"] == [2024, 2025])
    for y, key in ((2024, "2024"), (2023, "2023"), (2025, "2025")):
        for rule in (True, False):
            g, gn, rr, rn = ranks(ratio("inflow", y), y, rule)
            want = inf["ranks"][key]["rule" if rule else "all"]
            check(f"inflow rank {y} {'rule' if rule else 'all'} = {g} of {gn}, {rr} of {rn}",
                  (g, gn, rr, rn) == (want["global"], want["global_n"], want["regional"], want["regional_n"]), str(want))
    # 2015-2024 average, recomputed with a full-coverage requirement
    rows = {y: ratio("inflow", y) for y in range(2015, 2025)}
    df = pd.DataFrame(rows)
    avg = df[df.notna().sum(axis=1) == 10].mean(axis=1)
    check("SEN 2015-2024 average", close(avg["SEN"], inf["avg_final"]["SEN"], 0.001), f"{avg['SEN']:.4f}")
    g, gn, rr, rn = ranks(avg, 2024, True)
    w = inf["ranks"]["avg_final"]["rule"]
    check(f"avg rank rule {g} of {gn}, {rr} of {rn}", (g, gn, rr, rn) == (w["global"], w["global_n"], w["regional"], w["regional_n"]))
    # SSA aggregate: sum over sum
    y = 2024
    d = eco[(eco["measure"] == "inflow") & (eco["year"] == y) & eco["iso3"].isin(ssa)].set_index("iso3")["value"].dropna()
    both = [i for i in d.index if pd.notna(gdp.get((i, y)))]
    ssa_r = d[both].sum() * 1e6 / sum(gdp[(i, y)] for i in both) * 100
    check("SSA 2024 sum-over-sum", close(ssa_r, inf["ssa"]["2024"], 0.001), f"{ssa_r:.4f}")
    wf = rd("macro_fdi.csv")
    wssf = wf[(wf["iso3"] == "SSF") & (wf["indicator_code"] == "BX.KLT.DINV.WD.GD.ZS")].set_index("year")["value"]
    print(f"info WDI's own SSF FDI % GDP 2024 = {wssf.get(2024):.3f} vs our UNCTAD sum-over-sum {ssa_r:.3f}")
    wsen = wf[(wf["iso3"] == "SEN") & (wf["indicator_code"] == "BX.KLT.DINV.WD.GD.ZS")].set_index("year")["value"]
    gap = max(abs(wsen[y] - inf["sen"][str(y)]) for y in range(2012, 2026))
    check("WDI's own SEN FDI % GDP matches ours 2012-2025", gap < 0.01, f"max gap {gap:.4f}")

    # --- debt vs equity
    fc = rd("fdi_components.csv")
    b = fc[(fc["iso3"] == "SEN") & fc["source"].str.startswith("IMF BOP") & (fc["measure"] == "bop_di_inflow")]
    b = b.pivot_table(index="year", columns="instrument", values="value")
    share23 = b.at[2023, "debt_instruments"] / b.at[2023, "total"] * 100
    ins = facts("instruments")
    check("debt share 2023 (IMF)", close(share23, ins["debt_share"]["2023"], 0.001), f"{share23:.2f}")
    bc = fc[(fc["iso3"] == "SEN") & fc["source"].str.startswith("BCEAO") & (fc["measure"] == "bop_di_inflow")]
    bc = bc.pivot_table(index="year", columns="instrument", values="value")
    share24 = bc.at[2024, "debt_instruments"] / bc.at[2024, "total"] * 100  # currency-free
    check("debt share 2024 (BCEAO, in CFA francs)", close(share24, ins["debt_share"]["2024"], 0.001), f"{share24:.2f}")
    since = min(y for y in b.index if y >= 2003 and all(b.at[z, "debt_instruments"] / b.at[z, "total"] > 0.5 for z in b.index if z >= y))
    check("debt more than half since", since == ins["debt_over_half_since"], str(since))
    iip = fc[(fc["iso3"] == "SEN") & fc["source"].str.startswith("IMF IIP") & (fc["measure"] == "iip_di_inward_position")]
    iip = iip.pivot_table(index="year", columns="instrument", values="value")
    s15 = iip.at[2015, "debt_instruments"] / (iip.at[2015, "debt_instruments"] + iip.at[2015, "equity_total"]) * 100
    check("stock debt share 2015", close(s15, ins["stock_debt_share"]["2015"], 0.001), f"{s15:.2f}")

    # --- 6.2 sources
    fb = rd("fdi_by_source.csv")
    dip = fb[(fb["iso3"] == "SEN") & fb["source"].str.startswith("IMF DIP") & (fb["measure"] == "inward_position")]
    off = dip[dip["data_type"].str.startswith("official") & (dip["year"] == 2022)]
    tot = off.loc[off["counterpart_type"] == "world total", "value"].iloc[0]
    gbr = off.loc[off["counterpart_iso3"] == "GBR", "value"].iloc[0]
    src = facts("sources")
    check("official 2022 total", close(tot, src["official_total"], 0.01), f"{tot:.1f}")
    check("UK share 2022 official", close(gbr / tot * 100, src["official_top"][0]["share"], 0.01) and src["official_top"][0]["iso3"] == "GBR")
    der = dip[dip["data_type"].str.startswith("derived") & (dip["year"] == 2024)]
    dt = der.loc[der["counterpart_type"] == "world total", "value"].iloc[0]
    fra = der.loc[der["counterpart_iso3"] == "FRA", "value"].iloc[0]
    check("derived 2024 France share", close(fra / dt * 100, next(t["share"] for t in src["derived_top"] if t["iso3"] == "FRA"), 0.01))
    gb24 = der[der["counterpart_iso3"] == "GBR"]
    check("UK confidential in derived 2024", gb24["flag"].astype(str).str.contains("confidential").all())
    au24 = der[der["counterpart_iso3"] == "AUS"]
    check("Australia NOT confidential in derived 2024 (it reports a value)", au24["value"].notna().all(), str(au24["value"].tolist()))
    oecd = fb[(fb["iso3"] == "SEN") & fb["source"].str.startswith("OECD") & (fb["measure"] == "inward_position")
              & (fb["year"] == 2024) & (fb["counterpart_iso3"] == "FRA")]["value"].iloc[0]
    check("France's own OECD report matches the IMF derived figure (2024)", abs(oecd - fra) < 1.0, f"{oecd:.1f} vs {fra:.1f}")

    # --- reported zeros. The clean file keeps the positions the IMF publishes as 0.0, flagged "reported zero". The
    # charts must draw them as 0, keep a gap where a partner has no row, and their notes must say which is which.
    rz = "reported zero"
    imf = fb[fb["source"].str.startswith("IMF DIP")]
    sen_imf = imf[imf["iso3"] == "SEN"]
    check("clean file: every Senegal IMF 0.0 carries the 'reported zero' flag, and the flag sits on nothing else",
          bool(((sen_imf["value"] == 0) == (sen_imf["flag"] == rz)).all()))
    check("facts: zeros_kept is true, as the clean file's flag says", src["zeros_kept"] is True and bool((imf["flag"] == rz).any()))

    def cells(measure: str, data_type: str, year: int) -> dict:
        """Senegal's IMF DIP economy rows for one view and year: partner -> 'zero', 'confidential' or the value."""
        d = fb[(fb["iso3"] == "SEN") & fb["source"].str.startswith("IMF DIP") & (fb["measure"] == measure)
               & fb["data_type"].str.startswith(data_type) & (fb["year"] == year) & (fb["counterpart_type"] == "economy")
               & fb["counterpart_iso3"].notna()]
        return {r.counterpart_iso3: ("zero" if r.flag == rz else "confidential" if isinstance(r.flag, str)
                                     and "confidential" in r.flag else float(r.value)) for r in d.itertuples()}

    def matches(y, cell) -> bool:
        """A chart value against the clean file: 0 for a reported zero, a gap for no row or a confidential figure."""
        if cell is None or cell == "confidential":
            return y is None
        return y == 0 if cell == "zero" else close(y, cell, 0.001)

    def after(text: str, lead: str) -> str:
        return text.split(lead, 1)[1].split(". ", 1)[0] if lead in text else ""

    # trend: Senegal's own reports, five largest investors
    tr = chart("s6-stock-source-trend")
    rep_years = sorted(int(y) for y in dip.loc[dip["data_type"].str.startswith("official"), "year"].unique())
    tz, gaps, bad = {}, [], []
    for s in [s for s in tr["data"]["series"] if s.get("iso3")]:
        for x, y in zip(s["x"], s["y"]):
            cell = cells("inward_position", "official", x).get(s["iso3"]) if x in rep_years else None
            if not matches(y, cell):
                bad.append((s["iso3"], x, y, cell))
            if cell == "zero":
                tz.setdefault(s["iso3"], []).append(x)
            elif cell is None and x in rep_years:
                gaps.append((s["iso3"], x))
    print(f"info trend: reported zeros drawn as 0 {tz}, gaps for partners not listed {gaps}")
    check("trend: every point matches the clean file (0 for a reported zero, a gap where the partner has no row)",
          not bad, str(bad[:5]))
    check("trend: facts trend_zero_points are the clean file's reported zeros", src.get("trend_zero_points") == tz,
          f"{src.get('trend_zero_points')} vs {tz}")
    tn = tr["note"]
    zs = after(tn, "a point at zero is a figure Senegal reported as zero")
    named = all(s["name"] in zs and all(str(x) in zs for x in tz[s["iso3"]]) for s in tr["data"]["series"]
                if s.get("iso3") in tz)
    check("trend note: a gap means not listed (never 'or reported as zero'), and it names each zero point",
          "an economy with no point was not listed separately" in tn and "or reported as zero" not in tn
          and (named and bool(zs)) == bool(tz), zs)

    # stock by source: Senegal's latest report and the partners' latest reports, top economies of each
    bs = chart("s6-stock-by-source")
    nm6 = {t["iso3"]: t["name"] for t in src["official_top"] + src["derived_top"]}
    cats = list(dict.fromkeys([t["iso3"] for t in src["official_top"]] + [t["iso3"] for t in src["derived_top"]]))
    s_off, s_der = bs["data"]["series"]
    oc = cells("inward_position", "official", src["official_year"])
    dc = cells("inward_position", "derived", src["derived_year"])
    bad = [(k, i) for i, k in enumerate(cats) if s_off["x"][i] != nm6[k]]
    bad += [(view, k, ser["y"][i], cl.get(k)) for i, k in enumerate(cats)
            for view, ser, cl in (("official", s_off, oc), ("derived", s_der, dc)) if not matches(ser["y"][i], cl.get(k))]
    check("by-source: every bar matches the clean file (0 for a reported zero, none where no row or confidential)",
          not bad, str(bad[:5]))

    def top_n(cl: dict, n: int) -> list[str]:
        vals = {k: v for k, v in cl.items() if isinstance(v, float) and v != 0}
        return sorted(vals, key=lambda k: -vals[k])[:n]

    check("by-source: top economies recomputed, no reported zero among them",
          [t["iso3"] for t in src["official_top"]] == top_n(oc, len(src["official_top"]))
          and [t["iso3"] for t in src["derived_top"]] == top_n(dc, len(src["derived_top"]))
          and all(t["value"] != 0 for t in src["official_top"] + src["derived_top"]))
    zero_bars = [k for k in cats if oc.get(k) == "zero" or dc.get(k) == "zero"]
    # On the site a bar of exactly 0 gets a '0' at the axis and a missing bar draws nothing. So the note must say a zero
    # shows as '0' (never that it shows no bar), name every zero bar, and name none when no bar is a zero.
    bz = after(bs["note"], "A figure of zero shows as a '0' at the axis:")
    print(f"info by-source: zero bars {zero_bars}, note says '{bz.strip()}'")
    check("by-source note: a missing bar means not listed or confidential, a zero shows as '0' at the axis, "
          "and it names each zero bar",
          "A missing bar means that view has no figure for the economy: it is not listed, or its figure is confidential."
          in bs["note"] and "reported as zero, or confidential" not in bs["note"] and "shows no bar" not in bs["note"]
          and all(nm6[k] in bz for k in zero_bars) and bool(bz) == bool(zero_bars), bz)

    # mirror table: Senegal's latest report against each partner's report for the same year
    mr = chart("s6-stock-source-mirror")
    mc = cells("inward_position", "derived", src["mirror_year"])
    bad, mz = [], []
    for row, k in zip(mr["data"]["rows"], src["mirror"]):
        cl = mc.get(k)
        want = ("confidential" if cl == "confidential" else "not reported" if cl is None else "0.0" if cl == "zero"
                else f"{cl:,.1f}")
        if row[2] != want:
            bad.append((k, row[2], want))
        if cl == "zero":
            mz.append(row[0].split(" (")[0])
    mzs = after(mr["note"], "A 0.0 is a reported zero")
    print(f"info mirror: partners reporting zero {mz}")
    check("mirror: partner column matches the clean file (0.0 for a reported zero, 'not reported' where no row)",
          not bad, str(bad[:5]))
    check("mirror note: names each partner that reports zero", all(n in mzs for n in mz) and bool(mzs) == bool(mz), mzs)

    # the big three's own reports by year: a reported zero is kept apart from a published figure
    for k, v in src["derived_flags_big3"].items():
        dk = dip[dip["data_type"].str.startswith("derived") & (dip["counterpart_iso3"] == k)]
        z = sorted(int(y) for y in dk.loc[dk["flag"] == rz, "year"])
        vy = sorted(int(y) for y, val, fl in zip(dk["year"], dk["value"], dk["flag"]) if pd.notna(val) and fl != rz)
        check(f"{k}: years reported as zero {z} kept apart from years published {vy}",
              v.get("zero_years") == z and v["value_years"] == vy, str(v))

    # outward: no reported zero among the largest destinations, and bars match the clean file
    out6 = facts("outward")
    ob = chart("s6-outward-destinations")
    ocats = list(dict.fromkeys([t["iso3"] for t in out6["official_top"]] + [t["iso3"] for t in out6["derived_top"]]))
    ooc = cells("outward_position", "official", out6["official_year"])
    odc = cells("outward_position", "derived", out6["derived_year"])
    o_off, o_der = ob["data"]["series"]
    bad = [(view, k) for i, k in enumerate(ocats) for view, ser, cl in (("official", o_off, ooc), ("derived", o_der, odc))
           if not matches(ser["y"][i], cl.get(k))]
    check("outward: bars match the clean file, and no reported zero is among the largest destinations",
          not bad and all(t["value"] != 0 for t in out6["official_top"] + out6["derived_top"]), str(bad[:5]))

    # --- 6.3 sectors: Senegal's FDI debt inflows by sector, and the WAEMU-wide stock by sector
    sf = rd("fdi_sector_flows.csv")
    ds = sf[(sf["iso3"] == "SEN") & (sf["indicator"] == "fdi_inflow_debt_instruments_by_sector")]
    sy = int(ds["year"].max())
    ds = ds[ds["year"] == sy]
    dtot = sf.loc[(sf["iso3"] == "SEN") & (sf["indicator"] == "fdi_inflow_debt_instruments_total")
                  & (sf["year"] == sy), "value"].iloc[0]
    check(f"{len(ds)} sectors add up to the debt-inflow total", close(ds["value"].sum(), dtot, 0.05),
          f"{ds['value'].sum():.1f} vs {dtot}")
    bc_debt = bc.at[sy, "debt_instruments"] / 1000
    check("debt-inflow total equals BCEAO's annex debt line", close(bc_debt, dtot, 0.05), f"{bc_debt:.1f} vs {dtot}")
    res = ds[ds["sector_en"].isin(["Hydrocarbons", "Mining"])]["value"].sum() / dtot * 100
    sec = facts("sectors")
    check("resource-seeking share of debt inflows", close(res, sec["by_motive"]["resource"]["share"], 0.001), f"{res:.2f}")
    fl = series("s6-flows-by-sector", f"Senegal, {sy} FDI debt inflows")
    check("sector chart: one bar per sector, summing to 100", len(fl["y"]) == len(ds) and close(sum(fl["y"]), 100, 0.001),
          f"{len(fl['y'])} bars, {sum(fl['y']):.4f}")
    fc_chart = chart("s6-flows-by-sector")
    check("sector chart is labeled as debt inflows, not net FDI",
          "debt inflows" in fc_chart["title"] and all("net FDI" not in fc_chart[k] for k in ("title", "y_label", "units", "takeaway")))
    mot = chart("s6-fdi-motives")
    unassigned = [r for r in mot["data"]["rows"] if r[0] == "Not assigned to a motive"]
    check("fishing and services shown as not assigned to a motive",
          len(unassigned) == 1 and unassigned[0][1] == "Fishing, services", str(unassigned[:1]))
    st = rd("fdi_sector_stock.csv")
    ws = st[(st["area"] == "WAEMU") & (st["indicator"] == "fdi_inward_stock_share_by_sector")]
    carried = sorted(int(y) for y, g in ws.groupby("year") if g["flag"].astype(str).str.contains("carry_over_suspected").all())
    wc = chart("s6-waemu-stock-by-sector")
    wx = wc["data"]["series"][0]["x"]
    check("WAEMU chart years are the years not flagged as a carry-over",
          wx == sorted(set(ws["year"].astype(int)) - set(carried)), f"x {wx}, left out {carried}")
    for i, yy in enumerate(wx):
        tot_y = sum(s["y"][i] for s in wc["data"]["series"] if s["y"][i] is not None)
        check(f"WAEMU end-{yy} shares sum to 100", close(tot_y, 100, 0.05), f"{tot_y:.2f}")
    ext = next(s for s in wc["data"]["series"] if s["name"] == "Extractive industries")
    ext_clean = ws[ws["sector_en"] == "Extractive industries"].set_index("year")["value"]
    check("WAEMU extractive shares match the clean file", all(close(ext["y"][i], ext_clean[yy], 1e-9) for i, yy in enumerate(wx)))
    check("WAEMU chart is labeled as the bloc, not Senegal", "WAEMU" in wc["title"] and "not Senegal" in wc["title"])
    check("WAEMU sector series carry the bloc code, the computed remainder none",
          all((s.get("iso3") == "WAEMU") != s["name"].startswith("Other sectors") for s in wc["data"]["series"]))

    # --- 2025 is preliminary for every economy: its own dotted series, never inside a final series
    pr, lf = inf["prelim_year"], inf["last_final"]
    for cid in ("s6-inflows-gdp", "s6-inward-stock-gdp", "s6-outflows-gdp", "s6-outward-stock-gdp"):
        ss = chart(cid)["data"]["series"]
        final_pr = [s["name"] for s in ss if not s.get("preliminary") and pr in s["x"]]
        pre = [s for s in ss if s.get("preliminary")]
        odd = [s["name"] for s in pre if s["x"] != [lf, pr] or s.get("dash") != "dot"
               or not s["name"].endswith(f"{pr} preliminary") or s["y"][-1] is None]
        order = [s["name"] for s in pre if not any(t["iso3"] == s["iso3"] and not t.get("preliminary")
                                                   for t in ss[:ss.index(s)])]
        check(f"{cid}: no {pr} point inside a final series", not final_pr, str(final_pr[:3]))
        check(f"{cid}: {len(pre)} preliminary series, each {lf}-{pr}, dotted, after its own final series",
              not odd and not order and len({s["iso3"] for s in pre}) == len(pre), str(odd[:3] + order[:3]))
        check(f"{cid}: the regional aggregate's {pr} point is preliminary too", any(s["iso3"] == "SSF" for s in pre))

    # --- 6.4 greenfield and M&A
    gm = rd("fdi_greenfield_ma.csv")
    win = gm[(gm["iso3"] == "SEN") & gm["year"].between(2016, 2025)].groupby("measure")["value"].sum()
    gf = facts("greenfield")
    check("greenfield projects 2016-2025", win["greenfield_number_by_destination"] == gf["table"]["SEN"]["gf_n"])
    check("greenfield value 2016-2025", close(win["greenfield_value_by_destination"], gf["table"]["SEN"]["gf_v"], 0.01))
    check("net M&A deals 2016-2025", win["ma_net_sales_number"] == gf["table"]["SEN"]["ma_n"])
    gsum = sum(gdp[("SEN", y)] for y in range(2016, 2026))
    check("greenfield % of GDP", close(win["greenfield_value_by_destination"] * 1e6 / gsum * 100, gf["table"]["SEN"]["gf_pct_gdp"], 0.001))

    # --- 6.6 and 6.7 outward
    out = facts("outward")
    r = ratio("outward_stock", 2024)
    check("outward stock % GDP 2024", close(r["SEN"], out["stock_pct"]["2024"], 0.001), f"{r['SEN']:.4f}")
    g, gn, rr, rn = ranks(r, 2024, True)
    w = out["stock_rank_last"]["rule"]
    check(f"outward stock rank rule {g} of {gn}, {rr} of {rn}", (g, gn, rr, rn) == (w["global"], w["global_n"], w["regional"], w["regional_n"]))
    od = fb[(fb["iso3"] == "SEN") & fb["source"].str.startswith("IMF DIP") & (fb["measure"] == "outward_position")
            & fb["data_type"].str.startswith("official") & (fb["year"] == 2022)]
    ssa_g = od.loc[od["counterpart"] == "Sub-Saharan Africa", "value"].iloc[0]
    ot = od.loc[od["counterpart_type"] == "world total", "value"].iloc[0]
    check("outward 2022 share in SSA", close(ssa_g / ot * 100, out["official_ssa_share"], 0.001), f"{ssa_g / ot * 100:.2f}")
    listed = set(od.loc[(od["counterpart_type"] == "economy") & od["value"].notna(), "counterpart_iso3"])
    for k in out["derived_top3"]:
        is_new = k in out["derived_top3_new"]
        check(f"outward: {k} {'missing from' if is_new else 'listed in'} Senegal's own report, as the takeaway says",
              (k not in listed) if is_new else (k in listed))
    eco_sum = od[od["counterpart_type"] == "economy"]["value"].sum()
    print(f"info outward 2022: economies listed sum to {eco_sum:.1f} of {ot:.1f}, not specified "
          f"{od.loc[od['counterpart_type'] == 'not specified (incl. confidential)', 'value'].sum():.1f}")

    # --- every s6 chart: sources in the manifest, text rules, iso3 on series
    man = pd.read_csv(ROOT / "data" / "MANIFEST.csv", dtype=str, keep_default_na=False)
    urls = set(man["url"])
    for p in sorted(CHARTS.glob("s6-*.json")):
        cj = json.loads(p.read_text(encoding="utf-8"))
        bad = [s["url"] for s in cj["sources"] if s["url"] not in urls]
        check(f"{p.stem}: every source URL is in data/MANIFEST.csv", not bad, str(bad))
        text = " ".join(str(cj.get(k, "")) for k in ("title", "subtitle", "note", "takeaway", "x_label", "y_label"))
        if cj["type"] == "table":
            text += " ".join(str(x) for row in cj["data"]["rows"] for x in row)
        check(f"{p.stem}: no em dash, en dash or semicolon", not any(ch in text for ch in ("—", "–", ";")))
        if cj["type"] != "table":
            # residual categories ("Not specified", the computed "Other sectors") are not countries
            miss = [s["name"] for s in cj["data"]["series"]
                    if not s.get("iso3") and not s["name"].startswith(("Not specified", "Other sectors"))]
            check(f"{p.stem}: country series carry iso3", not miss, str(miss))
    tx = (HERE / "takeaways.md").read_text(encoding="utf-8")
    check("takeaways.md: no em dash, en dash or semicolon", not any(ch in tx for ch in ("—", "–", ";")))
    for row in ("6.1", "6.2", "6.3", "6.4", "6.5", "6.6", "6.7"):
        check(f"takeaways.md answers row {row}", f"| {row} " in tx)
    # reported zeros in the text: the mirror-data line and the page's line on gaps
    mline = next((ln for ln in tx.splitlines() if ln.startswith("- Mirror data:")), "")
    zk = [k for k, v in src["derived_flags_big3"].items() if v.get("zero_years") and v["confidential_years"]]
    check("takeaways.md: the mirror-data line keeps reported zeros apart from published figures",
          mline.count("reported as zero in") == len(zk), f"{len(zk)} economies with zero years")
    page = (ROOT / "content" / "s6.md").read_text(encoding="utf-8")
    gap_line = next((ln for ln in page.splitlines() if "an investor with no point was not listed separately" in ln), "")
    # tz: the trend's reported zeros, re-derived from the clean file above
    tz_names = [s["name"] for s in chart("s6-stock-source-trend")["data"]["series"] if s.get("iso3") in tz]
    check("content/s6.md: a gap means not listed, never 'or reported as zero', and the line names the trend's zeros",
          "or reported as zero" not in page and "or reported as zero" not in tx and bool(gap_line)
          and all(n in gap_line for n in tz_names)
          and all(str(y) in gap_line for ys in tz.values() for y in ys), gap_line[:80])
    # the site draws a '0' at the axis for a zero bar and a point at zero on a line, so no section 6 text may say a
    # zero shows no bar (the old by-source wording)
    hidden = ("shows no bar", "no bar either")
    texts = [(p.stem, " ".join(str(chart(p.stem).get(k, "")) for k in ("title", "subtitle", "note", "takeaway")))
             for p in sorted(CHARTS.glob("s6-*.json"))] + [("takeaways.md", tx), ("content/s6.md", page)]
    said = [name for name, t in texts if any(w in t.lower() for w in hidden)]
    check("no section 6 chart text, takeaways.md or content/s6.md says a zero shows no bar", not said, str(said))

    print(f"\n{fails} check(s) failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
