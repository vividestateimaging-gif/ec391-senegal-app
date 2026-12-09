"""Write analysis/s7/takeaways.md (rubric rows 7.1 to 7.7) from the section 7 facts and charts.

Every number comes from analysis/s7/facts/*.json or charts/s7-*.json, which the other scripts in this folder compute
from data/clean/, config/ and research/policy-brief.md (read by regex). Chart takeaways are quoted as they are, so
the text and the charts cannot disagree. Class links are read from config/class_links.json.
Run after brief_facts.py, tariffs.py, agreements.py, ntm.py, investment.py and zones_restrictions.py (run_all.py).
Run: .venv/bin/python analysis/s7/write_text.py
"""
from __future__ import annotations

import glob
import json
import pathlib

import common as c

OUT = c.OUT / "takeaways.md"
NAMES = c.names()
PEERS = c.peer_isos()
T, A, N = c.read_facts("tariffs"), c.read_facts("agreements"), c.read_facts("ntm")
I, Z, B = c.read_facts("investment"), c.read_facts("zones"), c.read_facts("brief")
BF, BS = B["facts"], B["sources"]
pct, fmt = c.pct, c.fmt


def chart(cid: str) -> dict:
    with open(c.CHARTS / f"{cid}.json", encoding="utf-8") as fh:
        return json.load(fh)


def tk(cid: str) -> str:
    return chart(cid)["takeaway"]


def ranks(d: dict) -> str:
    return (f"{d['global']} of {d['global_n']} worldwide and {d['regional']} of {d['regional_n']} in Sub-Saharan "
            f"Africa")


# Gate 2, D11: these lines feed the Methods page, so the official texts are named in plain words, never by their
# decision id. Same list as common.py's G1.9 note and the app's Methods page.
OFFICIAL_TEXTS = ("ECOWAS, the African Union and AfCFTA Secretariat, USTR and the Federal Register, the US public law on "
                  "AGOA, and Senegal's Journal officiel via FAOLEX")
# The official texts were never cleared, so the fallbacks are final (DECISIONS.md C3, 8 Dec 2026). The same evening
# Cayden restored three facts with a label (R1 to R3), so the build runs in the restored mode. The final wording is kept
# for test_g19_modes.py. The fallbacks named here are the sources the charts keep for the other points: the BCEAO
# chronology (exits), the WTO RTA database (AfCFTA), the WTO preference database (AGOA) and the WTO review's Senegal
# annex (zone law).
FALLBACKS = ("the BCEAO chronology for the ECOWAS exits, the WTO's agreements database for the AfCFTA, the WTO's "
             f"preference database for AGOA and the {BS['W2']['year']} WTO review for the zone law")
G19_STATE = {"restored": "left out, except three facts restored with a label (see the section on official texts "
                         "below)",
             "final": "left out, because we did not get those texts cleared as sources. Where an approved source "
                      "covers the same point, that source is used instead"}[c.G19_STATUS]
G19_HEAD = {"restored": "Official texts: three facts restored with a label, the rest left out",
            "final": "Official texts we did not use (not cleared)"}[c.G19_STATUS]
G19_INTRO = {"restored": (f"We did not get the professor's clearance for official texts ({OFFICIAL_TEXTS}), so the site "
                          "does not rely on them, with one exception. Three facts in this section come back, each "
                          f"followed by {c.LABEL} where it appears: Senegal's AfCFTA ratification date and trading "
                          "status (African Union, AfCFTA Secretariat), AGOA's end date (the US public law that set it) "
                          "and the zone tax with the export-threshold rule (Senegal's zone incentives law). They are "
                          "dates and legal terms only, and no computed number, rank or chart series rests on them. "
                          "Every other fact that rested only on an official text is left out, and where an approved "
                          f"source covers the same point it is shown instead: {FALLBACKS}."),
             "final": (f"We did not get the professor's clearance for official texts ({OFFICIAL_TEXTS}), so the site "
                       "does not rely on them. Each fact below rested only on one of them and is left out of the "
                       f"charts. Where an approved source covers the same point, it is shown instead: {FALLBACKS}. "
                       "Items left out:")}[c.G19_STATUS]

# The manifest's task column holds build-task labels that readers can't decode (Gate 2, D11), so the data-quality
# note says what each one was (reviews/wave1/T1.5.md, and the raw rows' notes in data/MANIFEST.csv). A label not
# listed here stops the build instead of printing it.
MANIFEST_TASKS = {"T1.5": "from the cleaning step of our first policy data pull",
                  "A3-cayden-browser": "built from the UNCTAD IIA Navigator tables copied by hand in a browser"}


def manifest_task(task) -> str:
    if task not in MANIFEST_TASKS:
        raise ValueError(f"no plain-words name for manifest task {task!r}. Add one to MANIFEST_TASKS in write_text.py")
    return MANIFEST_TASKS[task]


# ---------------------------------------------------------------- 7.1
ra, rtw, rpk = T["ranks"]["applied_all"], T["ranks"]["applied_tw"], T["ranks"]["peaks"]
ab, bd = T["above_binding"], T["bound"]
row71 = (f"**Senegal has been a WTO member since {c.iso_date(T['wto']['member_since'])} (GATT since "
         f"{c.iso_date(T['wto']['gatt_since'])}) and is on the WTO's list of least developed countries. Its average MFN "
         f"applied tariff is {pct(ra['value'])} ({T['applied_year']}), the ECOWAS common external tariff, which ranks "
         f"{ranks(ra)} (1 = lowest, a rank shared with the {ra['global_tie'] - 1} other economies on the same rate).** "
         f"Peaks: {pct(T['peaks']['all'])} of tariff subheadings are above {T['peak_line']}%, "
         f"the WTO's international peak line ({ranks(rpk)}, 1 = fewest), and the top rate is {pct(bd['applied_max'], 0)}. "
         f"Senegal binds every line at no more than {pct(bd['max'], 0)}, so the common tariff's top band breaks its WTO "
         f"ceiling on {pct(ab['ag'])} of agricultural and {pct(ab['nonag'])} of non-agricultural subheadings "
         f"({BF['bound_range']['values']['lines']} tariff lines in the WTO's last review). Weighted by what it imports, "
         f"the tariff is {pct(rtw['value'])} ({rtw['year_label']}), which ranks {ranks(rtw)}. "
         f"Detail: {tk('s7-tariff-peers')} {tk('s7-bound-applied')}")
charts71 = "s7-tariff-ranks, s7-tariff-peers, s7-bound-applied, s7-cet-bands"

# ---------------------------------------------------------------- 7.2
ma = T["market_access"]
ro = T["rules_of_origin"]
dep = A["depth"]
sp = A["scope_phrase"]
row72 = (f"**{tk('s7-agreements')}** Dates and scope: WAEMU signed {c.iso_date(A['waemu']['treaty_signed'])}, in force "
         f"{c.iso_date(A['waemu']['treaty_in_force'])} and a customs union since {A['waemu']['cu_date']} "
         f"({sp['688']}). ECOWAS revised treaty signed {c.iso_date(A['ecowas']['revised_signed'])}, in "
         f"force {c.iso_date(A['ecowas']['in_force_wto'])} ({sp['367']}). AfCFTA in force "
         f"{c.iso_date(A['afcfta']['in_force'])} ({sp['988']}). "
         + (f"Senegal ratified it on {A['afcfta']['sen_ratified']} but does not yet trade under AfCFTA preferences, "
            f"because its tariff schedule is not yet in national law {c.LABEL}. "
            if A["afcfta"]["status_restored"] else "")
         + (f"AGOA, the US one-way preference, runs to {A['agoa']['end']} under Public Law {A['agoa']['public_law']}, "
            f"signed on {A['agoa']['signed']} {c.LABEL}. " if A["agoa"]["restored"] else "")
         + f"The preferences matter: in Senegal's top "
         f"markets the normal MFN duty would average {pct(ma['mfn_weighted'])}. With the best preference each good can "
         f"claim, the duty falls to {pct(ma['after_pref'])} and {pct(ma['duty_free_value'], 0)} of export value could "
         f"enter duty-free (s7-market-access). That is the best case, because the WTO measures each margin against \"the "
         f"{ma['method']['margin']}\". Rules of origin decide which goods get the regional preference. As of the "
         f"{ro['review_year']} WTO review, an industrial good made with inputs from outside WAEMU must change its "
         f"four-digit tariff heading or have at least {ro['pct']}% of its ex-factory price added inside the bloc (para "
         f"{ro['para_rule']}), the firm and each product need approval, and ECOWAS's rules are mostly the same. Goods "
         f"made with duty-free inputs, as in free zones, qualify only once those duties are paid (para "
         f"{ro['para_zones']}), and problems in applying duty-free entry for originating goods "
         f"\"{ro['limit_words']}\" (para {ro['para_limits']}). At the end of {ro['senegal']['year']}, "
         f"{ro['senegal']['firms']} Senegalese firms were approved, with {fmt(ro['senegal']['products'], 0)} products "
         f"(s7-market-access).")
charts72 = "s7-agreements, s7-market-access"

# ---------------------------------------------------------------- 7.3
# The chart takeaway already gives the member counts and the key dates, so the row adds only what it lacks.
e = A["ecowas"]
cub = A["waemu"]["cu_bceao"]
row73 = (f"**{tk('s7-integration-stages')}** WAEMU's customs union date is the WTO's, and the BCEAO chronology gives the "
         f"same date in its table row for {cub['year']} (page {cub['pdf_page']} of the PDF). The ECOWAS exit date is "
         f"from the BCEAO. Both blocs have applied the ECOWAS "
         f"common external tariff since {e['cet_start']}, and neither is a full common market yet. "
         f"{tk('s7-bloc-members')}")
charts73 = "s7-integration-stages, s7-bloc-members, s7-cet-bands"

# ---------------------------------------------------------------- 7.4
ny, cov = N["years"], N["coverage"]
sh = N["sen_share"]
fz = N["wto_2017"]["freezes"]
row74 = (f"**In Senegal's latest UNCTAD inventory ({ny['SEN']}, {N['age_sen']} years old when pulled), "
         f"{pct(sh['A'], 0)} of {fmt(N['sen_total'], 0)} non-tariff measure records were food-safety (SPS) rules, "
         f"{pct(sh['B'], 0)} product standards (TBT) and {pct(sh['E'])} licences, quotas or bans. They covered "
         f"{pct(cov['SEN']['imp_cov'], 0)} of import value and {pct(cov['SEN']['imp_freq'], 0)} of imported products.** "
         f"Peers: Côte d'Ivoire {pct(cov['CIV']['imp_cov'], 0)} ({ny['CIV']}), Ghana {pct(cov['GHA']['imp_cov'], 0)} "
         f"({ny['GHA']}), no data for {c.names_list([NAMES[i] for i in N['missing']])}. No NTM rank is given because "
         f"only these few inventories are on file. The WTO's last review ({BS['W2']['year']}) adds that Senegal has no "
         f"import licensing regime but freezes onion imports from {fz['on_from']} to {fz['on_to']} and potato imports "
         f"from {fz['po_from']} to {fz['po_to']}, and has banned poultry imports since {N['wto_2017']['poultry_since']}. "
         f"Detail: {tk('s7-ntm-sectors')}")
charts74 = "s7-ntm-chapters, s7-ntm-coverage, s7-ntm-sectors, s7-restrictions"

# ---------------------------------------------------------------- 7.5
fd = I["fdi"]
row75 = (f"**Senegal has {I['n_in_force']} bilateral investment treaties in force out of {I['n_bits']} signed "
         f"({I['n_partners']} partners), plus {I['n_tips']} other treaties with investment provisions "
         f"({I['tip_status'].get('In force', 0)} in force), per the UNCTAD IIA Navigator.** In force with: "
         f"{I['in_force_list']}. Signed but not in force: {I['signed_only_list']}. "
         f"{tk('s7-bits-fdi-sources')} The WTO's {I['wto_2017']['asof']} count ({I['wto_2017']['signed']} signed, "
         f"{I['wto_2017']['in_force']} in force) is now history, because UNCTAD dates all {I['in_force_by_2016_now']} "
         f"current entries into force before {I['wto_2017']['asof']}.")
charts75 = "s7-bits-table, s7-bits-timeline, s7-bits-fdi-sources, s7-investment-provisions"

# ---------------------------------------------------------------- 7.6
sz = Z["sez"]
ex = sz["exemptions"]
row76 = (f"**{tk('s7-sez-regime')}** The Diass zone (created {sz['diass']['month']}) asks firms to invest at least CFAF "
         f"{sz['diass']['invest']} million, create {sz['diass']['jobs']} jobs and export {sz['diass']['export']}% of "
         f"turnover, and the old free export enterprises had to export {sz['efe_reexport']}% of output. "
         + (f"Law {sz['law_tax']} on zone incentives adds that approved zone firms pay a {sz['domestic_tax']}% tax on "
            f"the turnover they make inside Senegal and can have their approval withdrawn if they miss the export "
            f"threshold {c.LABEL}. " if sz["domestic_tax_restored"] else "")
         + f"The WTO calls "
         f"the zone regimes Senegal's main export-promotion tools, but its {BS['W2']['year']} review gives no count of "
         f"zone firms, jobs or exports. Its table of tax exemptions under all incentive regimes (CFAF "
         f"{fmt(ex['last_total'])} billion in {ex['last_year']}, {pct(ex['last_pct_revenue'])} of fiscal revenue, "
         f"{fmt(ex['last_mining'])} billion of it under the Mining Code) has no line for the zones. The "
         f"{sz['code_2025']} Investment Code adds targeted incentives for projects outside Dakar (UNCTAD). No approved "
         f"source measures FDI in the zones, in {BS['W2']['year']} or since, so the role in FDI is answered only "
         f"indirectly.")
charts76 = "s7-sez-regime, s7-bits-fdi-sources"

# ---------------------------------------------------------------- 7.7
row77 = f"**{tk('s7-restrictions')}**"
charts77 = "s7-restrictions, s7-bound-applied"

rows = [("7.1 WTO membership, average MFN applied tariff, peak tariffs", row71, charts71),
        ("7.2 PTAs: partner, year in force, scope", row72, charts72),
        ("7.3 Regional bloc and stage of integration", row73, charts73),
        ("7.4 Non-tariff measures (TRAINS): SPS, TBT, licensing", row74, charts74),
        ("7.5 BITs in force: how many, which partners", row75, charts75),
        ("7.6 SEZs and export processing zones, role in FDI", row76, charts76),
        ("7.7 Recent restrictions or controversies", row77, charts77)]

# ---------------------------------------------------------------- ranks
rank_lines = []
for key, d in T["ranks"].items():
    tie = ("No other economy has exactly this value." if d["global_tie"] == 1 else
           f"{d['global_tie']} economies share this exact value worldwide, {d['regional_tie']} in the region.")
    rank_lines.append(f"- {d['label']}, {d.get('year_label') or d['sen_year'] or 'WTO schedule'}: Senegal {pct(d['value'])}. "
                      f"{d['global']} of {d['global_n']} worldwide, {d['regional']} of {d['regional_n']} in Sub-Saharan "
                      f"Africa (1 = {d['meaning']}). {tie}")

# ---------------------------------------------------------------- data quality
dc = {x["desta_number"]: ", ".join(f"{k} {v}" for k, v in x["years"].items()) for x in A["date_checks"]}
TPR_YEAR = BS["W2"]["year"]
dq = [
    f"- Tariff rank ties: every ECOWAS member on the common tariff has the same simple averages, so "
    f"{ra['global_tie']} economies share {pct(ra['value'])} ({c.names_list(sorted(NAMES.get(i, i) for i in ra['tied_isos']))}). "
    f"We give the best rank of the tie group and its size. Counted from the other end (1 = highest) the same "
    f"position is {ra['global_n'] - ra['global_last'] + 1} of {ra['global_n']}, which is how the sanity check in our "
    f"first data pull stated it.",
    f"- N for tariff ranks: {ra['global_n']} economies in the WTO tariff profiles with an applied average, the "
    f"European Union counted once. {ra['n_no_binding']} of them have no WTO bound schedule in the file. Sub-Saharan "
    f"Africa N = {ra['regional_n']} of {ra['n_ssa_region']} World Bank Sub-Saharan economies "
    f"({c.names_list(ra['missing_ssa'])} have no applied average in the file).",
    f"- {c.names_list([NAMES[i] for i in T['off_cet']])} is the only West African profile off the common tariff "
    f"({c.names_list([pct(v) for v in T['off_cet_values'].values()])}).",
    "- The WTO trade summary reports 'duty-free imports, all products' as 0 for ECOWAS members while the "
    "non-agricultural value is positive. The clean file flags it and we do not use it.",
    "- Bound and applied duty bands use different nomenclatures, as the WTO warns. Our applied-above-bound shares rest "
    f"on the fact that Senegal has {T['n_cet_bands']} applied rates that map one to one onto the WTO duty ranges "
    "(checked in tariffs.py).",
    f"- In-force years differ by source: ECOWAS revised treaty ({dc.get('367')}), WAEMU ({dc.get('688')}, DESTA and "
    f"UNCTAD count the treaty, the WTO the customs union). We use the WTO date and show both for WAEMU.",
    "- Scope uses DESTA's depth flags (substantive provisions only). Our policy research brief, reading DESTA's "
    "detailed coding, lists services and investment language for WAEMU and ECOWAS too. Both readings are correct for "
    "what they measure. AfCFTA's depth score is our own calculation with DESTA's published rule, not an official DESTA "
    "value.",
    "- DESTA and the WTO RTA list still show Burkina Faso, Mali and Niger in ECOWAS, and DESTA leaves Guinea out. "
    "Membership after the exits comes from the BCEAO chronology and config/peers.json.",
    f"- NTM inventories are old (Senegal {ny['SEN']}) and counts are product-measure records, so totals are not "
    f"comparable across countries. WITS has no NTM data for {c.names_list([NAMES[i] for i in N['missing']])}.",
    f"- BITs: the WTO's {I['wto_2017']['asof']} count ({I['wto_2017']['signed']} signed, {I['wto_2017']['in_force']} "
    f"in force) is lower than UNCTAD's current list for the same date. UNCTAD has updated its records since.",
    f"- data/MANIFEST.csv has {I['manifest']['stale_rows']} stale row for data/clean/policy_bits.csv "
    f"({manifest_task(I['manifest']['stale_task'])}, header only, 0 rows) besides the real one "
    f"({manifest_task(I['manifest']['real_task'])}, retrieved {I['manifest']['real_retrieved']}). Our charts cite "
    f"the real one. investment.py checks it exists.",
    f"- FDI by source is by immediate investor and {pct(fd['unspecified_share'], 0)} of Senegal's {fd['year']} stock "
    f"has no source economy, so the BIT coverage share is a lower bound on what we can see.",
    f"- Source discrepancies found when the data were first pulled: AfCFTA entry into force is "
    f"{c.iso_date(A['afcfta']['in_force'])} in "
    f"the WTO database and the AU status list but {A['afcfta']['au_page_date']} on one AU web page (we use the WTO "
    f"date). The WAEMU Treaty is dated {c.iso_date(A['waemu']['treaty_signed'])} by the BCEAO and the WTO database but "
    f"{BF['waemu_date_w3']['values']['date']} by the {TPR_YEAR} WTO review ({c.para(BF['waemu_date_w3']['cites'][0])}, "
    f"we use the first).",
    f"- The {TPR_YEAR} WTO review is the newest WTO review of Senegal, so facts drawn from it are labelled with its "
    f"year on the charts.",
    f"- WAEMU's rule of origin differs by source. The WTO's factual presentation of the treaty signed in "
    f"{A['waemu']['treaty_year']} gives the treaty annex's {A['waemu']['origin_pct_treaty_annex']}% value added, and "
    f"says the Council of Ministers may change it. The {TPR_YEAR} WTO review gives a change of four-digit tariff "
    f"heading or {A['waemu']['origin_pct']}% regional value added (para {A['waemu']['origin_para']}). We show the "
    f"{TPR_YEAR} rule and keep the older one in the chart note.",
    "- The IMF's 2025 paper on WAEMU trade integration (a Selected Issues paper, reprinted in its WAEMU country report) "
    "says all WAEMU members are AfCFTA parties and that implementation \"remains work in progress\" in WAEMU members, "
    "but it names no country's ratification date or trading status. So Senegal's AfCFTA ratification date and trading "
    "status rest on the African Union and the AfCFTA Secretariat, labeled as official text.",
]

# ---------------------------------------------------------------- official texts (not cleared, left out)
items = []
for p in sorted(glob.glob(str(c.FACTS_DIR / "pending_*.json"))):
    items += json.loads(pathlib.Path(p).read_text(encoding="utf-8"))["items"]
GROUPED = {"afcfta_stage_": "AfCFTA stage of each West African country (a column of the bloc table)",
           "ecowas_suspension_": None}
groups: dict[tuple, dict] = {}
for it in items:
    key = it["key"]
    gname = next((g for g in GROUPED if key.startswith(g)), key)
    gk = (it["chart"], gname)
    if gk not in groups:
        groups[gk] = {**it, "n": 0}
    groups[gk]["n"] += 1
restored_lines, left_lines = [], []
for (ch, g), it in groups.items():
    text = GROUPED.get(g) or it["text"]
    if g in GROUPED and GROUPED[g]:
        text = f"{text}, {it['n']} cells"
    line = f"- {ch}: {text} (source: {it['source']}, {it['url']})"
    (restored_lines if it["status"] == "restored" else left_lines).append(line)
if c.G19_STATUS == "restored":
    g19_block = (["Restored, each followed by the label where it appears:", ""] + (restored_lines or ["- none"])
                 + ["", "Left out:", ""] + (left_lines or ["- none"]))
else:
    g19_block = left_lines or ["- none"]

# ---------------------------------------------------------------- class links
links = json.loads((c.CONFIG / "class_links.json").read_text(encoding="utf-8"))
links = links if isinstance(links, list) else links.get("links", links)
cl = [f"- {x['concept']} ({x['lecture_date']}): {x['one_line']}" for x in links if str(x.get("section")) == c.SECTION]

lines = [
    "# Section 7 takeaways: trade policy",
    "",
    "Rendered by `analysis/s7/write_text.py` from `analysis/s7/facts/*.json` and `charts/s7-*.json`. Every number "
    "below was computed by the scripts in `analysis/s7/` from `data/clean/` and `config/`, or read by regex from "
    "`research/policy-brief.md` (approved WTO, UNCTAD and BCEAO sources, with paragraph citations) or from the saved "
    "WTO review PDFs in `data/raw/` (`analysis/s7/tpr_facts.py`). Sources: WTO, ITC and "
    "UNCTAD tariff profiles, DESTA, the WTO RTA and preference databases, UNCTAD TRAINS via WITS, the UNCTAD IIA "
    f"Navigator, the BCEAO, the {BS['W2']['year']} WTO Trade Policy Review and UNCTAD World Investment Reports. Ranks use 1 = best as "
    f"stated and always say 'of N'. Facts from official texts ({OFFICIAL_TEXTS}) are {G19_STATE}. "
    "Rebuild everything with `.venv/bin/python analysis/s7/run_all.py`.",
    "",
    "| Row | Answer | Charts |",
    "|---|---|---|",
]
for label, ans, ch in rows:
    if "|" in ans:
        raise ValueError(f"pipe in answer {label}")
    lines.append(f"| {label} | {ans} | {ch} |")
lines += ["", "## Ranks in this section (1 = best as stated, always of N)", ""] + rank_lines
lines += ["", "## Data-quality notes (for the Methods page and the AI checks)", ""] + dq
lines += ["", f"## {G19_HEAD}", "", G19_INTRO, ""] + g19_block
lines += ["", "## Class links (for the From class boxes, from config/class_links.json)", ""] + cl
text = "\n".join(lines) + "\n"
for ln in lines:
    if ln.startswith("- s7-") or ln.startswith("- ") and "(source:" in ln:
        continue  # pending list quotes source names and URLs as they are
    c.check_text(ln, "takeaways.md")
for i, ln in enumerate(text.splitlines(), 1):  # every line as written, the pending list and class links too (D11)
    c.check_internal_ids_line(ln, f"takeaways.md line {i}")
OUT.write_text(text, encoding="utf-8")
print("wrote", OUT.relative_to(c.ROOT), len(text), "characters,", len(restored_lines), "official-text items restored,",
      len(left_lines), "left out")
