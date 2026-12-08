"""Rubric 3.3 and 3.6: export and import structure by product, and the 20-year shift.

Source: CEPII BACI HS02 V202601 (G1.5: BACI for product mix), Senegal series from
2003 (2002 incomplete). Product groups from config/product_groups.csv
(broad_group, sub_group, wits_sector, commodity_or_manufacture; the hs_section
columns are not used, G1.9). Fuels add the Comtrade 2025 point, Senegal's own
report, kept in its own series. Peers' composition from trade_world_hs2.parquet.
Run: .venv/bin/python analysis/s3/structure.py
"""
from __future__ import annotations

import calendar

import pandas as pd

import common as c

SCRIPT = "analysis/s3/structure.py"
SNAP_YEARS = [2003, 2013, 2024]  # start, middle, latest BACI year
TOP_N = 10
GROUP_ORDER = ["Agriculture and food", "Fish", "Fuels and mining", "Chemicals", "Manufacturing", "Other"]
BN = 1e9
MN = 1e6


def shares_by(df: pd.DataFrame, key: str, value: str = "value_kusd") -> pd.DataFrame:
    """Share (%) of each key within each year."""
    g = df.groupby(["year", key], as_index=False)[value].sum()
    tot = g.groupby("year")[value].transform("sum")
    g["share"] = g[value] / tot * 100
    return g


def stacked(g: pd.DataFrame, key: str, order: list[str], iso3: str) -> list[dict]:
    years = sorted(g["year"].unique().tolist())
    out = []
    for k in order:
        sub = g[g[key] == k].set_index("year")["share"].reindex(years).fillna(0.0)
        out.append({"name": k, "iso3": iso3, "x": [int(y) for y in years], "y": sub.tolist()})
    return out


def main() -> dict:
    pg = c.product_groups()
    # HS4 labels: the official HS 2002 heading names from UN Comtrade's classification list (data/clean/hs_names.csv,
    # fix F-20261126-4), shortened mechanically by common.short_heading_name. Where a heading name has several parts,
    # the part kept is the one covering the heading's largest six-digit line in Senegal's trade that year (matched on
    # its CEPII description), so HS 2809 reads "Phosphoric acid" rather than "Diphosphorus pentaoxide". Before this fix
    # the tables showed config sub-groups ("Vegetable products" for rice, groundnuts and wheat), which the grade report flagged.
    names_hs = c.hs_names()
    is_heading = names_hs["level"] == "4"
    heading_name = dict(zip(names_hs.loc[is_heading, "code"], names_hs.loc[is_heading, "name"]))
    hs6_desc = dict(zip(names_hs["code"], names_hs["name_cepii_baci"]))

    def hs4_label(hs4: str, flow_year: pd.DataFrame) -> str:
        """Short official name of a heading. flow_year is the one-flow, one-year frame used to find its largest six-digit line."""
        full = heading_name.get(str(hs4))
        if not full:
            raise KeyError(f"HS heading {hs4} has no name in data/clean/hs_names.csv (rebuild it with analysis/s3/build_hs_names.py)")
        by6 = flow_year.loc[flow_year["hs4"] == hs4].groupby("hs6")["value_kusd"].sum()
        lead = str(by6.idxmax()) if len(by6) else None
        return c.short_heading_name(full, hs6_desc.get(lead) if lead else None)

    h = c.sen_hs6()
    h = h[h["year"] >= c.START_YEAR].copy()
    h = h.merge(pg, on="hs2", how="left")
    unmatched = h.loc[h["broad_group"].isna(), "hs2"].unique().tolist()
    h["broad_group"] = h["broad_group"].fillna("Other")
    h["sub_group"] = h["sub_group"].fillna("Unclassified chapter")
    h["commodity_or_manufacture"] = h["commodity_or_manufacture"].fillna("Manufactures")

    ex = h[h["flow"] == "export"]
    im = h[h["flow"] == "import"]
    latest = int(h["year"].max())
    snap = [y for y in SNAP_YEARS if y <= latest]

    # ---- shares by broad group
    ex_bg = shares_by(ex, "broad_group")
    im_bg = shares_by(im, "broad_group")

    def snap_shares(g: pd.DataFrame, key: str) -> dict:
        # Full precision. Shares used to be stored rounded to 2 decimals and then printed to 1, which
        # turned 13.4543 into 13.4 and 12.0498 into 12.1 (T3.4, round 5). Text rounds once, in fmt().
        return {str(y): {r[key]: float(r["share"]) for _, r in g[g["year"] == y].iterrows()} for y in snap}

    # fuels split out of 'Fuels and mining' for the composition table
    h["group_detail"] = h["broad_group"]
    h.loc[(h["broad_group"] == "Fuels and mining") & (h["hs2"] == "27"), "group_detail"] = "Fuels (HS 27)"
    h.loc[(h["broad_group"] == "Fuels and mining") & (h["hs2"] != "27"), "group_detail"] = "Mining excluding fuels (gold, phosphates, cement, ores)"
    ex2 = h[h["flow"] == "export"]
    im2 = h[h["flow"] == "import"]
    ex_det = shares_by(ex2, "group_detail")
    im_det = shares_by(im2, "group_detail")
    ex_cm = shares_by(ex2, "commodity_or_manufacture")
    im_cm = shares_by(im2, "commodity_or_manufacture")
    ex_sub = shares_by(ex2, "sub_group")

    # ---- totals in USD
    tot = h.groupby(["year", "flow"])["value_kusd"].sum().unstack("flow") * 1e3
    ex_total_latest = float(tot.loc[latest, "export"])
    im_total_latest = float(tot.loc[latest, "import"])

    # ---- top HS4 products in the latest year, with earlier shares
    def top_products(df: pd.DataFrame) -> list[list]:
        by4 = df.groupby(["year", "hs4", "hs2"], as_index=False)["value_kusd"].sum()
        by4["share"] = by4["value_kusd"] / by4.groupby("year")["value_kusd"].transform("sum") * 100
        top = by4[by4["year"] == latest].nlargest(TOP_N, "value_kusd")
        d_latest = df[df["year"] == latest]
        rows = []
        for _, r in top.iterrows():
            hist = {y: by4[(by4["year"] == y) & (by4["hs4"] == r["hs4"])]["share"].sum() for y in snap}
            chap = pg.loc[pg["hs2"] == r["hs2"]]
            broad = chap["broad_group"].iloc[0] if not chap.empty else "Other"
            # full precision here, rounded once for the table display (display_rows) and once in text (fmt)
            rows.append([r["hs4"], hs4_label(r["hs4"], d_latest), broad, float(r["value_kusd"]) / 1e3,
                         *[float(hist[y]) for y in snap]])
        return rows

    def display_rows(rows: list[list]) -> list[list]:
        """Table copy of the top-product rows: million USD to 1 decimal, shares to 2 decimals."""
        return [row[:3] + [round(row[3], 1)] + [round(v, 2) for v in row[4:]] for row in rows]

    top_ex = top_products(ex)
    top_im = top_products(im)
    top_ex_share_latest = float(sum(r[4 + len(snap) - 1] for r in top_ex))
    top_im_share_latest = float(sum(r[4 + len(snap) - 1] for r in top_im))

    # ---- the single largest HS4 heading in each snapshot year, over ALL headings that year
    # (round 2 fix: the text had taken the max 2003 share among the latest year's top 10, which is not the same thing)
    def leading_heading(df: pd.DataFrame, year: int) -> list:
        d_year = df[df["year"] == year]
        by4 = d_year.groupby(["hs4", "hs2"], as_index=False)["value_kusd"].sum()
        by4["share"] = by4["value_kusd"] / by4["value_kusd"].sum() * 100
        r = by4.nlargest(1, "value_kusd").iloc[0]
        return [str(r["hs4"]), hs4_label(str(r["hs4"]), d_year), float(r["share"])]

    leading_ex = {str(y): leading_heading(ex, y) for y in snap}
    leading_im = {str(y): leading_heading(im, y) for y in snap}

    # ---- commodity vs manufactures for SEN and peers (world HS2 file, exports only)
    w = pd.read_parquet(c.CLEAN / "trade_world_hs2.parquet")
    isos = c.peer_isos()
    w = w[(w["exporter_iso3"].isin(isos)) & (~w["is_world_total"]) & (w["year"] >= c.START_YEAR)]
    w = w.merge(pg[["hs2", "hs2_name", "sub_group", "commodity_or_manufacture", "broad_group"]], on="hs2", how="left")
    w["commodity_or_manufacture"] = w["commodity_or_manufacture"].fillna("Manufactures")
    w["sub_group"] = w["sub_group"].fillna("Unclassified chapter")
    w["hs2_name"] = w["hs2_name"].fillna("Unclassified chapter").astype(str).str.split(";").str[0].str.strip()
    wm = w.groupby(["exporter_iso3", "year", "commodity_or_manufacture"], as_index=False)["export_value_kusd"].sum()
    wm["share"] = wm["export_value_kusd"] / wm.groupby(["exporter_iso3", "year"])["export_value_kusd"].transform("sum") * 100
    manuf = wm[wm["commodity_or_manufacture"] == "Manufactures"]

    # Which single chapter drives each economy's 'manufactures' share in the first snapshot year? The whole-chapter rule
    # counts HS 52 (cotton, raw fibre included) as a manufacture, so a cotton exporter with little else recorded looks
    # manufacturing-heavy. Flag any economy where one 'manufactures' chapter is at least ARTEFACT_SHARE percent of its
    # exports that year, and record its gold (HS 71) share by snapshot year so the note can say how much gold BACI carries.
    ARTEFACT_SHARE = 50.0
    manuf_top_chapter_first = {}
    for iso in isos:
        wi = w[(w["exporter_iso3"] == iso) & (w["year"] == snap[0])]
        tot_i = float(wi["export_value_kusd"].sum())
        wim = wi[wi["commodity_or_manufacture"] == "Manufactures"]
        if tot_i <= 0 or wim.empty:
            continue
        g = wim.groupby(["hs2", "hs2_name", "sub_group"])["export_value_kusd"].sum().sort_values(ascending=False)
        hs2_top, hs2_name_top, sub_top = g.index[0]
        gold = {}
        for y in snap:
            wy = w[(w["exporter_iso3"] == iso) & (w["year"] == y)]
            tot_y = float(wy["export_value_kusd"].sum())
            gold[str(y)] = float(wy.loc[wy["hs2"] == "71", "export_value_kusd"].sum()) / tot_y * 100 if tot_y > 0 else None
        manuf_top_chapter_first[iso] = {"year": int(snap[0]), "hs2": str(hs2_top), "hs2_name": str(hs2_name_top),
                                        "sub_group": str(sub_top), "share_of_exports": float(g.iloc[0]) / tot_i * 100,
                                        "total_exports_bn": tot_i * 1e3 / BN, "gold_hs71_share_by_year": gold}
    artefact_isos = [iso for iso, d in manuf_top_chapter_first.items() if d["share_of_exports"] >= ARTEFACT_SHARE]
    # consistency: SEN share from the world file equals SEN share from the HS6 file
    sen_world = manuf[(manuf["exporter_iso3"] == c.FOCUS)].set_index("year")["share"]
    sen_hs6 = ex_cm[ex_cm["commodity_or_manufacture"] == "Manufactures"].set_index("year")["share"]
    consistency = float((sen_world - sen_hs6).abs().max())

    cnames = c.country_names()
    manuf_series = []
    manuf_facts = {}
    for iso in isos:
        s = manuf[manuf["exporter_iso3"] == iso].sort_values("year")
        manuf_series.append({"name": cnames.get(iso, iso), "iso3": iso,
                             "x": s["year"].astype(int).tolist(), "y": s["share"].tolist()})
        si = s.set_index("year")["share"]
        manuf_facts[iso] = {str(y): float(si.get(y)) for y in snap if y in si.index}

    # ---- Comtrade 2024 and 2025 chapters (Senegal's own report) by broad group
    ct = pd.read_csv(c.CLEAN / "trade_sen_comtrade_preview.csv", dtype={"cmd_code": str})
    ag2 = ct[(ct["aggr_level"] == 2) & (ct["flow"] == "export")].copy()
    ag2["hs2"] = ag2["cmd_code"].str.zfill(2)
    ag2 = ag2.merge(pg[["hs2", "broad_group", "hs2_name"]], on="hs2", how="left")
    ag2["broad_group"] = ag2["broad_group"].fillna("Other")
    ct_bg = ag2.groupby(["year", "broad_group"], as_index=False)["value_usd"].sum()
    ct_bg["share"] = ct_bg["value_usd"] / ct_bg.groupby("year")["value_usd"].transform("sum") * 100
    ct_years = sorted(ct_bg["year"].unique().tolist())
    ct_total = ag2.groupby("year")["value_usd"].sum()
    # how far apart are BACI and Senegal's own report in the year both cover?
    overlap_year = int(ct_years[0])
    baci_ov = ex_bg[ex_bg["year"] == overlap_year].set_index("broad_group")["share"]
    ct_ov = ct_bg[ct_bg["year"] == overlap_year].set_index("broad_group")["share"]
    diffs = {g: float(ct_ov.get(g, 0.0) - baci_ov.get(g, 0.0)) for g in GROUP_ORDER}
    max_group = max(diffs, key=lambda g: abs(diffs[g]))
    overlap = {"year": overlap_year, "comtrade_minus_baci_points": diffs, "max_group": max_group,
               "max_abs_points": abs(diffs[max_group])}
    # chemicals detail at the start year, for the export-structure takeaway
    chem_first = (ex2[(ex2["year"] == snap[0]) & (ex2["broad_group"] == "Chemicals")]
                  .groupby("sub_group")["value_kusd"].sum().sort_values(ascending=False))
    chem_first_labels = chem_first.index[0].lower() if len(chem_first) else "chemicals"
    ct_top_chapters = {}
    for y in ct_years:
        t = ag2[ag2["year"] == y].nlargest(5, "value_usd")
        ct_top_chapters[str(y)] = [{"hs2": r["hs2"], "name": r["hs2_name"] if isinstance(r["hs2_name"], str) else "Unclassified",
                                    "value_bn": float(r["value_usd"]) / BN,
                                    "share": float(r["value_usd"]) / float(ct_total[y]) * 100} for _, r in t.iterrows()]

    # ---- fuels (HS 27) from the fuels table: BACI and Comtrade series kept apart
    fu = pd.read_csv(c.CLEAN / "trade_sen_fuels_hs27.csv", dtype={"hs_code": str})
    fu = fu[(fu["partner"] == "World") & (fu["year"] >= c.START_YEAR)]
    is_baci = fu["source"].str.contains("BACI")
    fb = fu[is_baci]
    fc = fu[~is_baci]

    def fuel_line(df: pd.DataFrame, code: str, col: str) -> tuple[list[int], list[float]]:
        s = df[df["hs_code"] == code].sort_values("year")
        return s["year"].astype(int).tolist(), s[col].tolist()

    b27x, b27y = fuel_line(fb, "27", "share_of_total_exports_pct")
    b09x, b09y = fuel_line(fb, "2709", "share_of_total_exports_pct")
    c27x, c27y = fuel_line(fc, "27", "share_of_total_exports_pct")
    c09x, c09y = fuel_line(fc, "2709", "share_of_total_exports_pct")

    def last(df: pd.DataFrame, code: str, col: str):
        s = df[df["hs_code"] == code].sort_values("year")
        return int(s["year"].iloc[-1]), float(s[col].iloc[-1])

    fuel_facts = {
        "baci_latest_year": last(fb, "27", "share_of_total_exports_pct")[0],
        "baci_hs27_share_latest": last(fb, "27", "share_of_total_exports_pct")[1],
        "baci_hs27_share_prev": float(fb[(fb["hs_code"] == "27") & (fb["year"] == latest - 1)]["share_of_total_exports_pct"].iloc[0]),
        "baci_hs27_share_start": float(fb[(fb["hs_code"] == "27") & (fb["year"] == c.START_YEAR)]["share_of_total_exports_pct"].iloc[0]),
        "baci_crude_share_latest": last(fb, "2709", "share_of_total_exports_pct")[1],
        "baci_crude_usd_bn_latest": last(fb, "2709", "value_usd")[1] / BN,
        "baci_crude_usd_bn_prev": float(fb[(fb["hs_code"] == "2709") & (fb["year"] == latest - 1)]["value_usd"].iloc[0]) / BN,
        "baci_refined_share_latest": last(fb, "2710", "share_of_total_exports_pct")[1],
        "baci_refined_share_of_fuels_prev": (float(fb[(fb["hs_code"] == "2710") & (fb["year"] == latest - 1)]["value_usd"].iloc[0])
                                             / float(fb[(fb["hs_code"] == "27") & (fb["year"] == latest - 1)]["value_usd"].iloc[0]) * 100),
        "comtrade_latest_year": last(fc, "27", "share_of_total_exports_pct")[0],
        "comtrade_hs27_share_latest": last(fc, "27", "share_of_total_exports_pct")[1],
        "comtrade_hs27_share_prev": float(fc[(fc["hs_code"] == "27") & (fc["year"] == latest)]["share_of_total_exports_pct"].iloc[0]),
        "comtrade_crude_share_latest": last(fc, "2709", "share_of_total_exports_pct")[1],
        "comtrade_crude_usd_bn_latest": last(fc, "2709", "value_usd")[1] / BN,
        "comtrade_crude_usd_bn_prev": float(fc[(fc["hs_code"] == "2709") & (fc["year"] == latest)]["value_usd"].iloc[0]) / BN,
        "comtrade_gas_usd_bn_latest": last(fc, "2711", "value_usd")[1] / BN,
        "comtrade_refined_usd_bn_latest": last(fc, "2710", "value_usd")[1] / BN,
        "comtrade_crude_tonnes_latest": last(fc, "2709", "quantity_tonnes")[1],
    }

    # ---- what is new in the Comtrade year is LNG, not the petroleum gas heading (verify-report item 3).
    # Senegal's own report already had small HS 2711 exports in the earlier years, and in BACI the heading was
    # one six-digit line. The first LNG month comes from ANSD's monthly trade bulletin (series exports_lng).
    gas_ct = fc[fc["hs_code"] == "2711"].sort_values("year")
    gas_baci = (ex[(ex["year"] == latest) & (ex["hs4"] == "2711")].groupby("hs6")["value_kusd"].sum()
                .sort_values(ascending=False))
    an = pd.read_csv(c.CLEAN / "ansd_bmsce_monthly.csv", dtype={"period": str})
    lng = an[(an["series"] == "exports_lng") & (an["flow"] == "export")].sort_values("period")
    lng_first_period = str(lng.loc[lng["value"] > 0, "period"].min())
    lng_first = lng[lng["period"] == lng_first_period].set_index("measure")
    lng_y, lng_m = (int(x) for x in lng_first_period.split("-"))
    fuel_facts.update({
        "comtrade_gas_usd_bn_prev": float(gas_ct.loc[gas_ct["year"] == latest, "value_usd"].iloc[0]) / BN,
        "comtrade_gas_usd_mn_by_year": {str(int(r["year"])): float(r["value_usd"]) / MN for _, r in gas_ct.iterrows()},
        "comtrade_gas_first_year_in_report": int(gas_ct["year"].min()),
        "baci_gas_top_hs6_latest": str(gas_baci.index[0]),
        "baci_gas_top_hs6_share_latest": float(gas_baci.iloc[0] / gas_baci.sum() * 100),
        "ansd_lng_first_period": lng_first_period,
        "ansd_lng_first_month_label": f"{calendar.month_name[lng_m]} {lng_y}",
        "ansd_lng_first_value_bn_fcfa": float(lng_first.loc["value", "value_std"]),
        "ansd_lng_first_tonnes": float(lng_first.loc["net_weight", "value_std"]),
        "ansd_lng_first_bulletin_file": str(lng_first["bulletin_file"].iloc[0]),
    })

    # ---- facts
    facts = {
        "latest_year": latest, "snap_years": snap, "unmatched_hs2": unmatched,
        "export_total_latest_bn": ex_total_latest / BN, "import_total_latest_bn": im_total_latest / BN,
        "export_shares_broad": snap_shares(ex_bg, "broad_group"),
        "import_shares_broad": snap_shares(im_bg, "broad_group"),
        "export_shares_detail": snap_shares(ex_det, "group_detail"),
        "import_shares_detail": snap_shares(im_det, "group_detail"),
        "export_shares_cm": snap_shares(ex_cm, "commodity_or_manufacture"),
        "import_shares_cm": snap_shares(im_cm, "commodity_or_manufacture"),
        "export_shares_sub_latest": {r["sub_group"]: float(r["share"]) for _, r in
                                     ex_sub[ex_sub["year"] == latest].nlargest(8, "share").iterrows()},
        "top_exports": top_ex, "top_imports": top_im,
        "top10_export_share_latest": top_ex_share_latest, "top10_import_share_latest": top_im_share_latest,
        "leading_export_heading": leading_ex, "leading_import_heading": leading_im,
        "manufactures_share_exports": manuf_facts,
        "manufactures_top_chapter_first_year": manuf_top_chapter_first,
        "manufactures_artefact_isos": artefact_isos,
        "manuf_consistency_max_gap_points": consistency,
        "comtrade_export_shares_broad": {str(y): {r["broad_group"]: float(r["share"]) for _, r in ct_bg[ct_bg["year"] == y].iterrows()} for y in ct_years},
        "comtrade_export_total_bn": {str(y): float(ct_total[y]) / BN for y in ct_years},
        "comtrade_top_chapters": ct_top_chapters,
        "baci_vs_comtrade_overlap": overlap,
        "chemicals_subgroups_first_year": chem_first_labels,
        "fuels": fuel_facts,
    }

    src_baci = c.baci_source()
    src_hs_names = c.hs_names_source()
    src_wits = c.wits_groups_source()
    src_unctad = c.unctad_groups_source()
    src_ct_ag2 = c.comtrade_source("T1.2_comtrade_preview_SEN_2025_AG2.json", "HS2 chapters 2025")
    src_ct_ag2_24 = c.comtrade_source("T1.2_comtrade_preview_SEN_2024_AG2.json", "HS2 chapters 2024")
    src_ct_fuel = c.comtrade_source("T1.2_comtrade_preview_SEN_2025_HS2709-2711_X.json", "HS 2709, 2710, 2711 exports 2025")
    src_ct_total = c.comtrade_source("T1.2_comtrade_preview_SEN_2025_TOTAL.json", "totals 2025")

    sx = facts["export_shares_broad"]
    first_y, last_y = str(snap[0]), str(snap[-1])
    fm_first = facts["export_shares_detail"][first_y]
    fm_last = facts["export_shares_detail"][last_y]
    base_note = (f"CEPII BACI HS02 V202601, Senegal's flows reconciled from both partners' reports, FOB. Series start in "
                 f"{c.START_YEAR} because 2002 is incomplete for Senegal. {latest} is the least complete BACI year "
                 "(world exports 7% below WDI), so its shares can move when CEPII revises. Groups are this site's "
                 "HS sector groups, built from WITS product metadata: Agriculture and food (HS 01-24 except 03), Fish (03), Fuels and mining "
                 "(25-27 and 71, gold counted as a primary commodity as in UNCTAD), Chemicals (28-38), Manufacturing "
                 "(39-96 except 71), Other (97). ")

    # --- export structure stacked bar
    c.write_chart({
        "id": "s3-export-structure",
        "title": f"What Senegal exports: goods export shares by broad product group, {c.START_YEAR} to {latest}",
        "type": "stacked_bar",
        "x_label": "Year",
        "y_label": "Share of goods exports, %",
        "units": "percent of goods exports",
        "year_slider": False,
        "data": {"series": stacked(ex_bg, "broad_group", GROUP_ORDER, c.FOCUS)},
        "sources": [src_baci, src_wits, src_unctad],
        "note": base_note + f"Total goods exports in {latest}: {c.fmt(facts['export_total_latest_bn'])} billion USD (BACI).",
        "takeaway": (f"Fuels and mining rose from {c.fmt(sx[first_y].get('Fuels and mining'))}% of goods exports in {first_y} to "
                     f"{c.fmt(sx[last_y].get('Fuels and mining'))}% in {last_y}, with fuels alone (HS 27) going from "
                     f"{c.fmt(fm_first.get('Fuels (HS 27)'))}% to {c.fmt(fm_last.get('Fuels (HS 27)'))}%. Chemicals (led by "
                     f"{chem_first_labels}) fell from {c.fmt(sx[first_y].get('Chemicals'))}% to {c.fmt(sx[last_y].get('Chemicals'))}%, and fish from "
                     f"{c.fmt(sx[first_y].get('Fish'))}% to {c.fmt(sx[last_y].get('Fish'))}%."),
        "rubric_rows": ["3.3", "3.6"],
        "script": SCRIPT,
    })

    mx = facts["import_shares_broad"]
    c.write_chart({
        "id": "s3-import-structure",
        "title": f"What Senegal imports: goods import shares by broad product group, {c.START_YEAR} to {latest}",
        "type": "stacked_bar",
        "x_label": "Year",
        "y_label": "Share of goods imports, %",
        "units": "percent of goods imports",
        "data": {"series": stacked(im_bg, "broad_group", GROUP_ORDER, c.FOCUS)},
        "sources": [src_baci, src_wits, src_unctad],
        "note": base_note + ("BACI import values are built mainly from partners' export reports and sit well above Senegal's "
                             "official customs figures (see the data-quality chart). Shares are more reliable than levels. "
                             f"Total goods imports in {latest}: {c.fmt(facts['import_total_latest_bn'])} billion USD (BACI)."),
        "takeaway": (f"Imports are dominated by manufactures: Manufacturing plus Chemicals were "
                     f"{c.fmt(mx[last_y].get('Manufacturing', 0) + mx[last_y].get('Chemicals', 0))}% of goods imports in {last_y}, "
                     f"with Agriculture and food at {c.fmt(mx[last_y].get('Agriculture and food'))}% and Fuels and mining at "
                     f"{c.fmt(mx[last_y].get('Fuels and mining'))}%. The mix has been stable since {first_y}, when manufactures plus "
                     f"chemicals were {c.fmt(mx[first_y].get('Manufacturing', 0) + mx[first_y].get('Chemicals', 0))}%."),
        "rubric_rows": ["3.3"],
        "script": SCRIPT,
    })

    # --- top products tables
    def naming_note(flow_word: str) -> str:
        return ("Product rows are HS 2002 four-digit headings, named with the official heading names from UN Comtrade's HS 2002 "
                "classification list and shortened mechanically: text in parentheses and the qualifiers that follow 'whether or not', "
                "'excluding', 'including', 'not containing' or 'not elsewhere specified' are dropped, and where a heading name has "
                "several parts separated by semicolons the part covering the heading's largest six-digit line in Senegal's "
                f"{latest} {flow_word} is kept. ")

    product_col = "Product (official HS 2002 heading name, shortened as the note explains)"
    cols = ["HS4 code", product_col, "Broad group",
            f"{latest} exports, million USD"] + [f"Share of exports {y}, %" for y in snap]
    c.write_chart({
        "id": "s3-top-exports",
        "title": f"Senegal's top {TOP_N} export products (HS4), {latest}, with their shares in {', '.join(map(str, snap))}",
        "type": "table",
        "units": "million current USD and percent of goods exports",
        "data": {"columns": cols, "rows": display_rows(top_ex)},
        "sources": [src_baci, src_hs_names, src_wits],
        "note": base_note + naming_note("exports") + ("The earlier-year columns show these same headings' shares then. "
                             f"The single largest heading of all in {first_y} was HS {leading_ex[first_y][0]} "
                             f"({leading_ex[first_y][1]}) at {c.fmt(leading_ex[first_y][2])}% of exports"
                             + (f", and in {snap[1]} HS {leading_ex[str(snap[1])][0]} ({leading_ex[str(snap[1])][1]}) at "
                                f"{c.fmt(leading_ex[str(snap[1])][2])}%" if len(snap) > 2 else "") + "."),
        "takeaway": (f"The top {TOP_N} HS4 headings made up {c.fmt(top_ex_share_latest)}% of goods exports in {latest}. "
                     f"The largest, HS {top_ex[0][0]} ({top_ex[0][1]}), was {c.fmt(top_ex[0][-1])}% of exports in {latest} against "
                     f"{c.fmt(top_ex[0][4])}% in {snap[0]}. HS {top_ex[1][0]} ({top_ex[1][1]}) was second at {c.fmt(top_ex[1][-1])}% "
                     f"and HS {top_ex[2][0]} ({top_ex[2][1]}) third at {c.fmt(top_ex[2][-1])}%."),
        "rubric_rows": ["3.3"],
        "script": SCRIPT,
    })
    cols_m = ["HS4 code", product_col, "Broad group",
              f"{latest} imports, million USD"] + [f"Share of imports {y}, %" for y in snap]
    c.write_chart({
        "id": "s3-top-imports",
        "title": f"Senegal's top {TOP_N} import products (HS4), {latest}, with their shares in {', '.join(map(str, snap))}",
        "type": "table",
        "units": "million current USD and percent of goods imports",
        "data": {"columns": cols_m, "rows": display_rows(top_im)},
        "sources": [src_baci, src_hs_names, src_wits],
        "note": base_note + ("BACI import levels are partner-based and above Senegal's customs figures. " + naming_note("imports")
                             + f"The single largest heading of all in {first_y} was HS {leading_im[first_y][0]} "
                             f"({leading_im[first_y][1]}) at {c.fmt(leading_im[first_y][2])}% of imports.").strip(),
        "takeaway": (f"The top {TOP_N} HS4 import headings were {c.fmt(top_im_share_latest)}% of goods imports in {latest}, so imports "
                     f"are far less concentrated by product than exports. The largest, HS {top_im[0][0]} ({top_im[0][1]}), was "
                     f"{c.fmt(top_im[0][-1])}% of imports, then HS {top_im[1][0]} ({top_im[1][1]}) at {c.fmt(top_im[1][-1])}% and "
                     f"HS {top_im[2][0]} ({top_im[2][1]}) at {c.fmt(top_im[2][-1])}%."),
        "rubric_rows": ["3.3"],
        "script": SCRIPT,
    })

    # --- Comtrade 2024 and 2025 vs BACI 2024 by broad group
    bars = [{"name": f"BACI {latest} (partner-reconciled)", "iso3": c.FOCUS, "x": GROUP_ORDER,
             "y": [sx[last_y].get(g, 0.0) for g in GROUP_ORDER]}]
    for y in ct_years:
        d = facts["comtrade_export_shares_broad"][str(y)]
        bars.append({"name": f"Comtrade {y} (Senegal's own report)", "iso3": c.FOCUS, "x": GROUP_ORDER,
                     "y": [d.get(g, 0.0) for g in GROUP_ORDER]})
    ct_last = str(ct_years[-1])
    cshare = facts["comtrade_export_shares_broad"][ct_last]
    c.write_chart({
        "id": "s3-structure-2025-comtrade",
        "title": f"Export shares by broad group: BACI {latest} vs Senegal's own Comtrade report, {ct_years[0]} and {ct_years[-1]}",
        "type": "bar",
        "x_label": "Broad product group",
        "y_label": "Share of goods exports, %",
        "units": "percent of goods exports",
        "data": {"series": bars},
        "sources": [src_baci, src_ct_ag2_24, src_ct_ag2, src_wits],
        "note": ("The Comtrade series is Senegal's own customs report (HS 2022 chapters, exports FOB, keyless public preview). "
                 "The BACI series is CEPII's reconciliation of both partners' reports (HS 2002). HS2 chapter totals compare "
                 "across the two classifications, some HS6 codes do not. Senegal's report includes bunker fuel sold to foreign "
                 f"ships and planes, which BACI cannot include. Total exports reported for {ct_last}: "
                 f"{c.fmt(facts['comtrade_export_total_bn'][ct_last])} billion USD."),
        "takeaway": (f"In Senegal's own {ct_last} report, Fuels and mining reached {c.fmt(cshare.get('Fuels and mining'))}% of goods "
                     f"exports, up from {c.fmt(facts['comtrade_export_shares_broad'][str(ct_years[0])].get('Fuels and mining'))}% in "
                     f"{ct_years[0]} on the same source. Chemicals were {c.fmt(cshare.get('Chemicals'))}% and Fish {c.fmt(cshare.get('Fish'))}%. "
                     f"For {overlap['year']}, the year both sources cover, the largest gap between them is "
                     f"{c.fmt(overlap['max_abs_points'])} points of share, in {overlap['max_group']}."),
        "rubric_rows": ["3.3", "3.6"],
        "script": SCRIPT,
    })

    # --- manufactures share vs peers
    mf = manuf_facts
    # The note is generated from config/product_groups.csv, the same rule the values use, so the two cannot drift apart
    # (verify-report item 4: the old hand-written rule left out HS 97 and counted HS 47 as a manufacture).
    cm_col = pg.set_index("hs2")["commodity_or_manufacture"]
    manuf_ch = sorted(cm_col[cm_col == "Manufactures"].index)
    prim_ch = sorted(cm_col[cm_col != "Manufactures"].index)
    unctad_manuf = " and ".join(sorted(set(pg.loc[pg["hs2"].isin(manuf_ch), "unctad_group_hs2_approx"])))
    prim_inside = [h_ for h_ in prim_ch if int(h_) > int(manuf_ch[0])]  # primary chapters numbered above the first manufactures chapter
    by_group = pg[pg["hs2"].isin(prim_inside)].groupby("unctad_group_hs2_approx")["hs2"].apply(list)
    inside_parts = [f"HS {c.hs2_ranges(chs)} as {grp}" for grp, chs in sorted(by_group.items(), key=lambda kv: min(int(x) for x in kv[1]))]
    inside_txt = (", ".join(inside_parts[:-1]) + ", and " + inside_parts[-1]) if len(inside_parts) > 1 else "".join(inside_parts)
    examples = []
    if cm_col.get("25") != "Manufactures":
        examples.append("cement (chapter 25, a manufacture in SITC) counts as a commodity")
    if cm_col.get("52") == "Manufactures":
        examples.append("raw cotton (chapter 52, an agricultural raw material in SITC) as a manufacture")
    example_txt = (" Whole chapters are assigned, so " + " and ".join(examples) + ".") if examples else ""
    c.write_chart({
        "id": "s3-commodity-shift",
        "title": f"Manufactures as a share of goods exports, Senegal vs peers, {c.START_YEAR} to {latest}",
        "type": "line",
        "x_label": "Year",
        "y_label": "Manufactures share of goods exports, %",
        "units": "percent of goods exports",
        "peer_switcher": True,
        "data": {"series": manuf_series},
        "sources": [src_baci, src_unctad, src_wits],
        "note": (f"Manufactures = HS chapters {c.hs2_ranges(manuf_ch)}, the chapters that this site's product grouping maps to "
                 f"UNCTAD's '{unctad_manuf}' at the HS2 chapter level. Primary commodities = the other "
                 f"chapters, HS {c.hs2_ranges(prim_ch)}: food, fish, agricultural raw materials, fuels, ores and gold. The primary chapters "
                 f"numbered above HS {manuf_ch[0]} follow UNCTAD's groups: {inside_txt}.{example_txt} Exports only, BACI."
                 + "".join(
                     f" {cnames.get(i, i)}'s {first_y} value is an artefact of this rule: HS {d['hs2']} ({d['hs2_name'].lower()}, "
                     f"sub-group '{d['sub_group']}') was {c.fmt(d['share_of_exports'])}% of its {c.fmt(d['total_exports_bn'], 2)} billion "
                     f"USD of recorded BACI exports that year and is counted as a manufacture, while HS 71 (gold) was "
                     f"{c.fmt(d['gold_hs71_share_by_year'][first_y])}% of its recorded exports in {first_y} against "
                     f"{c.fmt(d['gold_hs71_share_by_year'][last_y])}% in {last_y}, so its early BACI exports are small and cotton-heavy."
                     for i, d in manuf_top_chapter_first.items() if i in artefact_isos)),
        "takeaway": (f"Senegal's manufactures share of goods exports went from {c.fmt(mf[c.FOCUS].get(first_y))}% in {first_y} to "
                     f"{c.fmt(mf[c.FOCUS].get(last_y))}% in {last_y}. " + " ".join(
                         f"{cnames.get(i, i)}: {c.fmt(mf[i].get(first_y))}% to {c.fmt(mf[i].get(last_y))}%." for i in isos[1:])
                     + "".join(f" {cnames.get(i, i)}'s {first_y} figure is HS {manuf_top_chapter_first[i]['hs2']} "
                               f"({manuf_top_chapter_first[i]['hs2_name'].lower()}) counted as a manufacture, see the note."
                               for i in artefact_isos)
                     + (" Senegal remains more manufacturing-heavy than its peers"
                        if all(mf[c.FOCUS].get(last_y, 0) > mf[i].get(last_y, 0) for i in isos[1:]) else
                        " Senegal is not the most manufacturing-heavy of the four")
                     + (" but is drifting toward commodities." if mf[c.FOCUS].get(last_y, 0) < mf[c.FOCUS].get(first_y, 0)
                        else " and its manufactures share has risen.")),
        "rubric_rows": ["3.6"],
        "script": SCRIPT,
    })

    # --- composition shift table
    det_order = ["Agriculture and food", "Fish", "Fuels (HS 27)", "Mining excluding fuels (gold, phosphates, cement, ores)",
                 "Chemicals", "Manufacturing", "Other"]
    rows = []
    for gname in det_order:
        vals = [facts["export_shares_detail"][str(y)].get(gname, 0.0) for y in snap]
        rows.append(["Exports", gname] + [round(v, 1) for v in vals] + [round(vals[-1] - vals[0], 1)])
    for gname in det_order:
        vals = [facts["import_shares_detail"][str(y)].get(gname, 0.0) for y in snap]
        rows.append(["Imports", gname] + [round(v, 1) for v in vals] + [round(vals[-1] - vals[0], 1)])
    c.write_chart({
        "id": "s3-composition-shift-table",
        "title": f"Twenty-year shift in Senegal's goods trade mix, {snap[0]}, {snap[1]} and {snap[-1]}",
        "type": "table",
        "units": "percent of goods exports or imports, and percentage-point change",
        "data": {"columns": ["Flow", "Product group"] + [f"{y}, %" for y in snap] + [f"Change {snap[0]} to {snap[-1]}, points"],
                 "rows": rows},
        "sources": [src_baci, src_wits, src_unctad],
        "note": base_note + ("Fuels (HS 27) are split from the rest of Fuels and mining so the oil effect is visible. "
                             "Services are in a separate chart (s3-services-share) because they come from the balance of payments."),
        "takeaway": (f"Exports moved toward commodities: fuels plus other mining went from "
                     f"{c.fmt(fm_first.get('Fuels (HS 27)', 0) + fm_first.get('Mining excluding fuels (gold, phosphates, cement, ores)', 0))}% of goods exports in {snap[0]} to "
                     f"{c.fmt(fm_last.get('Fuels (HS 27)', 0) + fm_last.get('Mining excluding fuels (gold, phosphates, cement, ores)', 0))}% in {snap[-1]}, while "
                     f"Chemicals plus Manufacturing went from {c.fmt(fm_first.get('Chemicals', 0) + fm_first.get('Manufacturing', 0))}% to "
                     f"{c.fmt(fm_last.get('Chemicals', 0) + fm_last.get('Manufacturing', 0))}%. The import mix barely changed."),
        "rubric_rows": ["3.6", "3.3"],
        "script": SCRIPT,
    })

    # --- fuels share, BACI and Comtrade kept apart
    ff = fuel_facts
    c.write_chart({
        "id": "s3-fuel-export-share",
        "title": f"Fuels in Senegal's exports: BACI {c.START_YEAR} to {ff['baci_latest_year']} and Senegal's own report to {ff['comtrade_latest_year']}",
        "type": "line",
        "x_label": "Year",
        "y_label": "Share of total goods exports, %",
        "units": "percent of goods exports",
        "data": {"series": [
            {"name": "All fuels (HS 27), BACI", "iso3": c.FOCUS, "x": b27x, "y": b27y},
            {"name": "Crude oil (HS 2709), BACI", "iso3": c.FOCUS, "x": b09x, "y": b09y},
            {"name": "All fuels (HS 27), Comtrade, Senegal's own report", "iso3": c.FOCUS, "x": c27x, "y": c27y, "dash": "dash"},
            {"name": "Crude oil (HS 2709), Comtrade, Senegal's own report", "iso3": c.FOCUS, "x": c09x, "y": c09y, "dash": "dash"},
        ]},
        "sources": [src_baci, src_ct_fuel, src_ct_total],
        "note": ("BACI (solid) is CEPII's reconciliation of partner reports, FOB, HS 2002. The Comtrade lines (dashed) are Senegal's "
                 "own customs report in HS 2022, exports FOB, from the keyless public preview, and are not in BACI yet. The two "
                 f"sources overlap in 2023 and 2024 and differ by a few points. In {ff['baci_latest_year'] - 1}, refined products "
                 f"(HS 2710) were {c.fmt(ff['baci_refined_share_of_fuels_prev'])}% of Senegal's fuel exports. Crude (HS 2709) "
                 f"jumps in {ff['baci_latest_year']}."),
        "takeaway": (f"Fuels were {c.fmt(ff['baci_hs27_share_start'])}% of Senegal's goods exports in {c.START_YEAR} and "
                     f"{c.fmt(ff['baci_hs27_share_prev'])}% in {ff['baci_latest_year'] - 1}, then {c.fmt(ff['baci_hs27_share_latest'])}% in "
                     f"{ff['baci_latest_year']} as crude exports began ({c.fmt(ff['baci_crude_usd_bn_latest'], 2)} billion USD, "
                     f"{c.fmt(ff['baci_crude_share_latest'])}% of exports). In Senegal's own {ff['comtrade_latest_year']} report fuels reached "
                     f"{c.fmt(ff['comtrade_hs27_share_latest'])}% of exports and crude alone {c.fmt(ff['comtrade_crude_share_latest'])}%."),
        "rubric_rows": ["3.6", "3.3"],
        "script": SCRIPT,
    })

    # --- Comtrade fuel exports in USD by product, stacked
    fc_sorted = fc.sort_values("year")
    cyears = sorted(fc_sorted["year"].unique().tolist())
    series = []
    for code, label in [("2709", "Crude oil (HS 2709)"), ("2710", "Refined petroleum products (HS 2710)"), ("2711", "Petroleum gas (HS 2711)")]:
        s = fc_sorted[fc_sorted["hs_code"] == code].set_index("year")["value_usd"].reindex(cyears)
        series.append({"name": label, "iso3": c.FOCUS, "x": [int(y) for y in cyears], "y": (s / BN).tolist()})
    c.write_chart({
        "id": "s3-fuel-exports-comtrade",
        "title": f"Senegal's reported fuel exports by product, {cyears[0]} to {cyears[-1]} (Senegal's own Comtrade report)",
        "type": "stacked_bar",
        "x_label": "Year",
        "y_label": "Billion current US dollars, FOB",
        "units": "billion current USD",
        "data": {"series": series},
        "sources": [src_ct_fuel, c.comtrade_source("T1.2_comtrade_preview_SEN_2024_HS2709-2711_X.json", "HS 2709, 2710, 2711 exports 2024"),
                    c.comtrade_source("T1.2_comtrade_preview_SEN_2023_HS2709-2711_X.json", "HS 2709, 2710, 2711 exports 2023"),
                    src_baci, c.ansd_bulletin_source(ff["ansd_lng_first_bulletin_file"])],
        "note": ("Senegal as reporter, UN Comtrade keyless public preview, HS 2022, exports FOB. This is the only source with 2025 "
                 f"so far and it is Senegal's own customs report, not the partner-reconciled BACI figure. {cyears[-1]} crude "
                 f"shipments: {c.fmt(ff['comtrade_crude_tonnes_latest'] / 1e6, 2)} million tonnes. Petroleum gas (HS 2711) is not a new "
                 f"heading in {cyears[-1]}: Senegal's report shows "
                 + " and ".join((f"{c.fmt(v)} million dollars in {y}" if k == 0 else f"{c.fmt(v)} million in {y}") for k, (y, v) in
                                enumerate((y, v) for y, v in ff["comtrade_gas_usd_mn_by_year"].items() if int(y) < cyears[-1]))
                 + f", and in BACI {ff['baci_latest_year']} one six-digit line, HS {ff['baci_gas_top_hs6_latest']}, was "
                 f"{c.fmt(ff['baci_gas_top_hs6_share_latest'], 2)}% of the heading. What is new in {cyears[-1]} is LNG: ANSD's monthly trade bulletin "
                 f"first records LNG exports in {ff['ansd_lng_first_month_label']} ({c.fmt(ff['ansd_lng_first_value_bn_fcfa'])} billion FCFA, "
                 f"{c.fmt(ff['ansd_lng_first_tonnes'] / 1e3, 0)} thousand tonnes)."),
        "takeaway": (f"Crude oil exports went from {c.fmt(ff['comtrade_crude_usd_bn_prev'], 2)} billion USD in {cyears[-2]} to "
                     f"{c.fmt(ff['comtrade_crude_usd_bn_latest'], 2)} billion in {cyears[-1]}. Petroleum gas (HS 2711) rose from "
                     f"{c.fmt(ff['comtrade_gas_usd_bn_prev'], 2)} billion in {cyears[-2]} to {c.fmt(ff['comtrade_gas_usd_bn_latest'], 2)} billion in "
                     f"{cyears[-1]}, the year ANSD's monthly bulletin first records LNG exports ({ff['ansd_lng_first_month_label']}). "
                     f"Refined products stayed near {c.fmt(ff['comtrade_refined_usd_bn_latest'], 2)} billion."),
        "rubric_rows": ["3.6"],
        "script": SCRIPT,
    })

    c.write_facts("structure", facts)
    return facts


if __name__ == "__main__":
    f = main()
    print("structure: latest", f["latest_year"], "unmatched hs2", f["unmatched_hs2"],
          "manuf consistency gap", round(f["manuf_consistency_max_gap_points"], 4))
    print("export shares", f["export_shares_broad"])
    print("comtrade shares", f["comtrade_export_shares_broad"])
