"""Rubric 3.4 and 3.5: major trading partners and geographic concentration.

Source: CEPII BACI HS02 V202601 (G1.5: BACI for partners). Senegal's partner
totals from trade_sen_partner_year.csv, peers' partner concentration from
trade_bilateral_totals.parquet. HHI = sum of squared partner shares (0 to 1).
Ranks: 1 = most diversified (lowest HHI), across every BACI exporter or importer
with flows that year, and across Sub-Saharan Africa (regions.csv). Senegal's own
2024 Comtrade partner report is shown as a cross-check series.
Run: .venv/bin/python analysis/s3/partners.py
"""
from __future__ import annotations

import json

import pandas as pd

import common as c

SCRIPT = "analysis/s3/partners.py"
TOP_N = 10
TRACK_N = 6  # partners followed over time
COMPARE_YEAR_OFFSET = 11  # compare the latest year with the one 11 years earlier (2024 vs 2013)
BN = 1e9
DOMINANT_SHARE = 50.0  # a partner "buys (or sells) mostly one product group" when its top sub-group is at least this share
INCOMPLETE_RATIO = 2 / 3  # a flow-year is flagged incomplete when its value or partner count is below this ratio of the year before
NUM_WORDS = {0: "none", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}


def num_word(n: int) -> str:
    return NUM_WORDS.get(int(n), str(n))


def join_and(items: list[str]) -> str:
    """'a', 'a and b', 'a, b and c'."""
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def hhi(shares: pd.Series) -> float:
    return float((shares ** 2).sum())


def partner_stats(df: pd.DataFrame, value: str) -> dict:
    """HHI, top-1 and top-2 shares, partner count for one country-year."""
    v = df[value]
    tot = v.sum()
    if tot <= 0:
        return {"hhi": None, "top1_share": None, "top2_share": None, "n_partners": 0}
    sh = (v / tot).sort_values(ascending=False)
    return {"hhi": hhi(sh), "top1_share": float(sh.iloc[0] * 100),
            "top2_share": float(sh.iloc[:2].sum() * 100), "n_partners": int((v > 0).sum()),
            "top1_iso3": df.loc[sh.index[0], "iso3_partner"] if "iso3_partner" in df.columns else None}


def main() -> dict:
    cnames = c.country_names()
    isos = c.peer_isos()
    peers_cfg = c.peers()

    p = pd.read_csv(c.CLEAN / "trade_sen_partner_year.csv")
    p = p[p["year"] >= c.START_YEAR].copy()
    latest = int(p["year"].max())
    compare_year = latest - COMPARE_YEAR_OFFSET
    tot = p.groupby("year")[["exports_kusd", "imports_kusd"]].sum()
    p["x_share"] = p["exports_kusd"] / p["year"].map(tot["exports_kusd"]) * 100
    p["m_share"] = p["imports_kusd"] / p["year"].map(tot["imports_kusd"]) * 100

    # ---- Comtrade 2024 partner totals (Senegal's own report), as a cross-check
    ct = pd.read_csv(c.CLEAN / "trade_sen_comtrade_preview.csv")
    bp = ct[ct["source_file"].str.contains("TOTAL_by_partner")].copy()
    ct_year = int(bp["year"].iloc[0])
    bp_x = bp[bp["flow"] == "export"].copy()
    bp_m = bp[bp["flow"] == "import"].copy()
    bp_x["share"] = bp_x["value_usd"] / bp_x["value_usd"].sum() * 100
    bp_m["share"] = bp_m["value_usd"] / bp_m["value_usd"].sum() * 100
    ct_x_share = dict(zip(bp_x["partner_iso3"], bp_x["share"]))
    ct_m_share = dict(zip(bp_m["partner_iso3"], bp_m["share"]))
    ct_x_val = dict(zip(bp_x["partner_iso3"], bp_x["value_usd"]))
    ct_m_val = dict(zip(bp_m["partner_iso3"], bp_m["value_usd"]))
    bunkers = bp_x[bp_x["partner"].str.lower().str.contains("bunker")]
    bunkers_share = float(bunkers["share"].sum()) if not bunkers.empty else 0.0

    def top_table(col_share: str, col_val: str, ct_share: dict, ct_val: dict) -> tuple[list[dict], list[list]]:
        lat = p[p["year"] == latest].nlargest(TOP_N, col_val)
        cmp_ = p[p["year"] == compare_year].set_index("partner_iso3")[col_share]
        rows, recs = [], []
        for _, r in lat.iterrows():
            iso = r["partner_iso3"]
            rec = {"iso3": iso, "name": r["partner_name"], "value_bn": float(r[col_val]) / 1e6,
                   "share_latest": float(r[col_share]), "share_compare": float(cmp_.get(iso, 0.0)),
                   "share_comtrade": float(ct_share.get(iso)) if iso in ct_share else None,
                   "value_comtrade_bn": float(ct_val.get(iso)) / BN if iso in ct_val else None}
            recs.append(rec)
            rows.append([rec["name"], iso, round(rec["value_bn"], 2), round(rec["share_latest"], 1),
                         round(rec["share_compare"], 1),
                         round(rec["share_comtrade"], 1) if rec["share_comtrade"] is not None else None,
                         round(rec["value_comtrade_bn"], 2) if rec["value_comtrade_bn"] is not None else None])
        return recs, rows

    top_x, _ = top_table("x_share", "exports_kusd", ct_x_share, ct_x_val)
    top_m, _ = top_table("m_share", "imports_kusd", ct_m_share, ct_m_val)
    top_x_total_share = float(sum(r["share_latest"] for r in top_x))
    top_m_total_share = float(sum(r["share_latest"] for r in top_m))

    # ---- which partner accounts for the largest piece of the BACI-minus-Comtrade import gap (computed, not assumed;
    # round 2 fix: the first version simply asserted China)
    pname = dict(zip(p["partner_iso3"], p["partner_name"]))
    ct_m_name = dict(zip(bp_m["partner_iso3"], bp_m["partner"]))
    baci_m_ct_year = p[p["year"] == ct_year].groupby("partner_iso3")["imports_kusd"].sum() * 1e3  # USD, the report's year
    gap_usd = {iso: float(baci_m_ct_year[iso]) - float(v) for iso, v in ct_m_val.items() if iso in baci_m_ct_year.index}
    import_gap = None
    if gap_usd:
        total_gap_usd = float(baci_m_ct_year.sum()) - float(sum(ct_m_val.values()))
        order = sorted(gap_usd, key=gap_usd.get, reverse=True)
        g1 = order[0]
        import_gap = {"year": ct_year, "largest_partner_iso3": g1, "largest_partner_name": pname.get(g1, ct_m_name.get(g1, g1)),
                      "largest_partner_gap_bn": gap_usd[g1] / BN, "total_gap_bn": total_gap_usd / BN,
                      "largest_partner_share_of_gap_pct": gap_usd[g1] / total_gap_usd * 100 if total_gap_usd else None,
                      "second_partner_iso3": order[1] if len(order) > 1 else None,
                      "second_partner_gap_bn": gap_usd[order[1]] / BN if len(order) > 1 else None,
                      "n_partners_compared": len(gap_usd)}
    # ---- does Senegal's own report rank its import sources the way BACI does? (checked, not assumed)
    ct_rankable = {k: v for k, v in ct_m_share.items() if k in pname}  # drops 'Areas, nes' style codes BACI does not carry
    ct_top5 = sorted(ct_rankable, key=ct_rankable.get, reverse=True)[:5]
    baci_top5 = [r["iso3"] for r in top_m[:5]]
    ranking_cmp = {"comtrade_top5_import_sources": ct_top5,
                   "comtrade_top5_import_names": [pname.get(i, ct_m_name.get(i, i)) for i in ct_top5],
                   "baci_top5_import_sources": baci_top5,
                   "same_top1": bool(ct_top5 and baci_top5 and ct_top5[0] == baci_top5[0]),
                   "same_top5_set": set(ct_top5) == set(baci_top5),
                   "same_top5_order": ct_top5 == baci_top5}

    # ---- partner shares over time for the top destinations
    track = [r["iso3"] for r in top_x[:TRACK_N]]
    years = sorted(p["year"].unique().tolist())
    track_series = []
    for iso in track:
        s = p[p["partner_iso3"] == iso].set_index("year")["x_share"].reindex(years).fillna(0.0)
        nm = p.loc[p["partner_iso3"] == iso, "partner_name"].iloc[0]
        track_series.append({"name": nm, "iso3": iso, "reporter_iso3": c.FOCUS,
                             "x": [int(y) for y in years], "y": s.tolist()})
    name_of = {s["iso3"]: s["name"] for s in track_series}
    # which partner was the top destination each year, and who rose or fell most
    top_by_year = p.sort_values(["year", "exports_kusd"], ascending=[True, False]).groupby("year").head(1)
    top_dest_years = top_by_year["partner_iso3"].value_counts().to_dict()
    changes = {s["iso3"]: s["y"][-1] - s["y"][0] for s in track_series}
    risers = sorted(changes, key=changes.get, reverse=True)[:2]
    fallers = [i for i in sorted(changes, key=changes.get) if changes[i] < 0][:1]

    def chg_txt(iso: str) -> str:
        s = next(t for t in track_series if t["iso3"] == iso)
        return f"{s['name']} from {c.fmt(s['y'][0])}% in {c.START_YEAR} to {c.fmt(s['y'][-1])}% in {latest}"

    # main products per partner in the latest year (share of trade with that partner)
    h_all = c.sen_hs6()
    h_all = h_all[h_all["year"] == latest].merge(c.product_groups()[["hs2", "sub_group"]], on="hs2", how="left")
    h_all["sub_group"] = h_all["sub_group"].fillna("Unclassified")
    partner_codes = dict(h_all[["partner_iso3", "partner_code"]].drop_duplicates().itertuples(index=False, name=None))

    def main_products(flow: str, iso_list: list[str]) -> dict:
        out = {}
        for iso in iso_list:
            x = h_all[(h_all["flow"] == flow) & (h_all["partner_iso3"] == iso)]
            tot = x["value_kusd"].sum()
            g = (x.groupby("sub_group")["value_kusd"].sum().sort_values(ascending=False) / tot * 100).head(2)
            out[iso] = [{"sub_group": k, "share_of_trade_with_partner": float(v)} for k, v in g.items()]
        return out

    def one_product_txt(prod: dict, names_map: dict, flow: str) -> str:
        """One sentence on which of the partners shown trade mostly one product group with Senegal, grouped by product.

        Replaces the ten-partner product list that used to sit in three chart notes (grade report item 2(d), fix
        F-20261126-4). A partner counts when its largest sub-group is at least DOMINANT_SHARE percent of the flow. The
        largest partner is described separately when its trade is spread. The full per-partner detail stays in the facts.
        """
        verb, prep, noun = ("buy", "exports to", "markets") if flow == "export" else ("sell", "imports from", "sources")
        groups: dict[str, list[tuple[str, float]]] = {}
        for iso in prod:
            top = prod[iso][0]
            if top["share_of_trade_with_partner"] >= DOMINANT_SHARE:
                groups.setdefault(top["sub_group"].lower(), []).append((names_map[iso], top["share_of_trade_with_partner"]))
        n = len(prod)
        if groups:
            k = sum(len(v) for v in groups.values())
            items = [f"{g} for " + join_and([f"{nm} ({c.fmt(sh, 0)}%)" for nm, sh in lst]) for g, lst in groups.items()]
            listed = items[0] if len(items) == 1 else ", ".join(items[:-1]) + ", and " + items[-1]
            txt = (f"{num_word(k).capitalize()} of the {num_word(n)} {noun} shown {verb} mostly one product group "
                   f"({latest}, share of {prep} that partner): {listed}.")
        else:
            txt = f"None of the {num_word(n)} {noun} shown {verb}s mostly one product group in {latest}."
        first = next(iter(prod))
        if prod[first][0]["share_of_trade_with_partner"] < DOMINANT_SHARE and len(prod[first]) > 1:
            a, b = prod[first][0], prod[first][1]
            txt += (f" {names_map[first]}, the largest, is spread across products: {a['sub_group'].lower()} "
                    f"{c.fmt(a['share_of_trade_with_partner'], 0)}% and {b['sub_group'].lower()} "
                    f"{c.fmt(b['share_of_trade_with_partner'], 0)}% of {prep} it.")
        return txt

    partner_products = main_products("export", track)
    dest_products = main_products("export", [r["iso3"] for r in top_x])
    source_products = main_products("import", [r["iso3"] for r in top_m])
    prod_txt = one_product_txt(partner_products, name_of, "export")
    dest_txt = one_product_txt(dest_products, {r["iso3"]: r["name"] for r in top_x}, "export")
    src_txt = one_product_txt(source_products, {r["iso3"]: r["name"] for r in top_m}, "import")

    # ---- regional blocs: share of exports and imports by destination group, 2003 to latest
    bf = peers_cfg["bloc_facts"]
    waemu = set(bf["WAEMU"]["members"]) - {c.FOCUS}
    ecowas_now = set(bf["ECOWAS"]["members"])
    aes_exits = {iso for iso, d in peers_cfg["countries"].items() if d.get("ecowas_exit")}
    ecowas_hist = (ecowas_now | aes_exits) - {c.FOCUS}  # all BACI years are before the Jan 2025 exits
    ssa = c.ssa_isos()

    def bloc_of(iso: str) -> str:
        if iso in waemu:
            return "WAEMU (customs and monetary union)"
        if iso in ecowas_hist:
            return "Other ECOWAS members (membership as of the data years)"
        if iso in ssa:
            return "Other Sub-Saharan Africa"
        return "Rest of the world"

    p["bloc"] = p["partner_iso3"].map(bloc_of)
    bloc_order = ["WAEMU (customs and monetary union)", "Other ECOWAS members (membership as of the data years)",
                  "Other Sub-Saharan Africa", "Rest of the world"]
    bx = p.groupby(["year", "bloc"])["x_share"].sum().unstack("bloc").reindex(columns=bloc_order).fillna(0.0)
    bm = p.groupby(["year", "bloc"])["m_share"].sum().unstack("bloc").reindex(columns=bloc_order).fillna(0.0)
    bloc_series = [{"name": b, "iso3": c.FOCUS, "x": [int(y) for y in bx.index], "y": bx[b].tolist()} for b in bloc_order]

    # ---- HHI for SEN and peers, plus ranks, from bilateral totals
    bl = pd.read_parquet(c.CLEAN / "trade_bilateral_totals.parquet")
    bl = bl[bl["year"] >= c.START_YEAR]

    def conc_by(role: str) -> pd.DataFrame:
        """HHI, top1, top2, n by country-year where role is 'exporter' or 'importer'."""
        me, other = (("exporter_iso3", "importer_iso3") if role == "exporter" else ("importer_iso3", "exporter_iso3"))
        g = bl.groupby(["year", me, other], as_index=False)["value_kusd"].sum()
        g["tot"] = g.groupby(["year", me])["value_kusd"].transform("sum")
        g["sh"] = g["value_kusd"] / g["tot"]
        g["sh2"] = g["sh"] ** 2
        out = g.groupby(["year", me]).agg(hhi=("sh2", "sum"), n_partners=("sh", "size"), tot_kusd=("tot", "first")).reset_index()
        g_sorted = g.sort_values(["year", me, "sh"], ascending=[True, True, False])
        top1 = g_sorted.groupby(["year", me]).head(1)[["year", me, other, "sh"]].rename(columns={other: "top1_iso3", "sh": "top1"})
        top2 = g_sorted.groupby(["year", me]).head(2).groupby(["year", me])["sh"].sum().rename("top2").reset_index()
        out = out.merge(top1, on=["year", me]).merge(top2, on=["year", me]).rename(columns={me: "iso3"})
        out["top1"] *= 100
        out["top2"] *= 100
        return out

    cx = conc_by("exporter")
    cm = conc_by("importer")

    # completeness of the latest BACI year for each peer, by flow. Partner reports for the newest year arrive late, so a
    # flow is flagged when its latest value or its partner count is below INCOMPLETE_RATIO of the year before. The earlier
    # rule looked only at the export value and so missed Ghana's 2024 imports, whose partner count halved while the value
    # held up (verify report, fix F-20261126-4). Mali's 2024 exports are still caught by the value test.
    def flow_completeness(conc: pd.DataFrame, iso: str) -> dict:
        s = conc[conc["iso3"] == iso].set_index("year")
        v1, v0 = float(s["tot_kusd"].get(latest, 0.0)), float(s["tot_kusd"].get(latest - 1, 0.0))
        n1, n0 = int(s["n_partners"].get(latest, 0)), int(s["n_partners"].get(latest - 1, 0))
        vr = v1 / v0 if v0 else None
        nr = n1 / n0 if n0 else None
        return {"value_latest_bn": v1 / 1e6, "value_prev_bn": v0 / 1e6, "value_ratio_latest_to_prev": vr,
                "partners_latest": n1, "partners_prev": n0, "partners_ratio_latest_to_prev": nr,
                "flag_value": bool(vr is not None and vr < INCOMPLETE_RATIO),
                "flag_partners": bool(nr is not None and nr < INCOMPLETE_RATIO)}

    completeness = {}
    for iso in isos:
        ex_c, im_c = flow_completeness(cx, iso), flow_completeness(cm, iso)
        completeness[iso] = {"exports": ex_c, "imports": im_c,
                             "flagged": ex_c["flag_value"] or ex_c["flag_partners"] or im_c["flag_value"] or im_c["flag_partners"]}
    incomplete = [iso for iso in isos if completeness[iso]["flagged"]]

    def rule_count(conc: pd.DataFrame) -> tuple[int, int]:
        """(flagged, compared): how many World Bank economies with flows in both years the same rule flags."""
        econ = set(c.economies()["iso3"])
        w = (conc[conc["year"].isin([latest - 1, latest]) & conc["iso3"].isin(econ)]
             .pivot(index="iso3", columns="year", values=["tot_kusd", "n_partners"]).dropna())
        vr = w[("tot_kusd", latest)] / w[("tot_kusd", latest - 1)]
        nr = w[("n_partners", latest)] / w[("n_partners", latest - 1)]
        return int(((vr < INCOMPLETE_RATIO) | (nr < INCOMPLETE_RATIO)).sum()), int(len(w))

    flagged_x, compared_x = rule_count(cx)
    flagged_m, compared_m = rule_count(cm)
    incomplete_rule = {"threshold_ratio": INCOMPLETE_RATIO, "flagged_exporters": flagged_x, "compared_exporters": compared_x,
                       "flagged_importers": flagged_m, "compared_importers": compared_m}

    def evidence(iso: str) -> str:
        bits = []
        for flow, word in (("exports", "export"), ("imports", "import")):
            fc = completeness[iso][flow]
            if fc["flag_value"]:
                bits.append(f"{flow} are {c.fmt(fc['value_ratio_latest_to_prev'] * 100, 0)}% of their {latest - 1} value")
            if fc["flag_partners"]:
                bits.append(f"{word} partners fell from {fc['partners_prev']} to {fc['partners_latest']}")
        return f"{cnames.get(iso, iso)}'s " + " and ".join(bits)

    incomplete_txt = ""
    if incomplete:
        whose = " and ".join(f"{cnames.get(i, i)}'s" for i in incomplete)
        their = "their" if len(incomplete) > 1 else "its"
        incomplete_txt = (f"{whose} {latest} BACI data look incomplete, so {their} {latest} concentration figures are unreliable: "
                          + ", and ".join(evidence(i) for i in incomplete)
                          + f". A flow is flagged when its {latest} value or partner count is below two thirds of {latest - 1}, "
                          f"which is the case for {flagged_x} of the {compared_x} ranked exporters and {flagged_m} of the {compared_m} "
                          f"ranked importers with flows in both years (partner reports for {latest} are still arriving).")

    # consistency: SEN export HHI from bilateral totals equals the one from the partner file
    sen_p = p[p["year"] == latest]
    hhi_from_partner_file = hhi(sen_p["exports_kusd"] / sen_p["exports_kusd"].sum())
    hhi_from_bilateral = float(cx[(cx["iso3"] == c.FOCUS) & (cx["year"] == latest)]["hhi"].iloc[0])
    consistency = abs(hhi_from_partner_file - hhi_from_bilateral)

    def rank_table(conc: pd.DataFrame, year: int) -> tuple[dict, pd.Series, int]:
        v_all = conc[conc["year"] == year].set_index("iso3")["hhi"]
        # rank only World Bank economies (common.economies: not an aggregate and assigned to a World Bank region).
        # BACI codes for territories without a World Bank region and 'not elsewhere specified' areas are dropped.
        # Lowest HHI = 1. Also returns how many BACI codes the rule dropped that year.
        econ = set(c.economies()["iso3"])
        v = v_all[v_all.index.isin(econ)]
        return {iso: c.rank_of(v, iso, ascending=True) for iso in isos if iso in v.index}, v, int(len(v_all) - len(v))

    rx, vx, dropped_x = rank_table(cx, latest)
    rm, vm, dropped_m = rank_table(cm, latest)
    rx_prev, _, _ = rank_table(cx, compare_year)
    rx_prev1, _, _ = rank_table(cx, latest - 1)
    rm_prev1, _, _ = rank_table(cm, latest - 1)

    def series_hhi(conc: pd.DataFrame) -> list[dict]:
        out = []
        for iso in isos:
            s = conc[conc["iso3"] == iso].sort_values("year")
            out.append({"name": cnames.get(iso, iso), "iso3": iso, "x": s["year"].astype(int).tolist(), "y": s["hhi"].tolist()})
        return out

    def row(conc: pd.DataFrame, iso: str, year: int) -> dict:
        r = conc[(conc["iso3"] == iso) & (conc["year"] == year)].iloc[0]
        return {"hhi": float(r["hhi"]), "top1_iso3": r["top1_iso3"], "top1_name": cnames.get(r["top1_iso3"], r["top1_iso3"]),
                "top1_share": float(r["top1"]), "top2_share": float(r["top2"]), "n_partners": int(r["n_partners"]),
                "effective_partners": float(1 / r["hhi"])}

    conc_facts = {}
    for iso in isos:
        conc_facts[iso] = {"exports": row(cx, iso, latest), "imports": row(cm, iso, latest),
                           "exports_compare": row(cx, iso, compare_year), "exports_prev_year": row(cx, iso, latest - 1),
                           "rank_exports": rx.get(iso), "rank_imports": rm.get(iso), "rank_exports_compare": rx_prev.get(iso),
                           "rank_exports_prev_year": rx_prev1.get(iso), "rank_imports_prev_year": rm_prev1.get(iso)}
    sen_x_hist = cx[cx["iso3"] == c.FOCUS].set_index("year")["hhi"]

    facts = {
        "latest_year": latest, "compare_year": compare_year, "comtrade_year": ct_year,
        "top_exports": top_x, "top_imports": top_m,
        "top10_export_share": top_x_total_share, "top10_import_share": top_m_total_share,
        "bunkers_share_comtrade_exports": bunkers_share,
        "import_gap_vs_comtrade": import_gap,
        "comtrade_vs_baci_import_ranking": ranking_cmp,
        "top_destination_years": {i: int(n) for i, n in top_dest_years.items()},
        "tracked_partner_change_points": changes,
        "partner_top_products": partner_products,
        "import_source_top_products": source_products,
        "partner_codes": {k: int(v) for k, v in partner_codes.items() if k in {"NIC", "NGA"}},
        "completeness_latest_year": completeness,
        "incomplete_peers_latest_year": incomplete,
        "incomplete_rule": incomplete_rule,
        "destination_top_products": dest_products,
        "bloc_export_shares": {str(y): {b: float(bx.loc[y, b]) for b in bloc_order} for y in [years[0], compare_year, latest]},
        "bloc_import_shares": {str(y): {b: float(bm.loc[y, b]) for b in bloc_order} for y in [years[0], compare_year, latest]},
        "concentration": conc_facts,
        "sen_export_hhi_max_year": int(sen_x_hist.idxmax()), "sen_export_hhi_max": float(sen_x_hist.max()),
        "sen_export_hhi_min_year": int(sen_x_hist.idxmin()), "sen_export_hhi_min": float(sen_x_hist.min()),
        "median_export_hhi_ranked": float(vx.median()), "median_import_hhi_ranked": float(vm.median()),
        "median_export_hhi_ssa": float(vx[vx.index.isin(ssa)].median()),
        "ranked_economies_latest": {"exports": int(len(vx)), "imports": int(len(vm)),
                                    "baci_codes_dropped_exports": dropped_x, "baci_codes_dropped_imports": dropped_m},
        "hhi_consistency_gap": consistency,
    }

    src_baci = c.baci_source()
    src_reg = c.regions_source()
    src_ct_x = c.comtrade_source("T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_X.json", "exports by partner 2024")
    src_ct_m = c.comtrade_source("T1.2_comtrade_preview_SEN_2024_TOTAL_by_partner_M.json", "imports by partner 2024")
    base_note = (f"CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. {latest} is the least "
                 "complete BACI year. ")

    # --- top export destinations bar
    def bar_series(recs: list[dict], flow_label: str) -> list[dict]:
        xs = [r["name"] for r in recs]
        return [
            {"name": f"BACI {latest}", "iso3": c.FOCUS, "x": xs, "x_iso3": [r["iso3"] for r in recs], "y": [r["share_latest"] for r in recs]},
            {"name": f"BACI {compare_year}", "iso3": c.FOCUS, "x": xs, "x_iso3": [r["iso3"] for r in recs], "y": [r["share_compare"] for r in recs]},
            {"name": f"Senegal's own report {ct_year} (Comtrade)", "iso3": c.FOCUS, "x": xs, "x_iso3": [r["iso3"] for r in recs],
             "y": [r["share_comtrade"] for r in recs]},
        ]

    t1, t2 = top_x[0], top_x[1]
    c.write_chart({
        "id": "s3-export-partners",
        "title": f"Where Senegal's exports go: top {TOP_N} destinations in {latest}, share of goods exports",
        "type": "bar",
        "x_label": "Partner (ranked by BACI exports in the latest year)",
        "y_label": "Share of Senegal's goods exports, %",
        "units": "percent of goods exports",
        "data": {"series": bar_series(top_x, "exports")},
        "sources": [src_baci, src_ct_x],
        "note": base_note + (f"The third series is Senegal's own customs report to UN Comtrade for {ct_year}, which also books "
                             f"{c.fmt(bunkers_share)}% of exports as 'bunkers' (fuel sold to foreign ships and planes), a category "
                             f"no partner records as an import. {dest_txt}"),
        "takeaway": (f"The top {TOP_N} destinations took {c.fmt(top_x_total_share)}% of Senegal's goods exports in {latest}. "
                     f"{t1['name']} led with {c.fmt(t1['share_latest'])}% (vs {c.fmt(t1['share_compare'])}% in {compare_year}), then "
                     f"{t2['name']} with {c.fmt(t2['share_latest'])}% (vs {c.fmt(t2['share_compare'])}%)."),
        "rubric_rows": ["3.4"],
        "script": SCRIPT,
    })

    m1, m2 = top_m[0], top_m[1]
    china = next((r for r in top_m if r["iso3"] == "CHN"), None)
    china_txt = ""
    if china and china["share_comtrade"] is not None:
        china_txt = (f" China is {c.fmt(china['share_latest'])}% of imports in BACI but {c.fmt(china['share_comtrade'])}% in Senegal's own "
                     f"report ({c.fmt(china['value_bn'], 2)} vs {c.fmt(china['value_comtrade_bn'], 2)} billion USD).")
    if import_gap:
        china_txt += (f" The largest single piece of the gap between BACI and Senegal's own {ct_year} import report is "
                      f"{import_gap['largest_partner_name']}: {c.fmt(import_gap['largest_partner_gap_bn'], 2)} of the "
                      f"{c.fmt(import_gap['total_gap_bn'], 2)} billion USD total, or "
                      f"{c.fmt(import_gap['largest_partner_share_of_gap_pct'], 0)}%.")
    c.write_chart({
        "id": "s3-import-partners",
        "title": f"Where Senegal's imports come from: top {TOP_N} sources in {latest}, share of goods imports",
        "type": "bar",
        "x_label": "Partner (ranked by BACI imports in the latest year)",
        "y_label": "Share of Senegal's goods imports, %",
        "units": "percent of goods imports",
        "data": {"series": bar_series(top_m, "imports")},
        "sources": [src_baci, src_ct_m],
        "note": base_note + ("BACI import values come mostly from partners' export reports and exceed Senegal's customs figures "
                             f"(see the data-quality chart). The third series is Senegal's own {ct_year} report to UN Comtrade "
                             f"(imports CIF), so shares, not levels, are the fair comparison. {src_txt}"),
        "takeaway": (f"The top {TOP_N} sources supplied {c.fmt(top_m_total_share)}% of imports in {latest}. {m1['name']} led with "
                     f"{c.fmt(m1['share_latest'])}% (vs {c.fmt(m1['share_compare'])}% in {compare_year}), then {m2['name']} with "
                     f"{c.fmt(m2['share_latest'])}%." + china_txt),
        "rubric_rows": ["3.4"],
        "script": SCRIPT,
    })

    # --- partner shares over time
    c.write_chart({
        "id": "s3-partner-shares",
        "title": f"Share of Senegal's goods exports going to its top {TRACK_N} destinations of {latest}, {c.START_YEAR} to {latest}",
        "type": "line",
        "x_label": "Year",
        "y_label": "Share of Senegal's goods exports, %",
        "units": "percent of goods exports",
        "data": {"series": track_series},
        "sources": [src_baci],
        "note": base_note + (f"Series are partner countries of Senegal (iso3 = the partner). {prod_txt}"),
        "takeaway": (f"{track_series[0]['name']} was the top destination in {top_dest_years.get(track[0], 0)} of the {len(years)} years "
                     f"and took {c.fmt(track_series[0]['y'][-1])}% of exports in {latest}. Shares rose most for "
                     + " and ".join(chg_txt(i) for i in risers) + "."
                     + (f" The biggest fall was {chg_txt(fallers[0])}." if fallers else "")),
        "rubric_rows": ["3.4", "3.5"],
        "script": SCRIPT,
    })

    # --- bloc shares
    bxl, bx0 = facts["bloc_export_shares"][str(latest)], facts["bloc_export_shares"][str(years[0])]
    bml = facts["bloc_import_shares"][str(latest)]
    c.write_chart({
        "id": "s3-export-destinations-blocs",
        "title": f"Senegal's goods exports by destination bloc, {c.START_YEAR} to {latest}",
        "type": "stacked_bar",
        "x_label": "Year",
        "y_label": "Share of Senegal's goods exports, %",
        "units": "percent of goods exports",
        "data": {"series": bloc_series},
        "sources": [src_baci, src_reg],
        "note": base_note + ("WAEMU = the seven other members of the West African Economic and Monetary Union (membership list "
                             "from the BCEAO). ECOWAS uses membership as of the data years, so Burkina Faso, Mali and Niger count as "
                             "ECOWAS members through 2024 (they left on 29 January 2025, after the last BACI year). Sub-Saharan "
                             "Africa follows the World Bank region list."),
        "takeaway": (f"In {latest}, {c.fmt(bxl[bloc_order[0]])}% of Senegal's goods exports went to WAEMU partners and "
                     f"{c.fmt(bxl[bloc_order[0]] + bxl[bloc_order[1]])}% to ECOWAS as a whole, against "
                     f"{c.fmt(bx0[bloc_order[0]] + bx0[bloc_order[1]])}% in {years[0]}. Imports are the mirror image: only "
                     f"{c.fmt(bml[bloc_order[0]] + bml[bloc_order[1]])}% of imports came from ECOWAS in {latest}."),
        "rubric_rows": ["3.4"],
        "script": SCRIPT,
    })

    # --- HHI lines
    sen_c = conc_facts[c.FOCUS]
    def rank_txt(r: dict | None, what: str) -> str:
        if not r:
            return ""
        return (f"Senegal's {what} concentration ranks {r['global']} of {r['global_n']} economies worldwide and {r['regional']} of "
                f"{r['regional_n']} in Sub-Saharan Africa (1 = most diversified).")

    c.write_chart({
        "id": "s3-partner-hhi-exports",
        "title": f"Export partner concentration (HHI), Senegal vs peers, {c.START_YEAR} to {latest}",
        "type": "line",
        "x_label": "Year",
        "y_label": "Herfindahl-Hirschman index of export destinations (0 = fully spread, 1 = one partner)",
        "units": "index, 0 to 1",
        "peer_switcher": True,
        "data": {"series": series_hhi(cx)},
        "rank": {"global": sen_c["rank_exports"]["global"], "global_n": sen_c["rank_exports"]["global_n"],
                 "regional": sen_c["rank_exports"]["regional"], "regional_n": sen_c["rank_exports"]["regional_n"],
                 "year": latest, "index": "Export partner HHI, 1 = most diversified"},
        "sources": [src_baci, src_reg],
        "note": base_note + ("HHI = sum over partners of (partner share of exports) squared. 1 / HHI is the 'effective number' of "
                             "equally sized partners. Ranks cover every World Bank economy that exported in BACI that year: "
                             f"{facts['ranked_economies_latest']['exports']} economies in {latest}, after dropping "
                             f"{facts['ranked_economies_latest']['baci_codes_dropped_exports']} BACI exporter codes that are not World Bank "
                             "economies (territories without a World Bank region and areas not elsewhere specified). Sub-Saharan Africa "
                             "membership follows the World Bank region list. "
                             f"Median HHI of ranked economies in {latest}: {c.fmt(facts['median_export_hhi_ranked'], 3)}. In {latest - 1} "
                             f"Senegal ranked {sen_c['rank_exports_prev_year']['global']} of {sen_c['rank_exports_prev_year']['global_n']} "
                             f"worldwide and {sen_c['rank_exports_prev_year']['regional']} of {sen_c['rank_exports_prev_year']['regional_n']} "
                             f"in Sub-Saharan Africa. {incomplete_txt}").strip(),
        "takeaway": (f"Senegal's export HHI was {c.fmt(sen_c['exports']['hhi'], 3)} in {latest}, equal to about "
                     f"{c.fmt(sen_c['exports']['effective_partners'])} equal-sized partners, with the top destination at "
                     f"{c.fmt(sen_c['exports']['top1_share'])}% and the top two at {c.fmt(sen_c['exports']['top2_share'])}%. "
                     + rank_txt(sen_c["rank_exports"], "export")),
        "rubric_rows": ["3.5", "G2"],
        "script": SCRIPT,
    })

    c.write_chart({
        "id": "s3-partner-hhi-imports",
        "title": f"Import partner concentration (HHI), Senegal vs peers, {c.START_YEAR} to {latest}",
        "type": "line",
        "x_label": "Year",
        "y_label": "Herfindahl-Hirschman index of import sources (0 = fully spread, 1 = one partner)",
        "units": "index, 0 to 1",
        "peer_switcher": True,
        "data": {"series": series_hhi(cm)},
        "rank": {"global": sen_c["rank_imports"]["global"], "global_n": sen_c["rank_imports"]["global_n"],
                 "regional": sen_c["rank_imports"]["regional"], "regional_n": sen_c["rank_imports"]["regional_n"],
                 "year": latest, "index": "Import partner HHI, 1 = most diversified"},
        "sources": [src_baci, src_reg],
        "note": base_note + ("HHI = sum over partners of (partner share of imports) squared, BACI import values (partner-based). "
                             "Ranks cover every World Bank economy that imported in BACI that year: "
                             f"{facts['ranked_economies_latest']['imports']} economies in {latest}, after dropping "
                             f"{facts['ranked_economies_latest']['baci_codes_dropped_imports']} BACI importer codes that are not World Bank "
                             "economies (territories without a World Bank region and areas not elsewhere specified). "
                             f"Median HHI of ranked economies in {latest}: {c.fmt(facts['median_import_hhi_ranked'], 3)}. In {latest - 1} "
                             f"Senegal ranked {sen_c['rank_imports_prev_year']['global']} of {sen_c['rank_imports_prev_year']['global_n']} "
                             f"worldwide and {sen_c['rank_imports_prev_year']['regional']} of {sen_c['rank_imports_prev_year']['regional_n']} "
                             f"in Sub-Saharan Africa. {incomplete_txt}").strip(),
        "takeaway": (f"Senegal's import HHI was {c.fmt(sen_c['imports']['hhi'], 3)} in {latest}, about "
                     f"{c.fmt(sen_c['imports']['effective_partners'])} equal-sized suppliers. The top source "
                     f"({sen_c['imports']['top1_name']}) was {c.fmt(sen_c['imports']['top1_share'])}% of imports. "
                     + rank_txt(sen_c["rank_imports"], "import")),
        "rubric_rows": ["3.5", "G2"],
        "script": SCRIPT,
    })

    # --- concentration table
    rows = []
    for iso in isos:
        f_ = conc_facts[iso]
        e, m = f_["exports"], f_["imports"]
        flag = f" ({latest} data incomplete, see note)" if completeness[iso]["flagged"] else ""
        rows.append([cnames.get(iso, iso) + flag, iso, latest,
                     round(e["hhi"], 3), e["top1_name"], round(e["top1_share"], 1), round(e["top2_share"], 1), e["n_partners"],
                     f"{f_['rank_exports']['global']} of {f_['rank_exports']['global_n']}",
                     f"{f_['rank_exports']['regional']} of {f_['rank_exports']['regional_n']}",
                     round(m["hhi"], 3), m["top1_name"], round(m["top1_share"], 1), m["n_partners"],
                     f"{f_['rank_imports']['global']} of {f_['rank_imports']['global_n']}",
                     f"{f_['rank_imports']['regional']} of {f_['rank_imports']['regional_n']}"])
    rows.append(["Median of ranked economies", "-", latest, round(facts["median_export_hhi_ranked"], 3), "-", None, None, None, "-", "-",
                 round(facts["median_import_hhi_ranked"], 3), "-", None, None, "-", "-"])
    top1x = sen_c["exports"]
    depends = ("Senegal does not depend on one or two partners" if top1x["top2_share"] < 50 else
               "Senegal depends heavily on its top two partners")
    c.write_chart({
        "id": "s3-concentration-table",
        "title": f"Does Senegal depend on one or two partners? Concentration measures, {latest}",
        "type": "table",
        "units": "HHI (0 to 1), percent shares, counts and ranks",
        "data": {"columns": ["Economy", "ISO3", "Year", "Export HHI", "Top export partner", "Top-1 share of exports, %",
                             "Top-2 share of exports, %", "Export partners (count)", "Export HHI global rank (of N, 1 = most diversified)",
                             "Export HHI Sub-Saharan Africa rank (of N)", "Import HHI", "Top import source", "Top-1 share of imports, %",
                             "Import partners (count)", "Import HHI global rank (of N)", "Import HHI Sub-Saharan Africa rank (of N)"],
                 "rows": rows},
        "sources": [src_baci, src_reg],
        "note": base_note + ("HHI = sum of squared partner shares. Ranks: 1 = lowest HHI among World Bank economies with BACI flows "
                             f"that year ({facts['ranked_economies_latest']['exports']} exporters and "
                             f"{facts['ranked_economies_latest']['imports']} importers in {latest}, after dropping BACI codes that are not "
                             f"World Bank economies). Senegal's export HHI peaked at {c.fmt(facts['sen_export_hhi_max'], 3)} in "
                             f"{facts['sen_export_hhi_max_year']} and was lowest at {c.fmt(facts['sen_export_hhi_min'], 3)} in "
                             f"{facts['sen_export_hhi_min_year']}. In {latest - 1} Senegal's export HHI was "
                             f"{c.fmt(sen_c['exports_prev_year']['hhi'], 3)}, rank {sen_c['rank_exports_prev_year']['global']} of "
                             f"{sen_c['rank_exports_prev_year']['global_n']} worldwide and {sen_c['rank_exports_prev_year']['regional']} of "
                             f"{sen_c['rank_exports_prev_year']['regional_n']} in Sub-Saharan Africa. {incomplete_txt}").strip(),
        "takeaway": (f"{depends}: its top destination ({top1x['top1_name']}) took {c.fmt(top1x['top1_share'])}% of exports and the top two "
                     f"{c.fmt(top1x['top2_share'])}% in {latest}, and its export HHI of {c.fmt(top1x['hhi'], 3)} ranks "
                     f"{sen_c['rank_exports']['global']} of {sen_c['rank_exports']['global_n']} worldwide and "
                     f"{sen_c['rank_exports']['regional']} of {sen_c['rank_exports']['regional_n']} in Sub-Saharan Africa. "
                     + " ".join(f"{cnames.get(i, i)}{f' ({latest} data incomplete)' if completeness[i]['flagged'] else ''}: HHI "
                                f"{c.fmt(conc_facts[i]['exports']['hhi'], 3)}, top partner {conc_facts[i]['exports']['top1_name']} "
                                f"{c.fmt(conc_facts[i]['exports']['top1_share'])}%." for i in isos[1:])),
        "rubric_rows": ["3.5", "G2"],
        "script": SCRIPT,
    })

    c.write_facts("partners", facts)
    return facts


if __name__ == "__main__":
    f = main()
    print("partners:", f["latest_year"], "SEN export HHI", round(f["concentration"]["SEN"]["exports"]["hhi"], 4),
          "rank", f["concentration"]["SEN"]["rank_exports"], "consistency", f["hhi_consistency_gap"])
    print(json.dumps(f["top_exports"][:3], indent=1))
