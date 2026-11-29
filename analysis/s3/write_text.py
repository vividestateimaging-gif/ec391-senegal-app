"""Render analysis/s3/takeaways.md and a reference page draft analysis/s3/page_draft.md from the computed facts.

No number is typed here. Every figure comes from analysis/s3/facts/*.json, which the
analysis scripts write from data/clean/. Plain English, short sentences, no em dashes,
no semicolons (checked at the end).
The site page, content/s3.md, is hand-edited Markdown since T3.4 (Wave 3). This script no longer
writes to content/, so a re-run cannot undo page edits. page_draft.md is kept only as a reference
that shows the facts in sentence form.
Run: .venv/bin/python analysis/s3/write_text.py  (after the analysis scripts)
"""
from __future__ import annotations

import json
import pathlib

import common as c

f = c.fmt


def load_facts() -> dict:
    out = {}
    for name in ["openness", "balances", "structure", "partners", "data_quality"]:
        with open(c.FACTS_DIR / f"{name}.json", encoding="utf-8") as fh:
            out[name] = json.load(fh)
    return out


def s(x) -> str:
    """Year keys are strings in the JSON facts and ints in memory."""
    return str(x)


def peer_names() -> dict:
    n = c.country_names()
    return {iso: n.get(iso, iso) for iso in c.peer_isos()}


# Round 2 helpers: every direction word or verdict below is read off the facts, never typed.

def ranking_phrase(p: dict) -> str:
    """How Senegal's own Comtrade report ranks its import sources against BACI (computed in partners.py)."""
    rk = p.get("comtrade_vs_baci_import_ranking")
    if not rk or not rk.get("comtrade_top5_import_names"):
        return "is not available by partner"
    if rk["same_top5_order"]:
        return "gives the same top five sources in the same order"
    if rk["same_top1"]:
        return f"also puts {rk['comtrade_top5_import_names'][0]} first but orders the next sources differently"
    return f"puts {rk['comtrade_top5_import_names'][0]} first"


def gap_sentence(p: dict) -> str:
    """Which partner is the largest piece of the BACI-minus-Comtrade import gap (computed in partners.py)."""
    ig = p.get("import_gap_vs_comtrade")
    if not ig:
        return ""
    return (f"{ig['largest_partner_name']} is the largest single piece of the gap between partner reports and Senegal's own "
            f"{ig['year']} import report, {f(ig['largest_partner_gap_bn'], 2)} of {f(ig['total_gap_bn'], 2)} billion dollars "
            f"({f(ig['largest_partner_share_of_gap_pct'], 0)}%) (s3-import-partners).")


def artefact_sentence(st: dict, names: dict, y0: str) -> str:
    """Peers whose first-year 'manufactures' share is one chapter counted as a manufacture (computed in structure.py)."""
    art = st.get("manufactures_top_chapter_first_year", {})
    out = []
    for i in st.get("manufactures_artefact_isos", []):
        d = art[i]
        out.append(f"{names.get(i, i)}'s {y0} figure is not a manufacturing base: {f(d['share_of_exports'])}% of its "
                   f"{f(d['total_exports_bn'], 2)} billion dollars of recorded exports that year was HS {d['hs2']} "
                   f"({d['hs2_name'].lower()}), which the chapter rule counts as a manufacture (s3-commodity-shift).")
    return " ".join(out)


def directions(st: dict, b: dict, y0: str, y1: str) -> dict:
    """Which way the export mix moved, read off the facts."""
    cm, manuf, ss = st["export_shares_cm"], st["manufactures_share_exports"], b["services_share"]
    toward_comm = cm[y1]["Primary commodities"] > cm[y0]["Primary commodities"]
    manuf_down = manuf[c.FOCUS][y1] < manuf[c.FOCUS][y0]
    services_up = ss["sen_exports_latest"] > ss["sen_exports_first"]
    return {
        "toward_comm": toward_comm, "manuf_down": manuf_down, "services_up": services_up,
        "verdict": (("Toward commodities" if toward_comm else "Away from commodities") + ", "
                    + ("away from manufacturing" if manuf_down else "toward manufacturing") + ", "
                    + ("toward services" if services_up else "not toward services") + "."),
        "comm_lead": "Toward commodities." if toward_comm else "Away from commodities.",
        "services_lead": "Toward services as well." if services_up else "Not toward services either.",
    }


def takeaways(F: dict) -> str:
    o, b, st, p, dq = F["openness"], F["balances"], F["structure"], F["partners"], F["data_quality"]
    names = peer_names()
    isos = c.peer_isos()
    r = o["sen_rank"]
    ca = o["current_account"]
    g, sv, ss = b["goods"], b["services"], b["services_share"]
    snap = [s(y) for y in st["snap_years"]]
    y0, y1 = snap[0], snap[-1]
    exd, imd = st["export_shares_detail"], st["import_shares_detail"]
    cm = st["export_shares_cm"]
    fu = st["fuels"]
    conc = p["concentration"]["SEN"]
    rx, rm = conc["rank_exports"], conc["rank_imports"]
    tx, tm = p["top_exports"], p["top_imports"]
    blx = p["bloc_export_shares"][s(p["latest_year"])]
    bl_keys = list(blx.keys())
    manuf = st["manufactures_share_exports"]
    ov = st["baci_vs_comtrade_overlap"]

    above = "above" if o["sen_openness_mean"] > o["ssf_openness_mean"] else "below"
    world_pos = "below" if o["sen_openness_rank_year"] < o["world_median_rank_year"] else "above"
    ssa_pos = "above" if o["sen_openness_rank_year"] > o["ssa_median_rank_year"] else "below"
    risers = sorted(p["tracked_partner_change_points"], key=p["tracked_partner_change_points"].get, reverse=True)[:2]
    riser_txt = " and ".join(f"{next(t['name'] for t in tx if t['iso3'] == i)} ({p['partner_top_products'][i][0]['sub_group'].lower()})"
                             for i in risers)
    depends = (f"No. Its top destination ({conc['exports']['top1_name']}) took {f(conc['exports']['top1_share'])}% of exports and the top two "
               f"{f(conc['exports']['top2_share'])}% in {p['latest_year']}, so no single partner dominates")
    if conc["exports"]["top2_share"] >= 50:
        depends = (f"Yes. Its top two destinations took {f(conc['exports']['top2_share'])}% of exports in {p['latest_year']}")

    # direction words and the short answers are read off the facts, not typed
    d = directions(st, b, y0, y1)
    mining_label = "Mining excluding fuels (gold, phosphates, cement, ores)"
    nice = {"Fuels (HS 27)": "fuels", mining_label: "other mining including gold", "Agriculture and food": "agriculture and food",
            "Chemicals": "chemicals", "Manufacturing": "manufacturing", "Fish": "fish"}
    fuels_mining_latest = exd[y1]["Fuels (HS 27)"] + exd[y1][mining_label]
    rest = sorted(((k, v) for k, v in exd[y1].items() if k not in ("Fuels (HS 27)", mining_label, "Other")), key=lambda kv: -kv[1])[:3]
    rest_txt = ", ".join(f"{nice.get(k, k.lower())} ({f(v)}%)" for k, v in rest)
    imp_top = sorted(((k, v) for k, v in imd[y1].items() if k != "Other"), key=lambda kv: -kv[1])[:3]
    imp_txt = ", ".join(f"{nice.get(k, k.lower())} ({f(v)}%)" for k, v in imp_top)
    blm = p["bloc_import_shares"][s(p["latest_year"])]
    ecowas_x, ecowas_m = blx[bl_keys[0]] + blx[bl_keys[1]], blm[bl_keys[0]] + blm[bl_keys[1]]
    widest = all(g["peers_balance_gdp_latest"][i]["value"] > g["balance_latest_gdp"] for i in isos[1:])
    both_always = g["years_in_deficit"] == g["years"] and sv["years_in_surplus"] == 0
    heavy = "import-heavy" if o["sen_imports_gdp_latest"] > o["sen_exports_gdp_latest"] else "export-heavy"
    trend = "rising" if o["sen_openness_latest"] > o["sen_openness_start"] else "falling"
    hhi_rose = conc["exports"]["hhi"] > conc["exports_compare"]["hhi"]
    import_mix_stable = abs(imd[y1]["Manufacturing"] - imd[y0]["Manufacturing"]) < 5
    art = st.get("manufactures_top_chapter_first_year", {})
    art_short = "".join(f", though {names.get(i, i)}'s {y0} value is HS {art[i]['hs2']} ({art[i]['hs2_name'].lower()}) counted as a "
                        "manufacture, see s3-commodity-shift" for i in st.get("manufactures_artefact_isos", []))
    short = {
        "3.1": (f"**Senegal's trade was {f(o['sen_openness_latest'])}% of GDP in {o['latest_year']}, {above} the Sub-Saharan Africa aggregate "
                f"on average over {o['compared_years'][0]} to {o['compared_years'][1]} and {trend} since {o['start_year']}. On openness it ranks "
                f"{r['global']} of {r['global_n']} worldwide and {r['regional']} of {r['regional_n']} in Sub-Saharan Africa in {o['rank_year']} "
                "(1 = most open).**"),
        "3.2": (f"**Senegal runs deficits in both goods and services: goods {f(g['balance_latest_gdp'])}% of GDP and services "
                f"{f(sv['balance_latest_gdp'])}% of GDP in {b['latest_year']}"
                + (f", with no surplus year in either since {b['first_year']}" if both_always else "")
                + (", the widest goods deficit among the four economies" if widest else "") + ".**"),
        "3.3": (f"**Exports are {'mostly primary commodities' if cm[y1]['Primary commodities'] > 50 else 'mostly manufactures'}: fuels, gold and "
                f"other mining were {f(fuels_mining_latest)}% of goods exports in {y1}, then {rest_txt}. Imports are led by {imp_txt}.**"),
        "3.4": (f"**Top export destinations in {p['latest_year']}: {', '.join(t['name'] for t in tx[:5])}. Top import sources: "
                f"{', '.join(t['name'] for t in tm[:5])}. ECOWAS partners took {f(ecowas_x)}% of exports "
                f"{'but supplied only' if ecowas_x > ecowas_m else 'and supplied'} {f(ecowas_m)}% of imports.**"),
    }

    lines = [
        "# Section 3 takeaways: openness and trade patterns",
        "",
        "Rendered by `analysis/s3/write_text.py` from `analysis/s3/facts/*.json`. Every number below was computed by the scripts in "
        "`analysis/s3/` from `data/clean/` and `config/`. Sources: World Bank WDI for levels (openness, balances and the current "
        "account, with WDI GDP behind every share of GDP), CEPII BACI HS02 V202601 for product and partner structure (Senegal from "
        "2003), UN Comtrade's HS 2002 classification list for product names, UN Comtrade public preview "
        "for Senegal's own 2024 and 2025 reports. Ranks use 1 = most open or most diversified and always say 'of N'. "
        "No chart in this section rests on a source pending clearance.",
        "",
        "| Row | Answer | Charts |",
        "|---|---|---|",
        f"| 3.1 Openness vs peers | {short['3.1']} Detail: Senegal's (X+M)/GDP was {f(o['sen_openness_latest'])}% in {o['latest_year']}, "
        f"{'up' if trend == 'rising' else 'down'} from {f(o['sen_openness_start'])}% in "
        f"{o['start_year']} and peaking at {f(o['sen_openness_peak'])}% in {o['sen_openness_peak_year']}. Over {o['compared_years'][0]} to "
        f"{o['compared_years'][1]} it averaged {f(o['sen_openness_mean'])}%, {above} the Sub-Saharan Africa aggregate ({f(o['ssf_openness_mean'])}%). "
        f"In {o['rank_year']} Senegal ranks {r['global']} of {r['global_n']} economies worldwide and {r['regional']} of {r['regional_n']} in "
        f"Sub-Saharan Africa (1 = most open), {world_pos} the world median of {f(o['world_median_rank_year'])}% and {ssa_pos} the regional median "
        f"of {f(o['ssa_median_rank_year'])}%. Peers in {o['rank_year']}: " + ", ".join(
            f"{names[i]} {f(o['peers_latest'][i]['value_rank_year'])}% (rank {o['peer_ranks'][i]['global']} of {o['peer_ranks'][i]['global_n']})"
            for i in isos[1:]) + f". Openness is {heavy}: imports {f(o['sen_imports_gdp_latest'])}% of GDP vs exports "
        f"{f(o['sen_exports_gdp_latest'])}% in {o['latest_year']}. | s3-openness, s3-openness-rank, s3-exports-imports-gdp |",
        f"| 3.2 Trade balance, goods and services separately | {short['3.2']} Detail: Goods: a deficit in {g['years_in_deficit']} of {g['years']} years "
        f"from {b['first_year']} to {b['latest_year']}, "
        f"reaching {f(abs(g['balance_latest_bn']))} billion USD or {f(abs(g['balance_latest_gdp']))}% of GDP in {b['latest_year']} "
        f"(exports {f(g['exports_latest_bn'])} bn, imports {f(g['imports_latest_bn'])} bn). Services: a far smaller flow, exports "
        f"{f(sv['exports_latest_bn'])} bn vs imports {f(sv['imports_latest_bn'])} bn, a deficit of {f(abs(sv['balance_latest_bn']))} bn "
        f"({f(abs(sv['balance_latest_gdp']))}% of GDP), with no surplus year since {b['first_year']}. Peers' goods balances: " + ", ".join(
            f"{names[i]} {f(g['peers_balance_gdp_latest'][i]['value'])}% of GDP ({g['peers_balance_gdp_latest'][i]['year']})" for i in isos[1:])
        + f". The current account deficit averaged {f(abs(ca['sen_mean']))}% of GDP and was {f(abs(ca['sen_latest']))}% in {ca['sen_latest_year']}, "
        f"smaller than the goods and services gap of {f(abs(ca['gs_balance_gdp_same_year']))}% because remittances and other transfers offset part of it. "
        f"Senegal's BoP series end in {b['latest_year']}. | s3-goods-balance, s3-services-balance, s3-goods-balance-peers, s3-services-balance-peers, s3-current-account |",
        f"| 3.3 Export and import structure | {short['3.3']} Detail: Exports {y1} (BACI, {f(st['export_total_latest_bn'])} bn USD): fuels (HS 27) "
        f"{f(exd[y1]['Fuels (HS 27)'])}%, "
        f"other mining including gold {f(exd[y1]['Mining excluding fuels (gold, phosphates, cement, ores)'])}%, agriculture and food "
        f"{f(exd[y1]['Agriculture and food'])}%, manufacturing {f(exd[y1]['Manufacturing'])}%, chemicals {f(exd[y1]['Chemicals'])}%, fish "
        f"{f(exd[y1]['Fish'])}%. The top 10 HS4 headings are {f(st['top10_export_share_latest'])}% of exports, led by HS {st['top_exports'][0][0]} "
        f"({st['top_exports'][0][1]}, {f(st['top_exports'][0][-1])}%), HS {st['top_exports'][1][0]} ({st['top_exports'][1][1]}, "
        f"{f(st['top_exports'][1][-1])}%) and HS {st['top_exports'][2][0]} ({st['top_exports'][2][1]}, {f(st['top_exports'][2][-1])}%). "
        f"Imports {y1} ({f(st['import_total_latest_bn'])} bn USD in BACI, above Senegal's customs figure): manufacturing {f(imd[y1]['Manufacturing'])}%, "
        f"fuels {f(imd[y1]['Fuels (HS 27)'])}%, agriculture and food {f(imd[y1]['Agriculture and food'])}%, chemicals {f(imd[y1]['Chemicals'])}%. "
        f"The top 10 import headings are only {f(st['top10_import_share_latest'])}% of imports. | s3-export-structure, s3-top-exports, s3-import-structure, s3-top-imports, s3-structure-2025-comtrade |",
        f"| 3.4 Major trading partners | {short['3.4']} Detail: Exports {p['latest_year']}: " + ", ".join(f"{t['name']} {f(t['share_latest'])}%" for t in tx[:5])
        + f" (top 10 = {f(p['top10_export_share'])}%). Imports {p['latest_year']}: " + ", ".join(f"{t['name']} {f(t['share_latest'])}%" for t in tm[:5])
        + f" (top 10 = {f(p['top10_import_share'])}%). {f(blx[bl_keys[0]])}% of exports go to WAEMU partners and {f(blx[bl_keys[0]] + blx[bl_keys[1]])}% to "
        f"ECOWAS as it stood in the data years, but only {f(p['bloc_import_shares'][s(p['latest_year'])][bl_keys[0]] + p['bloc_import_shares'][s(p['latest_year'])][bl_keys[1]])}% "
        f"of imports come from ECOWAS. Senegal's own {p['comtrade_year']} report {ranking_phrase(p)}, with China at {f(next(t['share_comtrade'] for t in tm if t['iso3'] == 'CHN'))}% "
        f"of imports against {f(next(t['share_latest'] for t in tm if t['iso3'] == 'CHN'))}% in BACI. | s3-export-partners, s3-import-partners, s3-partner-shares, s3-export-destinations-blocs |",
        f"| 3.5 Geographic concentration | **{depends}. Export HHI {f(conc['exports']['hhi'], 3)} (about {f(conc['exports']['effective_partners'])} equal-sized partners) "
        f"ranks {rx['global']} of {rx['global_n']} worldwide and {rx['regional']} of {rx['regional_n']} in Sub-Saharan Africa (1 = most diversified).** "
        f"Detail: the median HHI among ranked economies is {f(p['median_export_hhi_ranked'], 3)}. Import HHI {f(conc['imports']['hhi'], 3)}, rank {rm['global']} of "
        f"{rm['global_n']} worldwide and {rm['regional']} of {rm['regional_n']} in Sub-Saharan Africa. Concentration {'rose' if hhi_rose else 'fell'} from "
        f"{f(conc['exports_compare']['hhi'], 3)} in {p['compare_year']} (rank {conc['rank_exports_compare']['global']} of {conc['rank_exports_compare']['global_n']}) "
        f"as exports to {riser_txt} grew. Peers: " + ", ".join(
            f"{names[i]} {f(p['concentration'][i]['exports']['hhi'], 3)}"
            + (f" ({p['latest_year']} data incomplete)" if i in p["incomplete_peers_latest_year"] else "") for i in isos[1:])
        + ". | s3-partner-hhi-exports, s3-partner-hhi-imports, s3-concentration-table |",
        f"| 3.6 Twenty-year evolution | **{d['verdict']} Primary commodities went from "
        f"{f(cm[y0]['Primary commodities'])}% of goods exports in {y0} to {f(cm[y1]['Primary commodities'])}% in {y1}, and fuels plus other mining from "
        f"{f(exd[y0]['Fuels (HS 27)'] + exd[y0]['Mining excluding fuels (gold, phosphates, cement, ores)'])}% to "
        f"{f(exd[y1]['Fuels (HS 27)'] + exd[y1]['Mining excluding fuels (gold, phosphates, cement, ores)'])}%.** Detail: Manufactures "
        f"{'fell' if d['manuf_down'] else 'rose'} from {f(manuf['SEN'][y0])}% to "
        f"{f(manuf['SEN'][y1])}% (peers {y1}: " + ", ".join(f"{names[i]} {f(manuf[i][y1])}%" for i in isos[1:]) + f"{art_short}). Services "
        f"{'rose' if d['services_up'] else 'fell'} from "
        f"{f(ss['sen_exports_first'])}% of total exports in {b['first_year']} to {f(ss['sen_exports_latest'])}% in {b['latest_year']}. First oil: crude (HS 2709) "
        f"was {f(fu['baci_crude_share_latest'])}% of exports in BACI {fu['baci_latest_year']} and {f(fu['comtrade_crude_share_latest'])}% in Senegal's own "
        f"{fu['comtrade_latest_year']} report, with all fuels at {f(fu['comtrade_hs27_share_latest'])}%. Petroleum gas (HS 2711) rose from "
        f"{f(fu['comtrade_gas_usd_bn_prev'], 2)} billion in {fu['comtrade_latest_year'] - 1} to {f(fu['comtrade_gas_usd_bn_latest'], 2)} billion in "
        f"{fu['comtrade_latest_year']}, the year ANSD's monthly bulletin first records LNG exports ({fu['ansd_lng_first_month_label']}). "
        f"{'The import mix barely moved' if import_mix_stable else 'The import mix shifted too'}: manufacturing was {f(imd[y0]['Manufacturing'])}% of imports "
        f"in {y0} and {f(imd[y1]['Manufacturing'])}% in {y1}. | s3-composition-shift-table, "
        f"s3-commodity-shift, s3-services-share, s3-fuel-export-share, s3-fuel-exports-comtrade, s3-structure-2025-comtrade |",
        "| 3.7 Gravity | Answered by the gravity section (`analysis/gravity/`, charts `gravity-*`). | gravity-* |",
        "",
        "## Data-quality notes (for the Methods page and the AI checks)",
        "",
        f"- BACI vs WDI, computed from `trade_sen_baci_vs_wdi.csv`: over {dq['bop_years'][0]} to {dq['bop_years'][1]} BACI's Senegal imports were "
        f"{f(dq['imports_gap_bop_min'])}% to {f(dq['imports_gap_bop_max'])}% above the WDI balance-of-payments figure (median {f(dq['imports_gap_bop_median'])}%, "
        f"within 10% in {dq['imports_gap_bop_years_within_10']} of {dq['n_bop_years']} years). Exports ranged {f(dq['exports_gap_bop_min'])}% to "
        f"{f(dq['exports_gap_bop_max'])}% (median {f(dq['exports_gap_bop_median'])}%, within 10% in {dq['exports_gap_bop_years_within_10']} years). "
        f"Against Senegal's own customs totals, BACI imports are {f(dq['imports_gap_wto_latest'])}% higher in {dq['latest_baci_year']}. "
        f"Over the same {dq['peers_gap_window'][0]} to {dq['peers_gap_window'][1]} window the peers' median import gaps are {dq['peers_gap_text']}. "
        f"So WDI is used for levels and BACI only for shares (chart s3-baci-vs-wdi).",
        f"- In {ov['year']}, the year BACI and Senegal's Comtrade report both cover, the largest difference in broad-group export shares is "
        f"{f(ov['max_abs_points'])} points ({ov['max_group']}).",
        f"- Senegal's {p['comtrade_year']} report books {f(p['bunkers_share_comtrade_exports'])}% of exports as bunkers (fuel sold to foreign ships and planes), "
        f"which no partner records as an import, so BACI cannot include it.",
    ]
    if "NIC" in p["import_source_top_products"]:
        nic = p["import_source_top_products"]["NIC"][0]
        nic_rec = next(t for t in tm if t["iso3"] == "NIC")
        codes = p.get("partner_codes", {})
        code_txt = (f" Nicaragua's country code is {codes['NIC']} and Nigeria's is {codes['NGA']}, so a partner-coding slip in Senegal's customs "
                    "data is one possible explanation, not a confirmed one.") if {"NIC", "NGA"} <= set(codes) else ""
        lines.append(
            f"- Nicaragua appears as an import source at {f(nic_rec['share_latest'])}% in BACI and {f(nic_rec['share_comtrade'])}% in Senegal's own "
            f"report, almost entirely {nic['sub_group'].lower()} ({f(nic['share_of_trade_with_partner'], 0)}% of the flow). Nicaragua is not an oil producer, "
            f"so this flow is suspect.{code_txt} It is left in the charts as reported and flagged here.")
    if p["incomplete_peers_latest_year"]:
        L_ = p["latest_year"]
        for iso in p["incomplete_peers_latest_year"]:
            cp = p["completeness_latest_year"][iso]
            bits = []
            for flow, word in (("exports", "export"), ("imports", "import")):
                fc = cp[flow]
                if fc["flag_value"]:
                    bits.append(f"{flow} of {f(fc['value_latest_bn'], 2)} bn USD are only {f(fc['value_ratio_latest_to_prev'] * 100, 0)}% of the "
                                f"{L_ - 1} value ({f(fc['value_prev_bn'], 2)} bn)")
                if fc["flag_partners"]:
                    bits.append(f"{word} partners fell from {fc['partners_prev']} to {fc['partners_latest']}")
            lines.append(f"- {names[iso]}'s {L_} BACI data look incomplete: its " + " and its ".join(bits)
                         + f". Its {L_} partner concentration is not reliable.")
        rule = p["incomplete_rule"]
        lines.append(f"- The incompleteness rule: a flow is flagged when its {L_} value or partner count is below two thirds of {L_ - 1}. "
                     f"It flags {rule['flagged_exporters']} of {rule['compared_exporters']} exporters and {rule['flagged_importers']} of "
                     f"{rule['compared_importers']} importers among the ranked economies with flows in both years, because partner reports "
                     f"for {L_} are still arriving. Senegal's own {L_} total is close to its customs report, so Senegal's figures stand.")
    lines += [
        f"- Consistency checks passed: WDI net goods and services equals goods net plus services net (max relative gap "
        f"{f(b['consistency_max_rel_gap'] * 100, 3)}%), the manufactures share from the HS6 file equals the world HS2 file (max gap "
        f"{f(st['manuf_consistency_max_gap_points'], 4)} points), and the export HHI from the partner file equals the bilateral totals file "
        f"(gap {p['hhi_consistency_gap']:.1e}).",
        "- Product tables name HS4 headings with the official HS 2002 heading names from UN Comtrade's classification list "
        "(`data/clean/hs_names.csv`, built from the raw reference file by `analysis/s3/build_hs_names.py`), shortened mechanically as the "
        "chart notes explain. The fuel charts keep the names already in the fuels table: the same list for the BACI series, and Senegal's "
        "own report's wording for the Comtrade series.",
        "",
        "## Ranks in this section (1 = best as defined, always of N)",
        "",
        f"- Openness (X+M)/GDP, {o['rank_year']}, 1 = most open: Senegal {r['global']} of {r['global_n']} worldwide, {r['regional']} of {r['regional_n']} in Sub-Saharan Africa.",
        f"- Export partner HHI, {p['latest_year']}, 1 = most diversified: Senegal {rx['global']} of {rx['global_n']} worldwide, {rx['regional']} of {rx['regional_n']} in Sub-Saharan Africa "
        f"({p['latest_year'] - 1}: {conc['rank_exports_prev_year']['global']} of {conc['rank_exports_prev_year']['global_n']} and "
        f"{conc['rank_exports_prev_year']['regional']} of {conc['rank_exports_prev_year']['regional_n']}).",
        f"- Import partner HHI, {p['latest_year']}, 1 = most diversified: Senegal {rm['global']} of {rm['global_n']} worldwide, {rm['regional']} of {rm['regional_n']} in Sub-Saharan Africa.",
        "",
    ]
    return "\n".join(lines)


def content(F: dict) -> str:
    o, b, st, p, dq = F["openness"], F["balances"], F["structure"], F["partners"], F["data_quality"]
    names = peer_names()
    isos = c.peer_isos()
    r = o["sen_rank"]
    ca = o["current_account"]
    g, sv, ss = b["goods"], b["services"], b["services_share"]
    snap = [s(y) for y in st["snap_years"]]
    y0, ym, y1 = snap[0], snap[1], snap[-1]
    exd, imd = st["export_shares_detail"], st["import_shares_detail"]
    cm = st["export_shares_cm"]
    fu = st["fuels"]
    conc = p["concentration"]["SEN"]
    rx, rm = conc["rank_exports"], conc["rank_imports"]
    tx, tm = p["top_exports"], p["top_imports"]
    L = s(p["latest_year"])
    blx, blm = p["bloc_export_shares"][L], p["bloc_import_shares"][L]
    bl_keys = list(blx.keys())
    manuf = st["manufactures_share_exports"]
    ov = st["baci_vs_comtrade_overlap"]
    ctl = s(fu["comtrade_latest_year"])
    ct_sh = st["comtrade_export_shares_broad"][ctl]
    china_m = next(t for t in tm if t["iso3"] == "CHN")
    above = "above" if o["sen_openness_mean"] > o["ssf_openness_mean"] else "below"
    world_pos = "less open than the typical economy worldwide" if o["sen_openness_rank_year"] < o["world_median_rank_year"] else "more open than the typical economy worldwide"
    ssa_pos = "more open than the typical Sub-Saharan economy" if o["sen_openness_rank_year"] > o["ssa_median_rank_year"] else "less open than the typical Sub-Saharan economy"
    risers = sorted(p["tracked_partner_change_points"], key=p["tracked_partner_change_points"].get, reverse=True)[:2]
    riser_names = [next(t["name"] for t in tx if t["iso3"] == i) for i in risers]
    riser_txt_c = " and ".join(f"{next(t['name'] for t in tx if t['iso3'] == i)} ({p['partner_top_products'][i][0]['sub_group'].lower()})"
                               for i in risers)
    mining_label = "Mining excluding fuels (gold, phosphates, cement, ores)"
    # direction words are read off the facts, not typed
    d = directions(st, b, y0, y1)
    heavy = "import-heavy" if o["sen_imports_gdp_latest"] > o["sen_exports_gdp_latest"] else "export-heavy"
    widest = all(g["peers_balance_gdp_latest"][i]["value"] > g["balance_latest_gdp"] for i in isos[1:])
    all_svc_deficit = all(sv["peers_balance_gdp_latest"][i]["value"] < 0 for i in isos)
    # "widest" is said separately for dollars and for the share of GDP, because the two years can differ (verify-report item 2)
    usd_widest_latest = g["balance_widest_year"] == b["latest_year"]
    gdp_widest_latest = g["balance_widest_gdp_year"] == b["latest_year"]
    if usd_widest_latest and gdp_widest_latest:
        widest_txt = "That is the widest gap of the period, in dollars and as a share of GDP (s3-goods-balance, s3-goods-balance-peers)."
    elif usd_widest_latest:
        widest_txt = (f"In dollars that is the widest gap of the period, but as a share of GDP the deficit was wider in "
                      f"{g['balance_widest_gdp_year']}, at {f(abs(g['balance_widest_gdp_pct']))}% (s3-goods-balance, s3-goods-balance-peers).")
    else:
        widest_txt = (f"The gap was widest in {g['balance_widest_year']} in dollars ({f(abs(g['balance_widest_bn']))} billion) and in "
                      f"{g['balance_widest_gdp_year']} as a share of GDP ({f(abs(g['balance_widest_gdp_pct']))}%) (s3-goods-balance, "
                      "s3-goods-balance-peers).")
    ecowas_x, ecowas_m = blx[bl_keys[0]] + blx[bl_keys[1]], blm[bl_keys[0]] + blm[bl_keys[1]]
    depends_yes = conc["exports"]["top2_share"] >= 50
    rising = conc["exports"]["hhi"] > conc["exports_compare"]["hhi"]
    dep_lead = (("Yes" if depends_yes else "No") + (", but " if depends_yes != rising else ", and ")
                + ("concentration is rising." if rising else "concentration is falling."))
    sen_highest = all(manuf[c.FOCUS][y1] > manuf[i][y1] for i in isos[1:])
    same_dir = all((manuf[i][y1] < manuf[i][y0]) == d["manuf_down"] for i in isos[1:])
    art_txt = artefact_sentence(st, names, y0)
    lead_x = st["leading_export_heading"]
    ig = p.get("import_gap_vs_comtrade")
    ig_name = ig["largest_partner_name"] if ig else "no single partner"

    T = []
    T += [
        "# 3. Openness and trade patterns",
        "",
        "Reference draft rendered by `analysis/s3/write_text.py` from the computed facts. Not shown on the site: the page is "
        "`content/s3.md`, hand-edited. Every number is computed by `analysis/s3/` from `data/clean/`. "
        "Chart ids in parentheses point to the figure that shows each claim.",
        "",
        "This section asks how open Senegal is, whether it runs trade deficits in goods and in services, what it sells and buys, "
        "with whom, how concentrated that trade is, and which way the mix has moved over twenty years. Levels (openness, balances) come "
        "from the World Bank's WDI. Product and partner shares come from CEPII's BACI database, which reconciles both partners' customs "
        "reports and runs from 2003 for Senegal through 2024. Senegal's own 2025 customs report to UN Comtrade adds the newest year "
        "(s3-baci-vs-wdi).",
        "",
        "## 3.1 How open is Senegal?",
        "",
        f"Openness is exports plus imports of goods and services over GDP. Senegal's ratio rose from {f(o['sen_openness_start'])}% in "
        f"{o['start_year']} to {f(o['sen_openness_latest'])}% in {o['latest_year']}, with a peak of {f(o['sen_openness_peak'])}% in "
        f"{o['sen_openness_peak_year']} (s3-openness). Over {o['compared_years'][0]} to {o['compared_years'][1]} it averaged "
        f"{f(o['sen_openness_mean'])}%, {above} the Sub-Saharan Africa aggregate's {f(o['ssf_openness_mean'])}% (s3-openness).",
        "",
        f"In {o['rank_year']}, the latest year with broad coverage, Senegal ranks {r['global']} of {r['global_n']} economies worldwide and "
        f"{r['regional']} of {r['regional_n']} in Sub-Saharan Africa, where 1 is the most open (s3-openness-rank). That makes it {ssa_pos} "
        f"(median {f(o['ssa_median_rank_year'])}%) but {world_pos} (median {f(o['world_median_rank_year'])}%). Among the peers, "
        + ", ".join(f"{names[i]} is {f(o['peers_latest'][i]['value_rank_year'])}% (rank {o['peer_ranks'][i]['global']} of {o['peer_ranks'][i]['global_n']})"
                    for i in isos[1:]) + " (s3-openness-rank). Small economies tend to look more open than large ones, so the ratio says more about "
        "size and structure than about policy (class, Sep 8, config/class_links.json).",
        "",
        f"Senegal's openness is {heavy}. In {o['latest_year']} imports were {f(o['sen_imports_gdp_latest'])}% of GDP and exports "
        f"{f(o['sen_exports_gdp_latest'])}% (s3-exports-imports-gdp).",
        "",
        "[[chart:s3-openness]]",
        "",
        "[[chart:s3-openness-rank]]",
        "",
        "[[chart:s3-exports-imports-gdp]]",
        "",
        "## 3.2 Trade balance: goods and services, charted separately",
        "",
        f"Senegal has run a goods deficit in every one of the {g['years']} years from {b['first_year']} to {b['latest_year']} (s3-goods-balance). "
        f"In {b['latest_year']} goods exports were {f(g['exports_latest_bn'])} billion dollars and goods imports {f(g['imports_latest_bn'])} billion, "
        f"a gap of {f(abs(g['balance_latest_bn']))} billion or {f(abs(g['balance_latest_gdp']))}% of GDP (s3-goods-balance). "
        + widest_txt
        + f" Exports grew {f(g['exports_growth_x'])} times since {b['first_year']} while imports grew "
        f"{f(g['imports_growth_x'])} times (s3-goods-balance).",
        "",
        f"Services are a much smaller flow. Exports were {f(sv['exports_latest_bn'])} billion and imports {f(sv['imports_latest_bn'])} billion in "
        f"{b['latest_year']}, a deficit of {f(abs(sv['balance_latest_bn']))} billion or {f(abs(sv['balance_latest_gdp']))}% of GDP (s3-services-balance). "
        f"The services balance has not shown a surplus in any year since {b['first_year']}, and it averaged {f(abs(sv['mean_balance_gdp']))}% of GDP "
        "in deficit (s3-services-balance-peers). Services are measured less well than goods, which are recorded at customs, so the small services "
        "numbers carry more uncertainty (class, Sep 8, config/class_links.json).",
        "",
        ("Against the peers, Senegal has the widest goods deficit. " if widest else "Against the peers: ") + " ".join(
            f"{names[i]} had a goods balance of {f(g['peers_balance_gdp_latest'][i]['value'])}% of GDP in {g['peers_balance_gdp_latest'][i]['year']}."
            for i in isos[1:]) + f" Senegal's was {f(g['balance_latest_gdp'])}% in {b['latest_year']} (s3-goods-balance-peers). "
        + ("Services deficits are common to all four, " if all_svc_deficit else "Peers' services balances: ")
        + ", ".join(f"{names[i]} {f(sv['peers_balance_gdp_latest'][i]['value'])}%" for i in isos[1:])
        + f" against Senegal's {f(sv['balance_latest_gdp'])}% (s3-services-balance-peers).",
        "",
        f"The current account adds net income and transfers, including remittances, to the trade balance. Senegal's current account was in deficit in "
        f"{ca['years_in_deficit']} of {ca['years']} years, averaging {f(abs(ca['sen_mean']))}% of GDP, and reached {f(abs(ca['sen_latest']))}% in "
        f"{ca['sen_latest_year']} (s3-current-account). That is smaller than the goods and services gap of {f(abs(ca['gs_balance_gdp_same_year']))}% in "
        "the same year, so transfers offset part of the trade deficit (s3-current-account). Senegal's balance-of-payments series end in "
        f"{b['latest_year']}.",
        "",
        "[[chart:s3-goods-balance]]",
        "",
        "[[chart:s3-services-balance]]",
        "",
        "[[chart:s3-goods-balance-peers]]",
        "",
        "[[chart:s3-services-balance-peers]]",
        "",
        "[[chart:s3-current-account]]",
        "",
        "## 3.3 What Senegal exports and imports",
        "",
        f"Senegal's goods exports were {f(st['export_total_latest_bn'])} billion dollars in {y1} in BACI (s3-export-structure). Fuels (HS 27) were "
        f"{f(exd[y1]['Fuels (HS 27)'])}% of them, other mining products led by gold {f(exd[y1][mining_label])}%, agriculture and food "
        f"{f(exd[y1]['Agriculture and food'])}%, manufacturing {f(exd[y1]['Manufacturing'])}%, chemicals {f(exd[y1]['Chemicals'])}% and fish "
        f"{f(exd[y1]['Fish'])}% (s3-export-structure, s3-composition-shift-table).",
        "",
        f"The top ten HS4 headings make up {f(st['top10_export_share_latest'])}% of exports (s3-top-exports). The largest are HS {st['top_exports'][0][0]} "
        f"({st['top_exports'][0][1]}) at {f(st['top_exports'][0][-1])}%, HS {st['top_exports'][1][0]} ({st['top_exports'][1][1]}) at "
        f"{f(st['top_exports'][1][-1])}% and HS {st['top_exports'][2][0]} ({st['top_exports'][2][1]}) at {f(st['top_exports'][2][-1])}% (s3-top-exports). "
        f"In {y0} the single largest heading was HS {lead_x[y0][0]} ({lead_x[y0][1]}) at {f(lead_x[y0][2])}% of exports, and in {ym} "
        f"HS {lead_x[ym][0]} ({lead_x[ym][1]}) at {f(lead_x[ym][2])}% (s3-top-exports).",
        "",
        f"Imports are a different picture. BACI puts them at {f(st['import_total_latest_bn'])} billion dollars in {y1}, above Senegal's own customs "
        f"figure, so shares matter more than the level (s3-import-structure, s3-baci-vs-wdi). Manufacturing was {f(imd[y1]['Manufacturing'])}% of imports, "
        f"fuels {f(imd[y1]['Fuels (HS 27)'])}%, agriculture and food {f(imd[y1]['Agriculture and food'])}% and chemicals {f(imd[y1]['Chemicals'])}% "
        f"(s3-import-structure). The top ten import headings are only {f(st['top10_import_share_latest'])}% of imports, led by HS {st['top_imports'][0][0]} "
        f"({st['top_imports'][0][1]}) at {f(st['top_imports'][0][-1])}% and HS {st['top_imports'][2][0]} ({st['top_imports'][2][1]}) at "
        f"{f(st['top_imports'][2][-1])}% (s3-top-imports)."
        + (" Imports are spread across many products, exports across few." if st["top10_import_share_latest"] < st["top10_export_share_latest"] else ""),
        "",
        "[[chart:s3-export-structure]]",
        "",
        "[[chart:s3-top-exports]]",
        "",
        "[[chart:s3-import-structure]]",
        "",
        "[[chart:s3-top-imports]]",
        "",
        "## 3.4 Who Senegal trades with",
        "",
        f"The top ten destinations took {f(p['top10_export_share'])}% of goods exports in {L} (s3-export-partners). "
        + ", ".join(f"{t['name']} {f(t['share_latest'])}%" for t in tx[:5]) + f" lead the list (s3-export-partners). "
        f"{riser_names[0]} and {riser_names[1]} rose most since {o['start_year']} (s3-partner-shares). The main products differ by destination: "
        + ", ".join(f"{next(t['name'] for t in tx if t['iso3'] == i)} buys mainly {p['partner_top_products'][i][0]['sub_group'].lower()} "
                    f"({f(p['partner_top_products'][i][0]['share_of_trade_with_partner'], 0)}% of exports to it)" for i in list(p["partner_top_products"])[:4])
        + " (s3-partner-shares).",
        "",
        ("Regional markets matter more for exports than for imports. " if ecowas_x > ecowas_m else "Regional markets matter more for imports than for exports. ")
        + f"{f(blx[bl_keys[0]])}% of exports went to the other WAEMU members and "
        f"{f(blx[bl_keys[0]] + blx[bl_keys[1]])}% to ECOWAS as it stood in the data years, against {f(blm[bl_keys[0]] + blm[bl_keys[1]])}% of imports "
        "(s3-export-destinations-blocs). Burkina Faso, Mali and Niger left ECOWAS in January 2025, after the last BACI year, so they still count as "
        "members here. The exit date comes from config/peers.json, verified by T1.5 against the BCEAO chronology, an approved source. "
        "The ECOWAS press statement of 29 January 2025 says the same but is an official text pending clearance (G1.9).",
        "",
        f"On the import side the top ten sources supplied {f(p['top10_import_share'])}% of imports in {L}: " + ", ".join(
            f"{t['name']} {f(t['share_latest'])}%" for t in tm[:5]) + " (s3-import-partners). Senegal's own report to UN Comtrade for "
        f"{p['comtrade_year']} {ranking_phrase(p)}, with a {'smaller' if china_m['share_comtrade'] < china_m['share_latest'] else 'larger'} China share, "
        f"{f(china_m['share_comtrade'])}% against {f(china_m['share_latest'])}% in BACI, "
        f"or {f(china_m['value_comtrade_bn'], 2)} versus {f(china_m['value_bn'], 2)} billion dollars (s3-import-partners). {gap_sentence(p)}",
        "",
        "[[chart:s3-export-partners]]",
        "",
        "[[chart:s3-import-partners]]",
        "",
        "[[chart:s3-partner-shares]]",
        "",
        "[[chart:s3-export-destinations-blocs]]",
        "",
        "## 3.5 Does Senegal depend on one or two partners?",
        "",
        f"{dep_lead} The top destination, {conc['exports']['top1_name']}, took {f(conc['exports']['top1_share'])}% of exports in {L} "
        f"and the top two {f(conc['exports']['top2_share'])}% (s3-concentration-table). The Herfindahl index of export destinations was "
        f"{f(conc['exports']['hhi'], 3)}, the equivalent of about {f(conc['exports']['effective_partners'])} equal-sized partners (s3-partner-hhi-exports). "
        f"That ranks {rx['global']} of {rx['global_n']} economies worldwide and {rx['regional']} of {rx['regional_n']} in Sub-Saharan Africa, where 1 is the most "
        f"diversified, against a median of {f(p['median_export_hhi_ranked'], 3)} (s3-partner-hhi-exports). In {p['compare_year']} the index was "
        f"{f(conc['exports_compare']['hhi'], 3)} and the rank {conc['rank_exports_compare']['global']} of {conc['rank_exports_compare']['global_n']}, "
        + (f"so the growth of exports to {riser_txt_c} has made exports more concentrated" if rising
           else f"so exports became less concentrated even as sales to {riser_txt_c} grew")
        + " (s3-partner-hhi-exports, s3-partner-shares).",
        "",
        ("Imports are more spread out than exports. " if conc["imports"]["hhi"] < conc["exports"]["hhi"] else "Imports are more concentrated than exports. ")
        + f"The import HHI was {f(conc['imports']['hhi'], 3)}, about {f(conc['imports']['effective_partners'])} equal-sized suppliers, "
        f"ranking {rm['global']} of {rm['global_n']} worldwide and {rm['regional']} of {rm['regional_n']} in Sub-Saharan Africa (s3-partner-hhi-imports). "
        "Among the peers, " + ", ".join(f"{names[i]}'s export HHI was {f(p['concentration'][i]['exports']['hhi'], 3)} with "
                                        f"{p['concentration'][i]['exports']['top1_name']} at {f(p['concentration'][i]['exports']['top1_share'])}%"
                                        for i in isos[1:]) + " (s3-concentration-table)."
        + (" " + " ".join(f"{names[i]}'s {L} BACI data is incomplete, so its {L} figures are not reliable (s3-concentration-table)."
                          for i in p["incomplete_peers_latest_year"])
           if p["incomplete_peers_latest_year"] else ""),
        "",
        "[[chart:s3-partner-hhi-exports]]",
        "",
        "[[chart:s3-partner-hhi-imports]]",
        "",
        "[[chart:s3-concentration-table]]",
        "",
        "## 3.6 Twenty years: toward commodities, manufacturing or services?",
        "",
        f"{d['comm_lead']} Primary commodities were {f(cm[y0]['Primary commodities'])}% of goods exports in {y0}, {f(cm[ym]['Primary commodities'])}% in "
        f"{ym} and {f(cm[y1]['Primary commodities'])}% in {y1} (s3-composition-shift-table). Fuels plus other mining went from "
        f"{f(exd[y0]['Fuels (HS 27)'] + exd[y0][mining_label])}% to {f(exd[y1]['Fuels (HS 27)'] + exd[y1][mining_label])}% of exports, while chemicals "
        f"plus manufacturing went from {f(exd[y0]['Chemicals'] + exd[y0]['Manufacturing'])}% to {f(exd[y1]['Chemicals'] + exd[y1]['Manufacturing'])}% and "
        f"fish from {f(exd[y0]['Fish'])}% to {f(exd[y1]['Fish'])}% (s3-composition-shift-table). "
        + ("The import mix barely moved: " if abs(imd[y1]["Manufacturing"] - imd[y0]["Manufacturing"]) < 5 else "The import mix shifted too: ")
        + f"manufacturing was {f(imd[y0]['Manufacturing'])}% of imports in {y0} and {f(imd[y1]['Manufacturing'])}% in {y1} (s3-composition-shift-table).",
        "",
        f"The manufactures share of exports {'fell' if d['manuf_down'] else 'rose'} from {f(manuf['SEN'][y0])}% to {f(manuf['SEN'][y1])}% (s3-commodity-shift). "
        + ("Senegal still exports more manufactures than its peers, " if sen_highest else "Peers in the same year: ")
        + ", ".join(f"{names[i]} {f(manuf[i][y1])}%" for i in isos[1:])
        + (f" in {y1}, and the direction is the same" if same_dir else f" in {y1}") + " (s3-commodity-shift)."
        + (" " + art_txt if art_txt else "")
        + f" In class, East Asia's RCA charts showed {'the opposite move' if d['toward_comm'] else 'a similar move'}, from apparel into machinery "
        "and electronics (class, Sep 24, config/class_links.json).",
        "",
        f"{d['services_lead']} Services were {f(ss['sen_exports_first'])}% of total exports in {b['first_year']}, peaked at {f(ss['sen_exports_peak'])}% in "
        f"{ss['sen_exports_peak_year']} and were {f(ss['sen_exports_latest'])}% in {b['latest_year']} (s3-services-share).",
        "",
        f"Oil is the newest force. Fuels were {f(fu['baci_hs27_share_start'])}% of goods exports in {o['start_year']} and "
        f"{f(fu['baci_hs27_share_prev'])}% in {fu['baci_latest_year'] - 1}, when refined products were {f(fu['baci_refined_share_of_fuels_prev'])}% of "
        f"fuel exports (s3-fuel-export-share). In {fu['baci_latest_year']} crude oil exports of "
        f"{f(fu['baci_crude_usd_bn_latest'], 2)} billion dollars appeared in BACI and fuels reached {f(fu['baci_hs27_share_latest'])}% of exports "
        f"(s3-fuel-export-share). Senegal's own {fu['comtrade_latest_year']} report, the only source for that year, puts crude at "
        f"{f(fu['comtrade_crude_usd_bn_latest'], 2)} billion dollars and all fuels at {f(fu['comtrade_hs27_share_latest'])}% of exports, with refined "
        f"products staying near {f(fu['comtrade_refined_usd_bn_latest'], 2)} billion (s3-fuel-exports-comtrade). Petroleum gas exports (HS 2711) rose from "
        f"{f(fu['comtrade_gas_usd_bn_prev'], 2)} billion in {fu['comtrade_latest_year'] - 1} to {f(fu['comtrade_gas_usd_bn_latest'], 2)} billion in "
        f"{fu['comtrade_latest_year']} (s3-fuel-exports-comtrade). The heading itself is not new: Senegal's report already had "
        + " and ".join((f"{f(v)} million dollars of it in {y}" if k == 0 else f"{f(v)} million in {y}") for k, (y, v) in
                       enumerate((y, v) for y, v in fu["comtrade_gas_usd_mn_by_year"].items() if int(y) < fu["comtrade_latest_year"]))
        + f" (s3-fuel-exports-comtrade). What is new in {fu['comtrade_latest_year']} is LNG: ANSD's monthly trade bulletin first records LNG exports in "
        f"{fu['ansd_lng_first_month_label']} (s3-fuel-exports-comtrade, s9-timeline). On the same report, fuels and mining together "
        f"were {f(ct_sh['Fuels and mining'])}% of goods exports in {ctl} (s3-structure-2025-comtrade). This is the backdrop for the case study in section 9.",
        "",
        "[[chart:s3-composition-shift-table]]",
        "",
        "[[chart:s3-commodity-shift]]",
        "",
        "[[chart:s3-services-share]]",
        "",
        "[[chart:s3-fuel-export-share]]",
        "",
        "[[chart:s3-fuel-exports-comtrade]]",
        "",
        "[[chart:s3-structure-2025-comtrade]]",
        "",
        "## A note on the data",
        "",
        f"Senegal's trade has three official-looking sizes. Over {dq['bop_years'][0]} to {dq['bop_years'][1]}, BACI's import figure for Senegal was "
        f"{f(dq['imports_gap_bop_min'])}% to {f(dq['imports_gap_bop_max'])}% above the World Bank's balance-of-payments figure, with a median gap of "
        f"{f(dq['imports_gap_bop_median'])}% (s3-baci-vs-wdi). Exports differ less, with a median gap of {f(dq['exports_gap_bop_median'])}% (s3-baci-vs-wdi). "
        "BACI reports imports FOB, with shipping and insurance stripped out, so valuation alone would make its figure smaller than Senegal's CIF "
        "customs figure, not larger (CEPII BACI documentation, see the s3-baci-vs-wdi note). "
        f"The gap comes from partners reporting more shipped to Senegal than Senegal records receiving, with {ig_name} the largest piece (s3-import-partners). "
        "Goods landing in Dakar for inland neighbours, under-recorded imports and timing differences are possible reasons, not findings. That is why this "
        "section uses WDI for levels and BACI for shares.",
        "",
        f"Two more cautions. {y1} is the least complete BACI year, so its shares can move when CEPII revises. And in {ov['year']}, the one year both BACI and "
        f"Senegal's Comtrade report cover, the largest difference in broad-group export shares is {f(ov['max_abs_points'])} points, in {ov['max_group']} "
        "(s3-structure-2025-comtrade).",
        "",
        "[[chart:s3-baci-vs-wdi]]",
        "",
        "Row 3.7, whether Senegal's trade follows gravity, is answered on the gravity page.",
        "",
    ]
    return "\n".join(T)


def check_style(text: str, path: pathlib.Path) -> None:
    bad = []
    if "—" in text or "–" in text:
        bad.append("em or en dash")
    if ";" in text:
        bad.append("semicolon")
    if bad:
        raise ValueError(f"{path}: site text contains {', '.join(bad)}")


def main(facts: dict | None = None) -> None:
    F = facts if facts is not None else load_facts()
    # facts passed in memory may have int year keys, normalise through JSON at full precision
    # (nd=None), so text rounds each number once, in fmt(), from the unrounded value
    F = json.loads(json.dumps(c._clean(F, nd=None)))
    tk = takeaways(F)
    ct = content(F)
    tk_path = c.OUT / "takeaways.md"
    ct_path = c.OUT / "page_draft.md"  # reference only, never content/s3.md (T3.4)
    check_style(tk, tk_path)
    check_style(ct, ct_path)
    tk_path.write_text(tk, encoding="utf-8")
    ct_path.write_text(ct, encoding="utf-8")
    print("wrote", tk_path, "and", ct_path)


if __name__ == "__main__":
    main()
