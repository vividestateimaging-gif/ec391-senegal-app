"""Rubric 7.6 (special economic zones and their role in FDI) and 7.7 (recent restrictions or controversies).

Inputs: analysis/s7/facts/brief.json (2017 WTO review, UNCTAD WIR 2019 and 2026, read from research/policy-brief.md),
analysis/s7/facts/tpr.json (2017 WTO review facts the brief lacks: the free export enterprises' export obligation,
the 2009-2013 tax exemptions table and the check that the review counts no zone firms, jobs or exports, read from the
saved PDF by tpr_facts.py), data/clean/policy_case_facts.csv (BCEAO, and official texts pending G1.9),
policy_tariffs_duties_faced.csv (Mali as an export market), fdi_by_sector.csv (read only: BCEAO net FDI inflows by
sector, 2024), facts/tariffs.json, facts/agreements.json. Charts: s7-sez-regime, s7-restrictions.
Facts: analysis/s7/facts/zones.json
Run: .venv/bin/python analysis/s7/zones_restrictions.py   (after brief_facts.py, tariffs.py, agreements.py)
"""
from __future__ import annotations

import re

import pandas as pd

import common as c

SCRIPT = "analysis/s7/zones_restrictions.py"
NAMES = c.names()
BRIEF = c.read_facts("brief")
BF = BRIEF["facts"]
BS = BRIEF["sources"]
TAR = c.read_facts("tariffs")
AGR = c.read_facts("agreements")
TF = c.read_facts("tpr")["facts"]
EFE = TF["efe_reexport"]
EXM, EX = TF["exemptions"], TF["exemptions"]["values"]
ZC = TF["zone_counts"]

cf = c.load("policy_case_facts.csv", dtype=str).set_index("fact_id")


def fact_source(fid: str, name: str) -> dict:
    r = cf.loc[fid]
    return {"name": name, "url": r["source_url"], "retrieved": r["retrieved"]}


def cite(key: str, i: int = 0) -> str:
    return BF[key]["cite_text"][i]


def v(key: str, field: str) -> str:
    return BF[key]["values"][field]


LAW_ZONES = re.search(r"Loi n\S* (\d{4}\S\d{2})", cf.loc["sez_law_2017_06", "fact"]).group(1)
LAW_TAX = re.search(r"Loi n\S* (\d{4}-\d{2})", cf.loc["sez_cit_rate", "fact"]).group(1)
assert LAW_ZONES == v("sez_law", "law"), f"zone law number: FAOLEX {LAW_ZONES} vs WTO {v('sez_law', 'law')}"
SRC_SEZ_TAX = fact_source("sez_domestic_sales_tax", f"Senegal, Loi {LAW_TAX} on SEZ incentives (Journal officiel via FAOLEX)")
SRC_AFC_SEZ = fact_source("afcfta_sez_rule", "AfCFTA Council of Ministers, regulation on goods from special economic zones")
_sec_src = c.load("fdi_by_sector.csv")["source"].iloc[0]
BOP_YEAR = re.search(r"Senegal (\d{4})", _sec_src).group(1)
SRC_BCEAO_BOP = c.manifest_source(f"data/raw/bceao/bceao_bdp_peg_senegal_{BOP_YEAR}.pdf",
                                  f"BCEAO, balance of payments and international investment position of Senegal, {BOP_YEAR}")
SRC_USTR = fact_source("us_poultry_ban_claim", "USTR, Federal Register notice of "
                       + c.iso_date(cf.loc["us_poultry_ban_claim", "date_or_period"]) + " (trade barriers)")
SRC_ECOWAS_EXIT = fact_source("ecowas_aes_exit", "ECOWAS Commission press statement on the withdrawals")
SRC_ECOWAS_WARN = fact_source("ecowas_cu_bilateral_warning", "ECOWAS, final communique of the summit of "
                              + c.iso_date(cf.loc["ecowas_cu_bilateral_warning", "date_or_period"]))
faced = c.load("policy_tariffs_duties_faced.csv")
SRC_PROFILE = c.clean_source(faced[faced["iso3"] == c.FOCUS], "WTO, ITC and UNCTAD, tariff profile of Senegal, part B")
chrono = c.load("policy_blocs.csv", dtype=str)
chrono = chrono[chrono["bloc"].str.startswith("AES")].iloc[0]
SRC_CHRONO = c.row_source(chrono, "BCEAO, chronology of key events of the BCEAO and UMOA")

# ------------------------------------------------------------------ chart: s7-sez-regime
CID = "s7-sez-regime"
law = v("sez_law", "law")
law_month = v("sez_law", "month")
law_date_official = c.iso_date(cf.loc["sez_law_2017_06", "date_or_period"])
tax_dom = c.fmt(cf.loc["sez_domestic_sales_tax", "value"], 0)
assert c.fmt(cf.loc["sez_cit_rate", "value"], 0) == v("sez_incentives", "cit"), "FAOLEX and WTO disagree on the SEZ tax rate"
sez_rows = [
    [f"{v('zones_1970s', 'decade')}s", "Export processing zones",
     "Senegal was among the early African countries with export zones", cite("zones_1970s"), "Historical"],
    [v("efe", "year"), "Free export enterprise (EFE) status",
     f"Tax breaks for exporters, including a {v('efe', 'cit')}% corporate tax rate against {v('efe', 'cit_normal')}% "
     f"normally. Firms had to export {EFE['values']['pct']}% of their output",
     f"{cite('efe', 0)}, {c.para(BF['efe']['cites'][1])}, para {EFE['para']}",
     f"Expired in {v('efe', 'expired')}"],
    [f"{EX['first_year']} to {EX['last_year']}", "Tax exemptions under all incentive regimes",
     f"CFAF {c.fmt(EX['last_total'])} billion in {EX['last_year']} ({c.pct(EX['last_pct_revenue'])} of fiscal revenue), "
     f"down from {c.fmt(EX['peak_total'])} billion at the {EX['peak_year']} peak. The Mining Code took "
     f"{c.fmt(EX['last_mining'])} billion of the {EX['last_year']} total, close to two thirds. The table has no line "
     f"for the zones or the free export enterprises",
     f"{BS['W2']['short']}, para {EXM['para']} and {EXM['table']}", f"Figures end in {EX['last_year']}"],
    [v("zesi", "year"), "Special Integrated Economic Zone (ZESI)",
     "One zone near the new Blaise Diagne airport, linked to Dakar by a toll highway. Weak governance and being "
     "limited to one zone held it back", cite("zesi"), "Replaced in " + law_month.split()[-1]],
    [law_month, f"Special economic zone law (Law {law})",
     f"Allows several zones and widens the target sectors to {v('sez_law', 'sectors')}", cite("sez_law"),
     "In force (as of the WTO review)"],
    [law_month, "Incentives for approved zone firms",
     f"Up to {v('sez_incentives', 'years')} years of tax and customs breaks: duty-free imports of goods, raw "
     f"materials and equipment, a {v('sez_incentives', 'cit')}% corporate tax rate, and exemption from some other "
     f"taxes such as the business tax and property taxes", cite("sez_incentives"), "In force (as of the WTO review)"],
    [v("diass", "month"), "Diass zone created",
     f"Firms must invest at least CFAF {v('diass', 'invest')} million, create at least {v('diass', 'jobs')} direct "
     f"jobs in their first year and earn at least {v('diass', 'export')}% of turnover from exports", cite("diass"),
     "In force (as of the WTO review)"],
    [v("code_2025", "year"), "New Investment Code",
     "Keeps standard incentives and adds a Strategic Investment Regime (favouring projects outside Dakar, in "
     "strategic sectors, or that export or replace imports) and a Socially Responsible Investment regime",
     cite("code_2025"), "New"],
]
extra = c.official(f"Zone firms also pay a {tax_dom}% tax on turnover they sell inside Senegal, and lose approval if "
                   f"they miss the export threshold", "sez_law_terms", CID, SRC_SEZ_TAX)
if extra:
    sez_rows.insert(5, [law_month, f"Domestic sales and export rule (Loi {LAW_TAX})", extra,
                        "Journal officiel via FAOLEX", "In force"])
afc_rule_date = c.iso_date(cf.loc["afcfta_sez_rule", "date_or_period"])
extra = c.official("Goods made in special economic zones get AfCFTA preferences only if they meet AfCFTA rules of "
                   "origin", "afcfta_sez_rule", CID, SRC_AFC_SEZ)
if extra:
    sez_rows.append([afc_rule_date, "AfCFTA rule on zone goods", extra, "AfCFTA Council of Ministers", "Adopted"])


def when_key(s: str) -> float:
    """Sort key for the 'When' column: '1970s', '1995', '2009 to 2013' (by its last year), 'January 2017'."""
    if s.endswith("s") and s[:-1].isdigit():
        return float(s[:-1])
    if s.isdigit():
        return float(s)
    if re.fullmatch(r"\d{4} to \d{4}", s):
        return float(s[-4:])
    ts = pd.Timestamp("1 " + s)
    return ts.year + ts.month / 100


sez_rows = sorted(sez_rows, key=lambda r: when_key(r[0]))

# role in FDI: BCEAO sector split of 2024 net FDI inflows (read only, section 6 owns FDI charts)
sec = c.load("fdi_by_sector.csv")
sy = int(sec["year"].max())
s24 = sec[(sec["year"] == sy) & (sec["measure"] == "net_fdi_inflow_by_sector")].set_index("sector")["value"]
tot = float(sec[(sec["year"] == sy) & (sec["measure"] == "net_fdi_inflow_total_all_sectors")]["value"].iloc[0])
share = (100 * s24 / tot).sort_values(ascending=False)
resource = [k for k in ("Hydrocarbons", "Mining") if k in share.index]
res_share = float(share[resource].sum())
# sectors that are clearly not on the zone law's target list (agribusiness, IT, tourism, medical services,
# manufacturing): telecoms is left out of this group because IT is on the list
non_target = [k for k in ("Hydrocarbons", "Mining", "Construction", "Energy") if k in share.index]
non_target_share = float(share[non_target].sum())
ind_share = float(share.get("Industry", float("nan")))
named_share = float(share.sum())
# What the 2017 review's Senegal annex gives as zone numbers. tpr_facts.py scans only numbers of firms, jobs or exports
# and CFAF amounts (counts, not rules): other zone terms such as tax rates, years and export shares are rules, shown in
# the rows above. It stops if a zone-linked one is not a minimum requirement.
_zl = ZC["zone_linked"]
_nzl = len(_zl)
zone_numbers_txt = (
    "none of them concerns a zone" if _nzl == 0 else
    f"only {c.word(_nzl)} concern{'s' if _nzl == 1 else ''} a zone, and "
    + ("it is a minimum requirement" if _nzl == 1 else f"{'both' if _nzl == 2 else 'all'} are minimum requirements")
    + f" for firms ({c.names_list([z['text'] for z in _zl])})")
c.write_chart({
    "id": CID,
    "title": (f"Senegal's special economic zones and investment incentives, from export zones to the "
              f"{v('code_2025', 'year')} code"),
    "type": "table",
    "units": "dates and terms",
    "data": {"columns": ["When", "Regime or rule", "What it offers or requires", "Source", "Status"],
             "rows": sez_rows},
    "sources": [BS["U2"], BS["W2"], BS["U1"], SRC_BCEAO_BOP]
               + ([SRC_SEZ_TAX, SRC_AFC_SEZ] if c.G19_STATUS != "rejected" else []),
    "note": (f"Most terms are from the {BS['W2']['short']}, so they describe the rules in {BS['W2']['year']}. "
             f"That review gives the zones' terms but no count of zone firms, jobs, exports or investment. Of the "
             f"numbers of firms, jobs or exports and the CFAF amounts in its Senegal annex, {zone_numbers_txt}. Its "
             f"table of tax exemptions ({EXM['table']}, {EX['first_year']} to {EX['last_year']}) has no line for the "
             f"zones. No approved source we hold measures FDI in the zones, in {BS['W2']['year']} or since. The only "
             f"sector data on FDI are the BCEAO's {sy} net inflows, which section 6 charts: hydrocarbons and mining "
             f"took {c.pct(res_share, 0)} and industry {c.pct(ind_share, 0)}, with {c.pct(100 - named_share, 0)} not "
             f"broken down. The domestic-sales tax, the export-threshold rule and the AfCFTA rule come from official "
             f"texts, which are pending the professor's clearance of official sources."),
    "takeaway": (f"Senegal has offered export zones since the {v('zones_1970s', 'decade')}s and replaced its "
                 f"one-zone {v('zesi', 'year')} scheme with a broader zone law in {law_month} (a "
                 f"{v('sez_incentives', 'cit')}% corporate tax and duty-free inputs for up to "
                 f"{v('sez_incentives', 'years')} years). No approved source counts the firms in the zones or measures "
                 f"their FDI. In {sy}, "
                 f"{c.names_list([k.lower() for k in non_target])}, none of them on the zone law's target list, took "
                 f"{c.pct(non_target_share, 0)} of net FDI inflows and industry {c.pct(ind_share, 0)}, so the zones "
                 f"cannot have been the main destination of foreign investment."),
    "rubric_rows": ["7.6"],
    "script": SCRIPT,
})

# ------------------------------------------------------------------ chart: s7-restrictions
CID = "s7-restrictions"
ab = TAR["above_binding"]
mali = faced[(faced["iso3"] == c.FOCUS) & (faced["scope"] == "nonag") & (faced["market"] == "Mali")].iloc[0]
exit_date = AGR["ecowas"]["exit_date"]
ustr_month = c.iso_date(cf.loc["us_poultry_ban_claim", "date_or_period"][:7])
gn_q = cf.loc["groundnut_export_restriction", "date_or_period"]  # e.g. 2024-Q4
gn_txt = f"Q{gn_q.split('-Q')[1]} {gn_q.split('-Q')[0]}" if "-Q" in gn_q else gn_q
warn_month = c.iso_date(cf.loc["ecowas_cu_bilateral_warning", "date_or_period"][:7])
R = []  # (sort year, row)
R.append((int(v("isds_2025", "year")), [
    "New investor-state arbitration case", "Investment dispute", v("isds_2025", "year"),
    f"UNCTAD counts Senegal among {v('isds_2025', 'n')} least developed countries facing new investor-state cases "
    f"in {v('isds_2025', 'year')}. The investor is not named in an approved source we hold", cite("isds_2025")]))
exit_row = (f"{AGR['ecowas']['exits'] and c.names_list([NAMES[i] for i in AGR['ecowas']['exits']])} left ECOWAS. "
            f"Mali was Senegal's top non-agricultural export market ({c.fmt(mali['bilateral_imports_musd'], 0)} million "
            f"US$ in {int(mali['year'])}, all duty-free) and stays in WAEMU with Senegal")
etls = c.official("ECOWAS says their goods keep ECOWAS free-trade treatment until further notice",
                  "ecowas_etls_aes", CID, SRC_ECOWAS_EXIT)
if etls:
    exit_row += ". " + etls
R.append((pd.Timestamp(exit_date).year, [f"{c.names_list([NAMES[i] for i in AGR['ecowas']['exits']])} leave ECOWAS",
                                          "Regional trade", c.iso_date(exit_date),
                                          exit_row, "BCEAO chronology, WTO tariff profile (part B)"]))
warn = c.official("ECOWAS leaders warned that members' own bilateral trade deals risk undermining the ECOWAS customs "
                  "union", "ecowas_bilateral_warning", CID, SRC_ECOWAS_WARN)
if warn:
    R.append((pd.Timestamp(cf.loc["ecowas_cu_bilateral_warning", "date_or_period"]).year,
              ["Warning on bilateral deals", "Regional trade", warn_month, warn, "ECOWAS summit communique"]))
R.append((int(gn_q[:4]), ["Groundnut seed export restriction", "Export restriction", gn_txt,
                          "Export restrictions on groundnut seeds shifted sales toward crude groundnut oil",
                          "BCEAO balance of payments report"]))
R.append((int(v("phosphate", "ref_year")), [
    "Phosphate royalties that reward local processing", "Mining royalty",
    f"{v('phosphate', 'code')} (code), {v('phosphate', 'ref_year')} (reference price)",
    f"The {v('phosphate', 'code')} Mining Code charges a {v('phosphate', 'raw')}% royalty on raw phosphate rock but "
    f"{v('phosphate', 'acid')}% on processed phosphoric acid. Since {v('phosphate', 'ref_year')} the royalty uses the "
    f"higher of an index-linked reference price and the declared price", cite("phosphate")]))
R.append((int(v("petroleum_code", "month").split()[-1]), [
    "Tighter petroleum code", "Investment rules (oil and gas)", v("petroleum_code", "month"),
    "Changed to reinforce the preservation of national interests and local content", cite("petroleum_code")]))
R.append((int(v("groundnut_duty", "since").split()[-1]), [
    "Groundnut export duty", "Export tax", v("groundnut_duty", "since"),
    f"CFAF {v('groundnut_duty', 'shell')} per kg in the shell and CFAF {v('groundnut_duty', 'shelled')} per kg "
    f"shelled, to keep raw nuts for local oil mills", cite("groundnut_duty")]))
R.append((int(v("mining_state_share", "code")), [
    "State stake in mining companies", "Investment rules (mining)", v("mining_state_share", "code"),
    f"The state gets a free {v('mining_state_share', 'free')}% stake in every mining company and can negotiate up to "
    f"{v('mining_state_share', 'more')}% more", cite("mining_state_share")]))
R.append((int(v("renegotiation", "year")), [
    "Applied tariffs above Senegal's WTO ceiling", "Import tariff", f"{AGR['ecowas']['cet_start']} (common tariff)",
    f"The common tariff's top band is above Senegal's {c.pct(TAR['bound']['max'], 0)} binding on "
    f"{c.pct(ab['ag'])} of agricultural and {c.pct(ab['nonag'])} of non-agricultural subheadings ({ab['year']}). "
    f"Senegal reserved the right to renegotiate its schedule in {v('renegotiation', 'year')}, not started as of "
    f"{v('renegotiation', 'asof')}", f"WTO tariff profile, {cite('renegotiation')}"]))
R.append((int(v("fisheries_code", "year")), [
    "Maritime Fisheries Code", "Rules on foreign fishing", v("fisheries_code", "year"),
    "Licence for industrial fishing, a government observer on every foreign industrial vessel, and a ban on "
    "monofilament nets", cite("fisheries_code")]))
R.append((int(v("scrap_ban", "since").split()[-1]), [
    "Scrap metal export ban", "Export ban", v("scrap_ban", "since"), "Keeps scrap for local industry", cite("scrap_ban")]))
poultry = (f"Bans imports of live poultry, poultry meat and poultry products on health grounds. Most such health "
           f"rules had not been notified to the WTO as of {v('sps_not_notified', 'asof')}")
ustr = c.official(f'USTR ({ustr_month}) calls it "an unjustified ban on U.S. exports of uncooked poultry"',
                  "ustr_poultry", CID, SRC_USTR)
if ustr:
    poultry += ". " + ustr
R.append((int(v("poultry_ban", "year")), ["Poultry import ban", "Health (SPS) import ban", v("poultry_ban", "year"),
                                          poultry, cite("poultry_ban")]))
fz = BF["freezes"]["values"]
R.append((int(BS["W2"]["year"]), [
    "Seasonal import freezes", "Import restriction", f"In place in {BS['W2']['year']}",
    f"Onion imports frozen from {fz['on_from']} to {fz['on_to']} and potato imports from {fz['po_from']} to "
    f"{fz['po_to']} to protect local growers", cite("freezes")]))
R.append((int(BS["W2"]["year"]), [
    "Price-trigger import tax (TCI)", "Import tax", f"In place in {BS['W2']['year']}",
    "Extra tax on some foods, such as milk, fruit juices, sugar, tomatoes and wheat flour, when import prices fall "
    "below a set level. The WTO said this could be problematic under its safeguard rules", cite("tci")]))
R.sort(key=lambda z: -z[0])
rows = [r for _, r in R]
recent = [r for y, r in R if y >= pd.Timestamp(exit_date).year - 1]
src = [BS["W2"], BS["U1"], BS["U2"], SRC_BCEAO_BOP, SRC_CHRONO, SRC_PROFILE]
src += [s for s in (SRC_USTR, SRC_ECOWAS_EXIT, SRC_ECOWAS_WARN) if c.G19_STATUS != "rejected"]
pend_tail = ""
if ustr:
    pend_tail = (" On imports, the oldest sore points are tariffs above Senegal's WTO ceiling and a poultry ban that "
                 "the US now calls unjustified" + (c.PENDING_TAG if c.G19_STATUS == "pending" else "") + ".")
else:
    pend_tail = " On imports, the oldest sore points are tariffs above Senegal's WTO ceiling and the poultry ban."
c.write_chart({
    "id": CID,
    "title": "Trade and investment restrictions and controversies, newest first",
    "type": "table",
    "units": "dates and terms",
    "data": {"columns": ["Measure", "Type", "Since", "What it does", "Source"], "rows": rows},
    "sources": src,
    "note": (f"Measures dated only 'in place in {BS['W2']['year']}' come from the {BS['W2']['short']}, the newest WTO "
             "review of Senegal, and may have changed since. Leads that rest only on news reports or on sources we "
             "may not use (a groundnut seed export ban by ministry circular, the end of the EU fishing protocol, a "
             "mining suspension near the Faleme river, and the name of the arbitration claimant) are left out until "
             "an approved source covers them. Public debt and fiscal risks are covered in the case study."),
    "takeaway": (f"A common thread is keeping raw materials at home for local processing: a groundnut export duty "
                 f"since {v('groundnut_duty', 'since')} and a seed export restriction in {gn_txt}, a scrap metal "
                 f"export ban since {v('scrap_ban', 'since')}, and phosphate royalties that favour processed acid. "
                 f"The newest controversies are a {v('isds_2025', 'year')} investor-state case and the exit of Mali, "
                 f"its biggest regional market, from ECOWAS." + pend_tail),
    "rubric_rows": ["7.7"],
    "script": SCRIPT,
})

# ------------------------------------------------------------------ facts
facts = {
    "sez": {"zones_decade": v("zones_1970s", "decade"), "efe_year": v("efe", "year"), "efe_expired": v("efe", "expired"),
            "zesi_year": v("zesi", "year"), "law": law, "law_month": law_month, "law_date_official": law_date_official,
            "sectors": v("sez_law", "sectors"), "incentive_years": v("sez_incentives", "years"),
            "cit": v("sez_incentives", "cit"), "diass": BF["diass"]["values"], "domestic_tax": tax_dom,
            "efe_reexport": EFE["values"]["pct"], "efe_reexport_para": EFE["para"],
            "exemptions": {k: EX[k] for k in ("first_year", "last_year", "last_total", "last_pct_revenue",
                                              "last_mining", "mining_share_last", "peak_year", "peak_total")},
            "exemptions_para": EXM["para"], "exemptions_table": EXM["table"],
            "zone_numbers_scanned": ZC["values"]["numbers_checked"], "zone_linked_numbers": ZC["values"]["zone_linked"],
            "code_2025": v("code_2025", "year"), "apix_days": BF["apix_days"]["values"],
            "fdi_sector_year": sy, "fdi_resource_share": res_share, "fdi_industry_share": ind_share,
            "fdi_non_target": non_target, "fdi_non_target_share": non_target_share,
            "fdi_named_share": named_share, "fdi_shares": {k: float(x) for k, x in share.items()}, "fdi_total_xof_bn": tot},
    "restrictions": {"n_rows": len(rows), "groundnut_since": v("groundnut_duty", "since"), "groundnut_seed": gn_txt,
                     "scrap_since": v("scrap_ban", "since"), "poultry_since": v("poultry_ban", "year"),
                     "isds_year": v("isds_2025", "year"), "phosphate": BF["phosphate"]["values"],
                     "mali_nonag_musd": float(mali["bilateral_imports_musd"]), "mali_year": int(mali["year"]),
                     "ustr_month": ustr_month},
}
c.write_facts("zones", facts)
c.write_pending("zones", SCRIPT)
print(f"zones: {len(sez_rows)} SEZ rows, {len(rows)} restriction rows, FDI {sy}: resource {res_share:.1f}%, industry {ind_share:.1f}%")
