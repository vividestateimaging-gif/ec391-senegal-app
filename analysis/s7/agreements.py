"""Rubric 7.2 (PTAs: partner, year in force, scope) and 7.3 (regional blocs and stage of integration).

Inputs: data/clean/policy_agreements.csv (DESTA v2.3 with WTO RTA cross-reference), policy_blocs.csv and
policy_case_facts.csv (bloc facts with verbatim quotes), policy_bits.csv (UNCTAD IIA Navigator, for treaty
dates), policy_tariffs.csv (who applies the common tariff), config/peers.json, analysis/s7/facts/brief.json,
analysis/s7/facts/tpr.json (the WAEMU origin rule, read from the saved WTO PDFs by tpr_facts.py),
analysis/s7/facts/chrono.json (WAEMU's customs union row of the saved BCEAO chronology, read by chrono_facts.py).
analysis/s7/facts/official.json (the restored official-text facts, checked in their saved files by official_facts.py).
Charts: s7-agreements, s7-integration-stages, s7-bloc-members. Facts: analysis/s7/facts/agreements.json
Official-text facts (AU, AfCFTA Secretariat, ECOWAS, USTR, the AGOA public law) go through c.official() (G1.9). They
were never cleared (DECISIONS.md C3, 8 Dec 2026), so they are left out with their sources and only the approved
fallbacks stay: the WTO RTA database for the AfCFTA, the WTO preference database for AGOA, the BCEAO for the ECOWAS
exits. The exception (R1 to R3, same day): Senegal's AfCFTA ratification date and trading status, the "only Ghana and
Nigeria" sentence and AGOA's end date come back, each followed by c.LABEL, with their sources marked and the label
in the chart note. Nothing in them is a computed number or a chart series.
Run: .venv/bin/python analysis/s7/agreements.py   (after brief_facts.py, official_facts.py and tariffs.py)
"""
from __future__ import annotations

import re
from urllib.parse import urlparse

import pandas as pd

import common as c

SCRIPT = "analysis/s7/agreements.py"
NAMES = c.names()
BRIEF = c.read_facts("brief")
BF = BRIEF["facts"]
BS = BRIEF["sources"]
TAR = c.read_facts("tariffs")
TPR = c.read_facts("tpr")
TF = TPR["facts"]
CHR = c.read_facts("chrono")["waemu_customs_union"]
OFF = c.read_facts("official")
PEERS_CFG = c.peers_config()

ag = c.load("policy_agreements.csv", dtype={"desta_number": str, "base_treaty": str})
blocs = c.load("policy_blocs.csv", dtype=str)
cf = c.load("policy_case_facts.csv", dtype=str).set_index("fact_id")
bits = c.load("policy_bits.csv", dtype=str)

# ------------------------------------------------------------------ sources
desta_url, wto_url = [u.strip() for u in ag["source_url"].iloc[0].split(";")]
ag_date = ag["retrieved"].iloc[0]
DESTA_V = re.search(r"DESTA (v[\d.]+ \([^)]+\))", ag["source"].iloc[0]).group(1)
# The clean file's DESTA URL is the downloads page of the DESTA site, not a file (reviews/verify-report.md, SRC-2). So the
# charts cite the file URLs in data/MANIFEST.csv, one source per DESTA file behind policy_agreements.csv
# (scripts/t15_policy/clean_agreements.py): the list of treaties (members and years), the depth indices (depth and its
# flags), the content coding (agreement type and the derived AfCFTA depth) and the explanatory notes (the depth rule the
# s7-agreements note describes). Each must be on the clean file's host, with its retrieved date.
DESTA_FILES = {"list": ("data/raw/desta/desta_list_of_treaties_02_03.csv", "list of treaties"),
               "indices": ("data/raw/desta/desta_indices_version_02_03.csv", "depth indices"),
               "coding": ("data/raw/desta/desta_version_02_03.csv", "content coding"),
               "notes": ("data/raw/desta/explanatory_notes_indices_final.pdf", "explanatory notes on the indices")}
SRC_DESTA = {k: c.manifest_source(path, f"DESTA, Design of Trade Agreements database, {DESTA_V}, {what}")
             for k, (path, what) in DESTA_FILES.items()}
for _k, _s in SRC_DESTA.items():
    assert urlparse(_s["url"]).netloc == urlparse(desta_url).netloc, f"DESTA {_k}: manifest URL on another host {_s['url']}"
    assert _s["url"].rstrip("/") != desta_url.rstrip("/"), f"DESTA {_k}: manifest URL is the downloads page, not a file"
    assert _s["retrieved"] == ag_date, f"DESTA {_k}: manifest date {_s['retrieved']} differs from the clean file's {ag_date}"
DEPTH_COLS = ["full_fta", "services", "investments", "standards", "procurement", "competition", "iprs"]
N_DEPTH = len(DEPTH_COLS)
SRC_RTA = {"name": "WTO Regional Trade Agreements database, full export", "url": wto_url, "retrieved": ag_date}
SRC_UNCTAD = c.clean_source(bits, "UNCTAD Investment Policy Hub, International Investment Agreements Navigator, Senegal")


def bloc_row(iso: str, bloc_prefix: str) -> pd.Series:
    d = blocs[(blocs["iso3"] == iso) & blocs["bloc"].str.startswith(bloc_prefix)]
    if len(d) != 1:
        raise ValueError(f"{iso} {bloc_prefix}: {len(d)} rows")
    return d.iloc[0]


def fact_source(fid: str, name: str) -> dict:
    r = cf.loc[fid]
    return {"name": name, "url": r["source_url"], "retrieved": r["retrieved"]}


SRC_UMOA = c.row_source(bloc_row("SEN", "WAEMU"), "BCEAO, presentation of the West African Monetary Union (UMOA), member list")
SRC_CHRONO = c.row_source(bloc_row("MLI", "AES"), "BCEAO, chronology of key events of the BCEAO and UMOA")
SRC_AU = c.row_source(bloc_row("SEN", "AfCFTA"), "African Union, AfCFTA status list (signature, ratification, deposit)")
AFC_SEC_ASOF = c.iso_date(cf.loc["afcfta_senegal_not_domesticated", "date_or_period"])
SRC_AFCFTA_SEC = fact_source("afcfta_senegal_not_domesticated", f"AfCFTA Secretariat, status of tariff offers ({AFC_SEC_ASOF})")
AU_ASOF = c.iso_date(re.search(r"(\d{4}-\d{2}-\d{2}) \(AU list\)", bloc_row("SEN", "AfCFTA")["status_as_of"]).group(1))
STATUS_ASOF = sorted(set(blocs["status_as_of"].str.extract(r"^(\d{4}-\d{2}-\d{2})$")[0].dropna()))
assert len(STATUS_ASOF) == 1, STATUS_ASOF
STATUS_ASOF = STATUS_ASOF[0]
AGOA_YEAR = re.search(r"designated for (\d{4})", bloc_row("SEN", "AGOA")["status"]).group(1)
SRC_USTR = c.row_source(bloc_row("SEN", "AGOA"), f"USTR notice in the Federal Register, AGOA designations for {AGOA_YEAR}")
# AGOA's end date is cited to the public law itself (R1), read and checked by official_facts.py. The clean row
# agoa_extension_2028 (from the Federal Register notice) gives the same law and end date, which official_facts.py checks.
PL = OFF["agoa_law"]
SRC_PL = {"name": f"US Congress, Public Law {PL['public_law']}, extension of the African Growth and Opportunity Act, "
                  f"via GovInfo", "url": PL["source"]["url"], "retrieved": PL["source"]["retrieved"]}
SRC_ECOWAS_EXIT = fact_source("ecowas_aes_exit", "ECOWAS Commission press statement on the withdrawal of Burkina Faso, Mali and Niger")
SRC_ECOWAS_CHAIR = fact_source("senegal_chairs_ecowas", "ECOWAS, key decisions of the summit of "
                               + c.iso_date(cf.loc["senegal_chairs_ecowas", "date_or_period"]))
# WAEMU origin rule. The 2017 WTO review (common report, para 3.35) gives the rule as it stood then: a change of
# four-digit tariff heading or regional value added of at least 30%. The WTO factual presentation of the 1994 treaty
# summarises the treaty annex's older 40%, so it is kept as history in the note (claim check of 25 Nov 2026). Both are
# read from the saved PDFs by tpr_facts.py. The clean fact row must agree with whichever PDF it cites: the treaty
# annex's rule today, the 2017 rule once scripts/t15_policy/build_blocs_facts.py is rerun with its corrected row.
ORIGIN_2017, ORIGIN_TREATY = TF["origin_2017"], TF["origin_treaty"]
SRC_ORIGIN = TPR["sources"]["FP"]
_ro = cf.loc["waemu_rules_of_origin"]
_rule_by_file = {TPR["files"][f["tag"]]: f["values"]["pct"] for f in (ORIGIN_2017, ORIGIN_TREATY)}
assert _ro["source_file"] in _rule_by_file and round(float(_ro["value"])) == _rule_by_file[_ro["source_file"]], \
    f"policy_case_facts.csv origin rule {_ro['value']} ({_ro['source_file']}) disagrees with the PDF it cites"
tar_rows = c.load("policy_tariffs.csv")
_wtp = tar_rows["source"].str.extract(r"(World Tariff Profiles \d{4})")[0].dropna().iloc[0]
SRC_WTO_TAR = c.clean_source(tar_rows[tar_rows["source"].str.contains("summary tariff tables")],
                             f"WTO, ITC and UNCTAD, {_wtp}, summary tariff tables")

# ------------------------------------------------------------------ current membership (config/peers.json, verified by T1.5)
bf = PEERS_CFG["bloc_facts"]
waemu_members = bf["WAEMU"]["members"]
ecowas_members = bf["ECOWAS"]["members"]
aes_members = bf["AES"]["members"]
exits = {iso: d["ecowas_exit"] for iso, d in PEERS_CFG["countries"].items() if d.get("ecowas_exit")}
exit_dates = sorted(set(exits.values()))
assert len(exit_dates) == 1, f"several ECOWAS exit dates {exit_dates}"
exit_date = exit_dates[0]
exit_names = c.names_list([NAMES[i] for i in sorted(exits)])
# The exit date is in the BCEAO chronology (approved), PDF page 125 (printed page 122), table row 2025, and the notes
# below credit it to that source. Its words are in the quote list of scripts/t15_policy/build_blocs_facts.py and in
# reviews/fix/F-20261129-1.md (fix F-20261129-1). The clean exit rows must give the config/peers.json date. Once the
# builder is rerun with the quotes added on 29 Nov 2026, the two chronology fact rows must agree with it too.
_exit_rows = blocs[(blocs["bloc"] == "ECOWAS") & (blocs["status"] == "former member")]
assert sorted(_exit_rows["iso3"]) == sorted(exits) and set(_exit_rows["date_left"]) == {exit_date}, \
    f"policy_blocs.csv exit rows {_exit_rows[['iso3', 'date_left']].values.tolist()} differ from config/peers.json {exits}"
for _fid, _date in (("ecowas_aes_exit_bceao", exit_date), ("waemu_treaty_in_force", bf["WAEMU"]["treaty_in_force"])):
    if _fid in cf.index:
        assert cf.loc[_fid, "date_or_period"] == _date and "Chronologie" in cf.loc[_fid, "source_file"], \
            f"{_fid}: {cf.loc[_fid, 'date_or_period']} ({cf.loc[_fid, 'source_file']}) differs from config/peers.json {_date}"

# Senegal's AfCFTA ratification date from the AU status list row (DD/MM/YYYY), G1.9
_rat = re.search(r"ratified (\d{2})/(\d{2})/(\d{4})", bloc_row("SEN", "AfCFTA")["date_joined"])
sen_ratified = c.iso_date(f"{_rat.group(3)}-{_rat.group(2)}-{_rat.group(1)}")
assert sen_ratified == c.iso_date(OFF["afcfta_au"]["ratified"]), \
    f"clean row ratification {sen_ratified} differs from the AU list read by official_facts.py {OFF['afcfta_au']}"

# ------------------------------------------------------------------ UNCTAD treaty dates for cross-checks
UNCTAD_MATCH = {"3": "AU Treaty (", "688": "WAEMU Treaty (", "367": "Revised ECOWAS Treaty (", "366": "ECOWAS Treaty (",
                "253": "Cotonou Agreement (", "988": "AfCFTA ("}


def unctad(desta_no: str) -> pd.Series | None:
    key = UNCTAD_MATCH.get(desta_no)
    if not key:
        return None
    hit = bits[bits["short_title"].str.startswith(key)]
    if len(hit) != 1:
        raise ValueError(f"UNCTAD match for DESTA {desta_no}: {len(hit)} rows")
    return hit.iloc[0]


# ------------------------------------------------------------------ chart: s7-agreements
CID = "s7-agreements"
FAMILY = {"688": "WAEMU members", "367": "ECOWAS members", "988": "African signatories",
          "3": "African states", "980": "parties (the EU and West African states)",
          "253": "parties (European Union and ACP states)", "584": "parties (EEC and ACP states)",
          "585": "parties (EEC and ACP states)", "586": "parties (EEC and ACP states)",
          "587": "parties (EC and ACP states)", "689": "parties (EEC and African states)",
          "690": "parties (EEC and African states)", "366": "West African states", "780": "West African states",
          "726": "West African states", "779": "West African states"}
TYPE_NAME = {"customs union": "Customs union", "free trade agreement": "Free trade area",
             "partial scope agreement": "Partial scope (some goods)", "CU": "Customs union", "FTA": "Free trade area"}
base = ag[ag["entry_type"] == "base_treaty"].copy()
latest_n = ag.groupby("base_treaty")["n_members"].max()


def scope_cell(r: pd.Series) -> str:
    if pd.isna(r["full_fta"]):
        return "Not coded by DESTA"
    parts = ["Goods"]
    if r["services"] == 1:
        parts.append("services")
    if r["investments"] == 1:
        parts.append("investment")
    main = c.names_list(parts) if len(parts) > 1 else "Goods only"
    other = [lbl for col, lbl in [("standards", "standards"), ("competition", "competition"),
                                  ("iprs", "intellectual property"), ("procurement", "public procurement")] if r[col] == 1]
    return main + (f". Also {c.names_list(other)}" if other else "")


def depth_cell(r: pd.Series) -> str:
    if pd.isna(r["depth_index"]):
        return "n/a"
    v = c.fmt(r["depth_index"], 0)
    if str(r["depth_index_source"]).startswith("DERIVED"):
        return f"{v} (derived, not an official DESTA value)"
    return v


rows, order, checks = [], [], []
afc_extra = None  # the restored AfCFTA status in the AfCFTA row (R1), or None when left out
for _, r in base.iterrows():
    no = r["desta_number"]
    n_now = int(latest_n[no])
    u = unctad(no)
    # partners
    if no == "688":
        partners = f"{len(waemu_members) - 1} other WAEMU members"
    elif no == "367":
        partners = f"{len(ecowas_members) - 1} other ECOWAS members since {c.iso_date(exit_date)}"
    elif r["membership_type"] == "bilateral":
        others = [m for m in str(r["members_iso3"]).split(";") if m != c.FOCUS]
        partners = c.names_list([NAMES.get(m, m) for m in others])
    else:
        partners = f"{n_now - 1} other {FAMILY.get(no, 'parties')}"
    # type
    typ = TYPE_NAME.get(r["agreement_type"]) if pd.notna(r["agreement_type"]) else None
    if typ is None and pd.notna(r["wto_type"]):
        typ = TYPE_NAME[r["wto_type"]]
    if typ is None:
        typ = "Not coded"
    # dates
    signed = c.iso_date(r["wto_signature_goods"]) if pd.notna(r["wto_signature_goods"]) else str(r["year_signed"])
    if no == "688":
        in_force = (f"{c.iso_date(bf['WAEMU']['treaty_in_force'])} (treaty), "
                    f"{c.iso_date(bf['WAEMU']['customs_union_in_force'])} (customs union)")
    elif pd.notna(r["wto_in_force_goods"]):
        in_force = c.iso_date(r["wto_in_force_goods"])
    elif pd.notna(r["year_in_force_desta"]):
        in_force = str(int(r["year_in_force_desta"]))
    else:
        in_force = "No date recorded"
    # cross-check of in-force years (DESTA, WTO, UNCTAD)
    yrs = {"DESTA": None if pd.isna(r["year_in_force_desta"]) else int(r["year_in_force_desta"]),
           "WTO": None if pd.isna(r["wto_in_force_goods"]) else int(str(r["wto_in_force_goods"])[:4]),
           "UNCTAD": None if u is None or pd.isna(u["date_in_force"]) else int(str(u["date_in_force"])[:4])}
    known = {k: v for k, v in yrs.items() if v is not None}
    if len(set(known.values())) > 1:
        checks.append({"agreement": r["agreement"], "desta_number": no, "years": known})
    # status
    rank_key = 9
    if no == "688":
        status = f"In force. {len(waemu_members)} members, all on the CFA franc (BCEAO)"
        rank_key = 0
    elif no == "367":
        status = (f"In force. {len(ecowas_members)} members after {exit_names} left on {c.iso_date(exit_date)} "
                  f"(BCEAO chronology)")
        rank_key = 1
    elif no == "988":
        status = "In force. Senegal is a party (WTO)"
        # R1: restored with the label. The WTO (approved) gives party status only, and the IMF's 2025 WAEMU paper says
        # implementation is unfinished without naming Senegal (reviews/fix/F-20261208-1.md), so the date and the
        # trading status rest on the AU list and the Secretariat's tracker.
        afc_extra = c.official(f"It ratified on {sen_ratified} (African Union) but has not yet put its tariff schedule "
                               "into national law (AfCFTA Secretariat), so it does not yet trade under AfCFTA "
                               "preferences", "afcfta_senegal_stage", CID, [SRC_AU, SRC_AFCFTA_SEC])
        if afc_extra:
            status += ". " + afc_extra
        rank_key = 2
    elif no == "3":
        status = (f"Framework treaty in force since {c.iso_date(u['date_in_force'])} (UNCTAD). Listed, not counted "
                  f"as a working trade agreement here" if u is not None else "Not verified beyond DESTA")
        typ = "Customs union as its goal (DESTA)"
        rank_key = 3
    elif no == "980":
        ini = re.search(r"initialled (\d{1,2} \w{3} \d{4})", str(r["status_note"]))
        status = (f"Not in force. Initialled on {c.iso_date(str(pd.Timestamp(ini.group(1)).date()))}, the WTO still "
                  f"lists it as under negotiation" if ini else "Not in force (WTO)")
        rank_key = 4
    elif no == "253":
        status = (f"One-way EU trade preferences ended on {BF['cotonou_end']['values']['date']} (WTO review). "
                  f"Successor Samoa Agreement signed, not in force (UNCTAD)")
        rank_key = 5
    elif pd.notna(r["wto_inactive_date"]):
        status = f"Inactive since {c.iso_date(r['wto_inactive_date'])} (WTO)"
        rank_key = 6
    elif no == "587":
        status = "Ended, followed by the Cotonou Agreement (DESTA)"
        rank_key = 6
    elif no == "366":
        status = (f"Replaced by the revised treaty, terminated {c.iso_date(u['date_terminated'])} (UNCTAD)"
                  if u is not None and pd.notna(u["date_terminated"]) else "Replaced by the revised treaty")
        rank_key = 7
    elif no == "780":
        status = "Historical, it succeeded UDEAO (BCEAO chronology)"
        rank_key = 7
    elif r["membership_type"] == "bilateral":
        status = "Status unclear, DESTA records no entry into force"
        rank_key = 8
    else:
        status = "Historical (DESTA only)"
        rank_key = 7
    name = r["agreement"]
    name = name.replace("Economic Community Of", "Economic Community of")
    if no == "367":
        name += ", revised treaty"
    rows.append([name, typ, partners, signed, in_force, scope_cell(r), depth_cell(r), status])
    order.append((rank_key, -int(str(r["year_signed"])[:4]), name))

rows = [row for _, row in sorted(zip(order, rows), key=lambda z: z[0])]

# one-way preferences (not PTAs): EU Everything But Arms and US AGOA
agoa_law = cf.loc["agoa_extension_2028", "fact"]
agoa_end = c.iso_date(str(pd.Timestamp(re.search(r"through (\d{1,2} \w+ \d{4})", agoa_law).group(1)).date()))
agoa_pl = re.search(r"Public Law ([\d-]+)", agoa_law).group(1)
sen_agoa = bloc_row("SEN", "AGOA")
assert sen_agoa["status"] == f"designated for {AGOA_YEAR}"
rows.append(["EU Everything But Arms (part of the EU GSP)", "One-way preference (not a PTA)", "European Union",
             "n/a", "No end date listed (WTO preference database)", "Goods, duty-free for all but arms",
             "n/a", "Senegal qualifies as a least developed country (WTO)"])
agoa_status = f"WTO still lists Senegal as a beneficiary ({BF['agoa_wto']['values']['asof']})"
# USTR's designation of Senegal for the year is not among the restored facts (R1), so it stays out (only logged).
c.official(f"USTR designated Senegal for {AGOA_YEAR}", "agoa_designation", CID, SRC_USTR)
# R1: AGOA's end date, cited to the public law. The clean row and the law file must agree (official_facts.py checks
# it too), and the signing date is the law's "Approved" line.
assert (PL["public_law"], PL["end_text"]) == (agoa_pl, agoa_end), (PL["public_law"], PL["end_text"], agoa_pl, agoa_end)
agoa_extra = c.official(f"AGOA was extended to {agoa_end} by Public Law {agoa_pl}, signed on {PL['approved_text']}",
                        "agoa_extension", CID, SRC_PL)
if agoa_extra:
    agoa_status += ". " + agoa_extra
rows.append(["US African Growth and Opportunity Act (AGOA)", "One-way preference (not a PTA)", "United States",
             "n/a", f"{BF['agoa_since']['values']['date']} (WTO record)", "Goods, duty-free for eligible products",
             "n/a", agoa_status])
n_pref = 2  # rows appended just above: EU Everything But Arms and US AGOA
assert rows[-n_pref][1].startswith("One-way") and rows[-1][1].startswith("One-way")

n_base = len(base)
in_force_ptas = ["West African Economic and Monetary Union", "Economic Community of West African States (ECOWAS)",
                 "African Continental Free Trade Area (AfCFTA)"]
depth = {no: float(base.set_index("desta_number").loc[no, "depth_index"]) for no in ("688", "367", "988")}
# The note calls AfCFTA's depth our own calculation. Stop if the clean file ever carries an official DESTA value.
_afc_depth_src = str(base.set_index("desta_number").loc["988", "depth_index_source"])
assert _afc_depth_src.startswith("DERIVED"), f"AfCFTA depth is no longer marked as derived: {_afc_depth_src}"
# Party versus trading (design audit, 29 Nov 2026). The WTO RTA database, an approved source, lists Senegal as a party
# to these agreements in force, so the takeaway says "is a party to", not "trades under". Being a party is not trading
# under it: the AU and the AfCFTA Secretariat (official texts) say Senegal does not yet trade under the AfCFTA. So the
# sentence on which ones it trades under so far goes through c.official() with the AfCFTA status cell's key: shown with
# the label in the restored mode (R1), dropped in the final mode, where the party count stands alone. The count must be
# the WTO's.
_wto_in_force = sorted(base.loc[base["wto_status"] == "In Force", "desta_number"])
assert _wto_in_force == sorted(depth) and len(in_force_ptas) == len(_wto_in_force), \
    f"the WTO lists {_wto_in_force} in force, the takeaway counts {in_force_ptas}"
west_in_force = [no for no in depth if no != "988"]  # WAEMU and ECOWAS
trading_now = c.official(f"So far it trades under the {c.word(len(west_in_force))} West African ones, but not yet under "
                         "the AfCFTA", "afcfta_senegal_stage", CID, [SRC_AU, SRC_AFCFTA_SEC])
assert bool(trading_now) == bool(afc_extra), "the AfCFTA cell and the takeaway sentence must come back together"
sources = [SRC_DESTA["list"], SRC_DESTA["indices"], SRC_DESTA["coding"], SRC_DESTA["notes"], SRC_RTA, SRC_CHRONO,
           SRC_UMOA, SRC_UNCTAD, BS["W3"], BS["W5"], BS["W6"]]
# R3: the official texts behind the restored facts, marked, and one line in the note that names them with the label.
if afc_extra:
    sources += c.marked(SRC_AU, SRC_AFCFTA_SEC)
if agoa_extra:
    sources += c.marked(SRC_PL)
_off = ([f"the AfCFTA ratification and trading status (African Union, AfCFTA Secretariat, {AFC_SEC_ASOF})"]
        if afc_extra else []) + ([f"AGOA's end date (Public Law {agoa_pl})"] if agoa_extra else [])
off_note = f" Facts marked {c.LABEL} come from official texts: {c.names_list(_off)}." if _off else ""
NOTE_MAX = 1500  # Gate 3 asks for notes under 1,500 characters
agreements_note = (
    f"Every DESTA {DESTA_V} base treaty that includes Senegal ({n_base} treaties), plus {c.word(n_pref)} one-way "
    "preference schemes, which are not PTAs because Senegal gives nothing back. Dates: WTO RTA database where "
    "it has the agreement, otherwise DESTA's year. Scope uses DESTA's depth flags, which count a topic only "
    "when the text has a substantive provision on it. So 'goods only' for WAEMU and ECOWAS means no "
    "substantive services or investment chapter, although DESTA's detailed coding finds some services and "
    f"investment language. Depth adds {N_DEPTH} such flags (full free trade, services, investment, standards, "
    "public procurement, competition, intellectual property). AfCFTA's depth is our own calculation, applying "
    "DESTA's published rule to DESTA's coding, so it is not an official DESTA value. The WTO notification of "
    "AfCFTA covers goods only. DESTA and the WTO list still show Burkina Faso, Mali and Niger in ECOWAS, so "
    f"membership after {c.iso_date(exit_date)} comes from the BCEAO chronology. Partner counts for WAEMU and "
    f"ECOWAS are current members, others are the largest member list DESTA records. The African Economic "
    f"Community treaty is a framework treaty, so it is listed but not counted among the agreements in force. "
    f"Status as of {c.iso_date(STATUS_ASOF)}." + off_note)
if len(agreements_note) >= NOTE_MAX:
    raise ValueError(f"the s7-agreements note is {len(agreements_note)} characters, keep it under {NOTE_MAX}")
c.write_chart({
    "id": CID,
    "title": "Senegal's trade agreements: partners, dates and scope",
    "type": "table",
    "units": "dates, counts and DESTA flags",
    "data": {"columns": ["Agreement", "Type", "Partners", "Signed", "In force", "Scope (DESTA)",
                         f"Depth (DESTA, 0 to {N_DEPTH})", f"Status in {pd.Timestamp(STATUS_ASOF).year}"],
             "rows": rows},
    "sources": sources,
    "note": agreements_note,
    "takeaway": (f"Senegal is a party to {len(in_force_ptas)} agreements in force: WAEMU and ECOWAS, both customs "
                 f"unions covering goods, and the AfCFTA, the only one whose text also covers services and investment "
                 f"(DESTA depth {c.fmt(depth['988'], 0)} of {N_DEPTH}, against {c.fmt(depth['688'], 0)} for WAEMU and "
                 f"{c.fmt(depth['367'], 0)} for ECOWAS). " + (f"{trading_now}. " if trading_now else "")
                 + "It has no reciprocal deal with the EU or the US and relies on one-way preferences instead, because "
                 "the West Africa EPA is not in force."),
    "rubric_rows": ["7.2"],
    "script": SCRIPT,
})

# ------------------------------------------------------------------ chart: s7-integration-stages
CID = "s7-integration-stages"
origin_pct = c.fmt(ORIGIN_2017["values"]["pct"], 0)
origin_pct_treaty = c.fmt(ORIGIN_TREATY["values"]["pct"], 0)
treaty_year = c.iso_date(str(pd.Timestamp(ORIGIN_TREATY["values"]["treaty_signed"]).date()))[-4:]
origin_para = f"para {ORIGIN_2017['para']}"
# WAEMU's customs union date is credited to the WTO RTA database (Gate 3 fixes, reviews/verify-report.md F3): its entry
# into force for RTA 97, which the WTO records as a customs union, read from the WTO columns of policy_agreements.csv so
# the value comes from the source the note names. The BCEAO chronology gives the same date, in its 2000 row (checked by
# hand in reviews/fix/F-20261129-9.md, and since 7 Dec 2026 read by chrono_facts.py, so the chart credits it too), and
# so do the clean fact row and config/peers.json. The chronology's 1996 row gives the start first planned,
# 1 January 1998. Stop if any of the dates differs.
_waemu_rta = ag[ag["desta_number"] == "688"]
assert len(_waemu_rta) == 1 and (_waemu_rta.iloc[0]["wto_rta_id"], _waemu_rta.iloc[0]["wto_type"]) == (97, "CU"), \
    f"WAEMU is not RTA 97, a customs union, in policy_agreements.csv: {_waemu_rta[['wto_rta_id', 'wto_type']].values.tolist()}"
cu_iso = str(_waemu_rta.iloc[0]["wto_in_force_goods"])
assert cu_iso == cf.loc["waemu_customs_union", "date_or_period"] == bf["WAEMU"]["customs_union_in_force"], \
    (f"WAEMU customs union date: WTO RTA database {cu_iso}, clean fact row (BCEAO chronology) "
     f"{cf.loc['waemu_customs_union', 'date_or_period']}, config/peers.json {bf['WAEMU']['customs_union_in_force']}")
cu_date = c.iso_date(cu_iso)
# Second source for the date (Cayden's decision of 1 Dec 2026, which widens the Gate 3 credit to the WTO): the BCEAO
# chronology, read from the saved PDF by chrono_facts.py, which takes the year from the table row the entry sits in.
# It must give the WTO's date, and the BCEAO chronology the chart lists must be the file chrono_facts.py read.
assert CHR["date"] == cu_iso, \
    f"BCEAO chronology {CHR['date']} (PDF page {CHR['pdf_page']}) differs from the WTO RTA database {cu_iso}"
assert (CHR["source"]["url"], CHR["source"]["retrieved"]) == (SRC_CHRONO["url"], SRC_CHRONO["retrieved"]), \
    f"chrono_facts.py read {CHR['source']}, the chart cites {SRC_CHRONO}"
peg = BF["peg"]["values"]
cet_start = BF["cet_start"]["values"]["date"]
free_mvt = bits[bits["short_title"].str.startswith("ECOWAS Protocol on Movement of Persons")].iloc[0]
eco_first = BF["eco_planned"]["values"]["first"]
afc = base.set_index("desta_number").loc["988"]
afc_n = int(latest_n["988"])
afc_in_force = c.iso_date(afc["wto_in_force_goods"])
sen_chair = c.official(f"Senegal's president has chaired ECOWAS since {c.iso_date(cf.loc['senegal_chairs_ecowas', 'date_or_period'])}",
                       "senegal_ecowas_chair", CID, SRC_ECOWAS_CHAIR)
assert not sen_chair or c.G19_STATUS != "restored", "the ECOWAS chair is not a restored fact (R2)"
afc_sen = c.official("Ratified, tariff schedule adopted but not yet in national law, so not yet trading under it",
                     "afcfta_senegal_stage", CID, [SRC_AU, SRC_AFCFTA_SEC])
stage_rows = [
    ["WAEMU (UEMOA)", f"{len(waemu_members)}",
     f"Yes, for goods that meet its rules of origin. Industrial goods made with inputs from outside the bloc must "
     f"change their four-digit tariff heading or have regional value added of at least {origin_pct}% of the "
     f"ex-factory price ({BS['W3']['year']} WTO review)",
     f"Yes. Customs union since {cu_date} (WTO and BCEAO). Applies the ECOWAS common tariff since {cet_start}",
     "Not yet. Goods still do not move freely, with informal taxes and road checkpoints (WTO review)",
     f"Yes. One currency, the CFA franc, fixed to the euro since {peg['date']}, and one central bank, the BCEAO",
     "Customs union plus monetary union", "Member"],
    ["ECOWAS (CEDEAO)", f"{len(ecowas_members)}",
     "Yes in principle, limited in practice by rules of origin and paperwork (WTO review)",
     f"Yes. Common external tariff since {cet_start}. The WTO classes ECOWAS as a customs union",
     f"Partly. Free movement of persons protocol signed {c.iso_date(free_mvt['date_signed'])}, in force "
     f"{c.iso_date(free_mvt['date_in_force'])} (UNCTAD)",
     f"No. A single currency is planned. It was first targeted for {eco_first} (WTO review)",
     "Customs union", "Member" + (f". {sen_chair}" if sen_chair else "")],
    ["AfCFTA", f"{afc_n} signatories (DESTA)",
     f"Being phased in. In force since {afc_in_force} (WTO)", "No, each member keeps its own external tariff",
     "No", "No", "Free trade area", "Party (WTO)" + (f". {afc_sen}" if afc_sen else "")],
]
# DESTA's only input here is the AfCFTA signatory count, from its list of treaties
src_stage = [SRC_CHRONO, SRC_UMOA, SRC_ORIGIN, SRC_RTA, SRC_DESTA["list"], SRC_UNCTAD, BS["W3"], BS["B1"]]
src_stage += c.marked(SRC_AU, SRC_AFCFTA_SEC) if afc_sen else []
stage_off_note = (f" Facts marked {c.LABEL} come from official texts: Senegal's AfCFTA status (African Union, AfCFTA "
                  f"Secretariat, {AFC_SEC_ASOF})." if afc_sen else "")
c.write_chart({
    "id": CID,
    "title": "How far each bloc has integrated: the integration ladder",
    "type": "table",
    "units": "stage reached (yes, partly, no)",
    "data": {"columns": ["Bloc", "Members now", "Free trade inside the bloc", "Common external tariff (customs union)",
                         "Common market (free movement of people and capital)", "Monetary union", "Stage reached",
                         "Senegal"],
             "rows": stage_rows},
    "sources": src_stage,
    "note": ("The ladder runs from free trade area (no tariffs inside) to customs union (plus one external tariff), "
             "common market (plus free movement of workers and capital), economic union and monetary union (one "
             "currency). WAEMU's customs union date is its entry into force in the WTO RTA database, and the BCEAO's "
             f"chronology gives the same date in its table row for {CHR['year']} (page {CHR['pdf_page']} of the PDF, "
             f"{CHR['printed_page']} as printed). WAEMU's member list "
             "is from the BCEAO, and the euro peg from the BCEAO's history of the CFA franc. WAEMU's origin rule, the "
             "common tariff date and the single-market and "
             f"single-currency points are from the {BS['W3']['short']} "
             f"({c.names_list([origin_para] + [c.para(BF[k]['cites'][0]) for k in ('cet_start', 'no_single_market', 'eco_planned')])}), "
             f"so they describe {BS['W3']['year']}. The WTO's factual presentation of the WAEMU treaty, signed in "
             f"{treaty_year}, gives an older rule from the treaty's annex, value added of at least {origin_pct_treaty}% "
             f"of the ex-factory price, and says the Council of Ministers may change these percentages. "
             f"ECOWAS membership is the WTO list less {exit_names}, which left on "
             f"{c.iso_date(exit_date)} "
             "(BCEAO chronology). They stay in WAEMU and still apply the common tariff. AfCFTA's in-force date and "
             "Senegal's party status are from the WTO RTA database." + stage_off_note),
    # Every count and date below is also in the table or the note (round-3 grader: the takeaway must state them).
    "takeaway": (f"WAEMU is Senegal's deepest bloc. Its {len(waemu_members)} members have been a customs union since "
                 f"{cu_date} and share one currency, the CFA franc, fixed to the euro since {peg['date']}. So Senegal "
                 f"sets neither its own tariff nor its own exchange rate. ECOWAS, with {len(ecowas_members)} members "
                 f"since {c.iso_date(exit_date)}, is a customs union with the same tariff but no common currency. The "
                 f"AfCFTA, in force since {afc_in_force} with {afc_n} signatories, is only a free trade area"
                 + (f", which Senegal has ratified but does not yet trade under {c.LABEL}." if afc_sen else ".")),
    "rubric_rows": ["7.3"],
    "script": SCRIPT,
})

# ------------------------------------------------------------------ chart: s7-bloc-members
CID = "s7-bloc-members"
appl = tar_rows[(tar_rows["scope"] == "all") & (tar_rows["measure"] == "mfn_applied_simple_avg")].set_index("iso3")
west = list(PEERS_CFG["countries"].keys())
west = [c.FOCUS] + sorted([i for i in west if i != c.FOCUS], key=lambda i: NAMES[i])
STAGE = {"ratified; trading under AfCFTA (notified)": "Trading under it",
         "ratified; schedule domesticated, not yet notified as trading": "Ratified, schedule in national law, not yet trading",
         "ratified; tariff schedule adopted, not yet domesticated": "Ratified, schedule not yet in national law",
         "signed, not ratified; tariff schedule adopted, not yet domesticated": "Signed, not ratified"}
mem_rows = []
afc_counts: dict[str, int] = {}
suspended: list[str] = []
for iso in west:
    w = "Member" if iso in waemu_members else "No"
    if iso in exits:
        e = f"Left on {c.iso_date(exits[iso])}"
    elif iso in ecowas_members:
        e = "Member"
        susp = bloc_row(iso, "ECOWAS")["suspension"]
        # Gate 2, D17 (c): a suspension rests on an ECOWAS communique, an official text. The official texts were never
        # cleared and the fallbacks are final (DECISIONS.md C3), and ECOWAS texts are not among the restored facts
        # (R1, R2), so it stays off the section 7 page and the cell reads "Member" as Guinea's does. The detail stays in
        # config/peers.json and data/clean/policy_blocs.csv.
        if c.restored(f"ecowas_suspension_{iso}") and isinstance(susp, str) and susp.startswith("since"):
            suspended.append(iso)
            when = re.search(r"since (\d{4}-\d{2}-\d{2})", susp).group(1)
            t = c.official(f"suspended from decision-making bodies since {c.iso_date(when)}", f"ecowas_suspension_{iso}",
                           CID, c.row_source(bloc_row(iso, "ECOWAS"), "ECOWAS communique on Guinea-Bissau"))
            if t:
                e += f", {t}"
    else:
        e = "No"
    a = "Member" if iso in aes_members else "No"
    rate = appl.loc[iso] if iso in appl.index else None
    rate_txt = f"{c.fmt(rate['value'])} ({int(rate['year'])})" if rate is not None else "n/a"
    afc_status = bloc_row(iso, "AfCFTA")["status"]
    afc_txt = STAGE[afc_status]
    afc_counts[afc_txt] = afc_counts.get(afc_txt, 0) + 1
    row = [NAMES[iso], iso, w, e, a, rate_txt]
    # The AfCFTA stage column stays out (R2): each cell is only logged as left out.
    shown = c.official(afc_txt, f"afcfta_stage_{iso}", CID, SRC_AFCFTA_SEC)
    assert shown is None, "the AfCFTA stage column is not a restored fact (R2)"
    mem_rows.append(row)
cols = ["Country", "ISO3", "WAEMU", "ECOWAS", "AES", "MFN applied tariff, simple average (%, year)"]
on_cet = [i for i in west if i in appl.index and round(float(appl.loc[i, "value"]), 6) == round(TAR["ranks"]["applied_all"]["value"], 6)]
trading = [i for i in west if STAGE[bloc_row(i, "AfCFTA")["status"]] == "Trading under it"]
# Gate 2, D17 (d): the AfCFTA finding holds only for the countries in this table, so the sentence carries its own
# scope ("of these 15 West African countries") and no other page can lift it without it. The count is the number of
# table rows, and every row must carry an AfCFTA stage for the claim to cover the whole table.
n_table = len(mem_rows)
assert sum(afc_counts.values()) == n_table == len(west), (afc_counts, n_table, len(west))
assert trading, "no West African country trades under the AfCFTA any more: rewrite the sentence"
assert trading == OFF["afcfta_secretariat"]["trading_west_africa"], \
    f"policy_blocs.csv marks {trading} as trading, the Secretariat's saved page {OFF['afcfta_secretariat']}"
# Who trades under the AfCFTA rests only on the AfCFTA Secretariat's tracker, an official text. R1 lets this one
# sentence come back with the label, without the stage column (R2), so the note names the tracker with the label too.
afc_sentence = c.official(f"Only {c.names_list([NAMES[i] for i in trading])}, of these {n_table} West African "
                          f"countries, {'trades' if len(trading) == 1 else 'trade'} under the AfCFTA so far",
                          "afcfta_trading_west_africa", CID, SRC_AFCFTA_SEC)
afc_sentence = afc_sentence + "." if afc_sentence else ""
afc_note = (f"Facts marked {c.LABEL} come from an official text: which of these countries trade under the AfCFTA, "
            f"from the AfCFTA Secretariat's tariff-offer tracker ({AFC_SEC_ASOF}). " if afc_sentence else "")
off_cet_txt = c.names_list([f"{NAMES[i]} ({c.pct(TAR['off_cet_values'][i])}, {TAR['off_cet_years'][i]})"
                            for i in TAR["off_cet"]])
mem_sources = [SRC_UMOA, SRC_RTA, SRC_CHRONO, SRC_WTO_TAR]
mem_sources += c.marked(SRC_AFCFTA_SEC) if afc_sentence else []
mem_sources += [c.row_source(bloc_row(i, "ECOWAS"), f"ECOWAS communique on {NAMES[i]} (suspension)") for i in suspended]
c.write_chart({
    "id": CID,
    "title": f"West African bloc membership and the common tariff, {c.iso_date(STATUS_ASOF[:7])}",
    "type": "table",
    "units": "membership status and percent",
    "data": {"columns": cols, "rows": mem_rows},
    "sources": mem_sources,
    "note": (f"WAEMU members from the BCEAO's member list, ECOWAS from the WTO RTA database less the {c.word(len(exits))} "
             f"exits, which take effect on {c.iso_date(exit_date)} in the BCEAO chronology. AES = Alliance of Sahel States "
             f"(BCEAO chronology). Tariffs are WTO tariff profile simple averages. {afc_note}"
             f"Status checked on {c.iso_date(STATUS_ASOF)}, as recorded in the clean files."),
    "takeaway": (f"{len(on_cet)} of these {len(west)} countries apply the same {c.pct(TAR['ranks']['applied_all']['value'])} "
                 f"average tariff, including {exit_names}, which left ECOWAS but stay in WAEMU. The exception is "
                 f"{off_cet_txt}. {afc_sentence}").strip(),
    "rubric_rows": ["7.3"],
    "script": SCRIPT,
})

# ------------------------------------------------------------------ facts
facts = {
    "n_desta_entries": int(len(ag)), "n_base": n_base,
    "in_force_ptas": in_force_ptas, "depth": depth,
    "scope": {no: scope_cell(base.set_index("desta_number").loc[no]) for no in ("688", "367", "988")},
    "scope_phrase": {no: (lambda s: s[0].lower() + s[1:])(scope_cell(base.set_index("desta_number").loc[no])
                                                          .replace(". Also ", ", plus "))
                     for no in ("688", "367", "988")},
    "waemu": {"members": waemu_members, "n": len(waemu_members), "cu_date": cu_date,
              "cu_bceao": {"year": CHR["year"], "pdf_page": CHR["pdf_page"], "printed_page": CHR["printed_page"]},
              "origin_pct": origin_pct,
              "origin_para": ORIGIN_2017["para"], "origin_pct_treaty_annex": origin_pct_treaty,
              "treaty_year": treaty_year, "origin_clean_row": {"value": _ro["value"], "source_file": _ro["source_file"]},
              "treaty_signed": bf["WAEMU"]["treaty_signed"], "treaty_in_force": bf["WAEMU"]["treaty_in_force"],
              "peg_date": peg["date"], "peg_rate": peg["rate"]},
    "ecowas": {"members": ecowas_members, "n": len(ecowas_members), "exit_date": exit_date, "exits": sorted(exits),
               "cet_start": cet_start, "revised_signed": bf["ECOWAS"]["revised_treaty_signed"],
               "in_force_wto": bf["ECOWAS"]["in_force_wto_rta"], "free_movement_signed": free_mvt["date_signed"],
               "free_movement_in_force": free_mvt["date_in_force"], "eco_first_target": eco_first},
    "afcfta": {"n_signatories_desta": afc_n, "in_force": afc["wto_in_force_goods"],
               "au_page_date": re.search(r"AU web page shows (\d{1,2} \w+ \d{4})", cf.loc["afcfta_in_force", "fact"]).group(1),
               "notified_wto": BF["afcfta_notified"]["values"]["date"], "trading_west_africa": trading,
               "stage_counts": afc_counts, "sen_ratified": sen_ratified,
               "status_restored": bool(afc_extra), "trading_restored": bool(afc_sentence)},
    "on_cet": on_cet, "n_west": len(west),
    "agoa": {"end": agoa_end, "public_law": agoa_pl, "since": BF["agoa_since"]["values"]["date"],
             "signed": PL["approved_text"], "restored": bool(agoa_extra)},
    "epa_civ_gha": BF["epa_civ_gha"]["values"],
    "date_checks": checks,
}
c.write_facts("agreements", facts)
c.write_pending("agreements", SCRIPT)
print(f"agreements: {n_base} base treaties, in-force year disagreements {[(x['agreement'], x['years']) for x in checks]}")
print(f"on CET: {len(on_cet)} of {len(west)}, AfCFTA trading in West Africa: {trading}")
