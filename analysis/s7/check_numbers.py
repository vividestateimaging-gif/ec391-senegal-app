"""Independent re-check of section 7 headline numbers, without common.py or the facts files.

Part A re-derives the headline numbers straight from data/clean/ in a second way and compares them with the
chart files. Part B checks the numbers that research/policy-brief.md (an AI-written Wave 1 brief) took from the
2017 WTO Trade Policy Review against the text of the saved PDFs in data/raw/wto/ (read only, nothing is written).
Part C re-reads the two 2017 zone laws in data/raw/sez_official/ (official texts that were never cleared, so since the
fallbacks became final on 8 Dec 2026 the site no longer quotes them) to confirm that the laws do not contradict where
the s7-sez-regime note places BCEAO's fishing and services sectors, from the WTO's summary of the law alone.
Prints PASS/FAIL per check. Exit code 1 if any check fails.

Run: .venv/bin/python -I analysis/s7/check_numbers.py   (-I because it reads downloaded PDFs)
"""
from __future__ import annotations

import json
import pathlib
import re
import sys
from urllib.parse import urlparse

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "clean"
CHARTS = ROOT / "charts"
fails = 0


def check(label: str, ok: bool, detail: str = "") -> None:
    global fails
    print(("PASS " if ok else "FAIL ") + label + (f"  [{detail}]" if detail else ""))
    if not ok:
        fails += 1


def chart(cid: str) -> dict:
    return json.loads((CHARTS / f"{cid}.json").read_text(encoding="utf-8"))


def read(name: str, **kw) -> pd.DataFrame:
    return pd.read_csv(CLEAN / name, keep_default_na=False, na_values=[""], **kw)


def part_a() -> None:
    reg = read("regions.csv")
    ssa = set(reg.loc[(reg["region_code"] == "SSF") & (reg["is_aggregate"].astype(str) == "0"), "iso3"])

    # --- 7.1 tariff rank: count economies strictly below Senegal (1 = lowest), summary table rows only
    t = read("policy_tariffs.csv")
    s = t[(t["scope"] == "all") & (t["measure"] == "mfn_applied_simple_avg")
          & t["source"].str.contains("Summ_all", regex=False)].drop_duplicates("iso3").set_index("iso3")["value"]
    sen = float(s["SEN"])
    g_rank, g_n, g_tie = int((s < sen).sum()) + 1, len(s), int((s == sen).sum())
    ss = s[s.index.isin(ssa)]
    r_rank, r_n, r_tie = int((ss < sen).sum()) + 1, len(ss), int((ss == sen).sum())
    print(f"info SEN applied {sen}: {g_rank} of {g_n} (tie {g_tie}), SSA {r_rank} of {r_n} (tie {r_tie})")
    rk = chart("s7-tariff-peers")["rank"]
    check("tariff rank field matches", (rk["global"], rk["global_n"], rk["regional"], rk["regional_n"]) == (g_rank, g_n, r_rank, r_n), str(rk))
    row = chart("s7-tariff-ranks")["data"]["rows"][0]
    check("rank table first row", row[3] == f"{g_rank} of {g_n}" and row[4] == f"{r_rank} of {r_n}" and row[5].startswith(f"{g_tie} worldwide, {r_tie}"), str(row))
    check("EU counted once (EUN in N, no EU member states)", "EUN" in s.index and "FRA" not in s.index and "DEU" not in s.index)
    hi_rank = int((s > sen).sum()) + 1
    check("same position counted from the top is Wave 1's 24 of 132", (hi_rank, g_n) == (24, 132), f"{hi_rank} of {g_n}")

    # --- 7.1 top band above the binding: read the 25 to 50% range directly
    f = read("policy_tariffs_freqdist.csv")
    a = f[(f["iso3"] == "SEN") & (f["series"] == "applied_lines")].set_index(["scope", "bin"])["value"]
    b = f[(f["iso3"] == "SEN") & (f["series"] == "bound_lines")].set_index(["scope", "bin"])["value"]
    cb = {x["name"]: x["y"] for x in chart("s7-cet-bands")["data"]["series"]}
    ag_top = [v for k, v in cb.items() if k.startswith("Agricultural subheadings")][0][-1]
    na_top = [v for k, v in cb.items() if k.startswith("Non-agricultural subheadings")][0][-1]
    check("35% band = 25 to 50% range, agriculture", ag_top == float(a[("ag", "25_to_50")]), f"{ag_top} vs {a[('ag', '25_to_50')]}")
    check("35% band = 25 to 50% range, non-agriculture", na_top == float(a[("nonag", "25_to_50")]), f"{na_top}")
    check("no bound subheading above 50%", float(b[("ag", "50_to_100")]) + float(b[("ag", "over_100")]) + float(b[("nonag", "50_to_100")]) + float(b[("nonag", "over_100")]) == 0)
    bmax = float(t[(t["iso3"] == "SEN") & (t["scope"] == "all") & (t["measure"] == "bound_max_duty")]["value"].iloc[0])
    check("highest bound duty is 30", bmax == 30.0, str(bmax))

    # --- 7.2 market access: export-weighted duties, second computation with numpy-free sums
    d = read("policy_tariffs_duties_faced.csv")
    d = d[d["iso3"] == "SEN"]
    w = d["bilateral_imports_musd"]
    mfn = sum(w * d["mfn_avg_weighted"]) / sum(w)
    after = sum(w * (d["mfn_avg_weighted"] - d["pref_margin_weighted"])) / sum(w)
    last = chart("s7-market-access")["data"]["rows"][-1]
    check("market access weighted MFN and after-preference duty", last[4] == f"{mfn:.1f}" and last[6] == f"{after:.1f}", f"{mfn:.2f}, {after:.2f} vs {last}")

    # --- 7.2 agreements in force: WTO status 'In Force' among DESTA base treaties
    ag = read("policy_agreements.csv", dtype={"desta_number": str})
    base = ag[ag["entry_type"] == "base_treaty"]
    in_force = base[base["wto_status"] == "In Force"]["agreement"].tolist()
    check("18 DESTA base treaties include Senegal", len(base) == 18, str(len(base)))
    tk72 = chart("s7-agreements")["takeaway"]
    check("3 agreements in force (WTO status)", len(in_force) == 3 and tk72.startswith("Senegal is a party to 3 agreements in force"), str(in_force))
    # Design audit, 29 Nov 2026: Senegal is a party to all 3 (WTO) but does not yet trade under the AfCFTA (official
    # texts, never cleared, so the final build leaves the trading sentence out). The takeaway must never say it trades
    # under all of them.
    check("takeaway keeps party and trading apart (AfCFTA not yet)",
          not re.search(r"trades? under (?:3|three|all)\b", tk72) and ("trades under" not in tk72 or "not yet under the AfCFTA" in tk72),
          tk72[:160])

    # --- 7.3 ECOWAS members now: WTO party list (blocs file) minus former members
    bl = read("policy_blocs.csv", dtype=str)
    ec = bl[bl["bloc"] == "ECOWAS"]
    n_now = int(ec["status"].str.startswith("member").sum())
    n_left = int((ec["status"] == "former member").sum())
    cell = chart("s7-integration-stages")["data"]["rows"][1][1]
    check("ECOWAS members now = 12, three left", (n_now, n_left) == (12, 3) and cell == str(n_now), f"{n_now}, {n_left}, cell {cell}")
    wa = bl[bl["bloc"].str.startswith("WAEMU") & (bl["status"] == "member")]
    check("WAEMU has 8 members", len(wa) == 8 and chart("s7-integration-stages")["data"]["rows"][0][1] == "8", str(len(wa)))

    # --- 7.4 NTM shares
    n = read("policy_ntm.csv")
    cnt = n[(n["iso3"] == "SEN") & (n["table"] == "counts_by_chapter")].set_index("ntm_code")["value"]
    sps = 100 * cnt["A"] / cnt.sum()
    check("SPS share of Senegal's NTM records", f"{sps:.0f}%" in chart("s7-ntm-chapters")["takeaway"] and f"{cnt.sum():,.0f}" in chart("s7-ntm-chapters")["takeaway"], f"{sps:.2f} of {cnt.sum()}")
    cov = n[(n["iso3"] == "SEN") & (n["table"] == "summary_imports") & (n["metric"] == "coverage_ratio")]["value"].iloc[0]
    check("import coverage ratio in takeaway", f"{cov:.0f}%" in chart("s7-ntm-coverage")["takeaway"], str(cov))

    # --- 7.5 BITs and TIPs
    bt = read("policy_bits.csv", dtype=str)
    nb = int((bt["agreement_type"] == "BIT").sum())
    nbi = int(((bt["agreement_type"] == "BIT") & (bt["status"] == "In force")).sum())
    nt = int((bt["agreement_type"] == "TIP").sum())
    nti = int(((bt["agreement_type"] == "TIP") & (bt["status"] == "In force")).sum())
    check("29 BITs, 21 in force, 15 TIPs (DECISIONS.md)", (nb, nbi, nt) == (29, 21, 15), f"{nb}, {nbi}, {nt}, TIPs in force {nti}")
    check("BIT table rows and title", len(chart("s7-bits-table")["data"]["rows"]) == nb and f"{nb} signed, {nbi} in force" in chart("s7-bits-table")["title"])
    check("TIP table rows", len(chart("s7-investment-provisions")["data"]["rows"]) == nt)
    tl = chart("s7-bits-timeline")["data"]["series"]
    check("timeline ends at 29 signed and 21 in force", tl[0]["y"][-1] == nb and tl[1]["y"][-1] == nbi)
    # TIPs in force through a bloc: any title naming ECOWAS, WAEMU, AU or AfCFTA, so the US-WAEMU TIFA counts
    tin = bt[(bt["agreement_type"] == "TIP") & (bt["status"] == "In force")]
    via = tin[tin["short_title"].str.contains(r"\b(?:ECOWAS|WAEMU|AU|AfCFTA)\b", regex=True)]
    tifa = via[via["short_title"].str.contains("TIFA")]
    tk = chart("s7-investment-provisions")["takeaway"]
    check("TIPs in force through ECOWAS, WAEMU or the AU, TIFA included",
          len(via) == 8 and len(tifa) == 1 and f"{nti} treaties in force" in tk
          and f"{len(via)} of them through ECOWAS, WAEMU or the African Union" in tk
          and "trade and investment framework agreement with the United States" in tk,
          f"{len(via)} via a bloc of {nti}, TIFA rows {list(tifa['short_title'])}")

    # --- 7.3 Guinea-Bissau: suspension stays off the page, official texts not cleared (Gate 2, D17 c, final under C3)
    bm = chart("s7-bloc-members")
    cols = bm["data"]["columns"]
    gnb = [r for r in bm["data"]["rows"] if r[cols.index("ISO3")] == "GNB"][0]
    gin = [r for r in bm["data"]["rows"] if r[cols.index("ISO3")] == "GIN"][0]
    check("Guinea-Bissau ECOWAS cell is 'Member', as Guinea's", gnb[cols.index("ECOWAS")] == "Member" == gin[cols.index("ECOWAS")]
          and "suspen" not in json.dumps(bm).lower(), str(gnb))

    # --- 7.5 BIT coverage of the top 10 FDI sources, second way: partner names matched by hand-made ISO list
    bit_in_iso = {"CAN", "TUR", "IND", "ESP", "FRA", "MUS", "ITA", "MYS", "ZAF", "QAT", "TWN", "ARG", "KOR", "TUN",
                  "USA", "ROU", "GBR", "NLD", "SWE", "DEU", "CHE"}
    check("hand ISO list has 21 partners", len(bit_in_iso) == nbi)
    fd = read("fdi_by_source.csv")
    o = fd[(fd["iso3"] == "SEN") & (fd["measure"] == "inward_position") & (fd["data_type"].str.startswith("official"))]
    o = o[o["year"] == o["year"].max()]
    world = float(o[o["counterpart_type"] == "world total"]["value"].iloc[0])
    top = o[o["counterpart_type"] == "economy"].nlargest(10, "value")
    cov_n = int(top["counterpart_iso3"].isin(bit_in_iso).sum())
    cov_s = 100 * float(top.loc[top["counterpart_iso3"].isin(bit_in_iso), "value"].sum()) / world
    tk = chart("s7-bits-fdi-sources")["takeaway"]
    check("top-10 FDI sources with a BIT in force", f"Only {cov_n} of" in tk and f"{cov_s:.0f}%" in tk, f"{cov_n}, {cov_s:.2f}")

    # --- 7.6 FDI debt inflows (intercompany loans) by sector (BCEAO), a second way: plain sums over the published total
    sf = read("fdi_sector_flows.csv")
    sf = sf[sf["iso3"] == "SEN"]
    by = sf[sf["indicator"] == "fdi_inflow_debt_instruments_by_sector"]
    yr = by["year"].max()
    s2 = by[by["year"] == yr].set_index("sector_en")["value"]
    tot = float(sf[(sf["indicator"] == "fdi_inflow_debt_instruments_total") & (sf["year"] == yr)]["value"].iloc[0])
    check("eight sectors add up to the debt total", len(s2) == 8 and abs(float(s2.sum()) - tot) < 0.05,
          f"{len(s2)} sectors, {float(s2.sum()):.1f} vs {tot}")
    off = 100 * float(s2[["Hydrocarbons", "Mining", "Construction", "Energy"]].sum()) / tot
    ind = 100 * float(s2["Industry"]) / tot
    sz = chart("s7-sez-regime")
    check("off-list sectors' share of FDI debt inflows and industry's in the takeaway",
          f"took {off:.1f}% of FDI debt inflows (intercompany loans) and industry {ind:.1f}%" in sz["takeaway"]
          and off > 50 and "cannot have taken most of these loans" in sz["takeaway"], f"{off:.2f}, {ind:.2f}")
    check("note names the debt total and every sector's share", f"{tot:,.1f} billion CFA francs" in sz["note"]
          and all(f"({100 * float(s2[k]) / tot:.1f}%)" in sz["note"]
                  for k in ("Telecommunications services", "Industry", "Fishing", "Services")),
          f"total {tot:,.1f}")
    check("fishing and services are not in the off-list group", "We count hydrocarbons, mining, construction and "
          "energy (" in sz["note"] and not re.search(r"(fishing|services)[^.]*none of them on the zone", sz["takeaway"]))
    check("no net FDI wording left in the zone chart", "net FDI" not in json.dumps(sz), "")
    bop = [s for s in sz["sources"] if s["name"].startswith("BCEAO")]
    check("zone chart cites the sector file's own source", len(bop) == 1
          and (bop[0]["url"], bop[0]["retrieved"]) == tuple(by[["source_url", "retrieved"]].drop_duplicates().iloc[0]),
          str(bop))

    # --- every s7 chart: the fallbacks are final (DECISIONS.md C3, 8 Dec 2026), so no chart carries the retired
    # pending_clearance field or says "pending clearance" anywhere, and none cites an official text that was not cleared.
    official = ("ecowas.int", "au.int", "au-afcfta.org", "ustr.gov", "govinfo.gov", "faolex.fao.org")
    for p in sorted(CHARTS.glob("s7-*.json")):
        c = json.loads(p.read_text(encoding="utf-8"))
        says = "pending clearance" in json.dumps(c, ensure_ascii=False).lower()
        hosts = [s["url"] for s in c["sources"]
                 if any((urlparse(s["url"]).hostname or "") in (d, "www." + d)
                        or (urlparse(s["url"]).hostname or "").endswith("." + d) for d in official)]
        check(f"{p.stem}: no pending tag or field, no official-text source", not says and "pending_clearance" not in c
              and not hosts, f"text {says}, field {'pending_clearance' in c}, official hosts {hosts}")


def pdf_text(path: pathlib.Path) -> str:
    from pypdf import PdfReader
    txt = " ".join((pg.extract_text() or "") for pg in PdfReader(str(path)).pages)
    return re.sub(r"\s+", " ", txt)


def part_b() -> None:
    w2 = ROOT / "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf"
    w3 = ROOT / "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf"
    if not (w2.exists() and w3.exists()):
        print("info WTO review PDFs not on this machine, part B skipped")
        return
    a, m = pdf_text(w2), pdf_text(w3)
    probes = [
        ("W2: 115 tariff lines above the bindings", a, r"115 (tariff )?lines"),
        ("W2: bindings between 15 and 30", a, r"15 (per ?cent|%)? ?(and|to) 30"),
        ("W2: 28 BITs signed, 16 in force", a, r"28 [^.]{0,80}16"),
        ("W2: groundnut duty CFAF 15 and 40 per kg", a, r"CFAF ?15[^.]{0,120}CFAF ?40"),
        ("W2: scrap metal export ban since May 2013", a, r"(scrap|ferrous)[^.]{0,200}2013|2013[^.]{0,200}(scrap|ferrous)"),
        ("W2: poultry ban since 2005", a, r"(poultry)[^.]{0,200}2005|2005[^.]{0,200}poultry"),
        ("W2: Diass, CFAF 100 million, 150 jobs, 60% exports", a, r"Diass.{0,200}CFAF 100 million.{0,200}150 direct jobs.{0,200}60 ?% of their turnover"),
        ("W2: SEZ corporate tax 15% and up to 25 years", a, r"25 years"),
        ("W3: CET bands 0, 5, 10, 20 and 35", m, r"five bands \(zero, 5 ?%, 10 ?%, 20 ?% and 35 ?%\)"),
        ("W3: CET in force 1 January 2015", m, r"1 January 2015"),
    ]
    for label, text, pat in probes:
        hit = re.search(pat, text, flags=re.I)
        check(label, bool(hit), hit.group(0)[:90] if hit else "not found")

    # --- fixes of 25 Nov 2026: the numbers on the page against the PDF text, read here a second way
    o = re.search(r"change in the first four digits of the HS tariff heading or community value added of (\d+) ?% or more", m)
    cell = chart("s7-integration-stages")["data"]["rows"][0][2]
    check("W3 para 3.35 origin rule on the integration ladder", bool(o) and f"at least {o.group(1)}% of the ex-factory price" in cell
          and "four-digit tariff heading" in cell, f"{o.group(1) if o else None} vs {cell[:120]}")
    fp = ROOT / "data/raw/wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf"
    old = re.search(r"value added is at least (\d+) ?% of the ex ?-?factory price", pdf_text(fp)) if fp.exists() else None
    check("factual presentation's older rule kept in the note", bool(old)
          and f"at least {old.group(1)}% of the ex-factory price" in chart("s7-integration-stages")["note"],
          old.group(1) if old else "not found")
    sez = chart("s7-sez-regime")["data"]["rows"]
    efe = re.search(r"obligation to re ?-? ?export (\d+) ?% of output", a)
    check("W2 para 3.4 free export enterprises' 80% export duty in the zone table", bool(efe)
          and any(f"export {efe.group(1)}% of their output" in r[2] for r in sez), efe.group(1) if efe else "not found")
    t33 = re.search(r"Total exemptions ((?:[\d.]+ ){4}[\d.]+) - Mining Code ((?:[\d.]+ ){4}[\d.]+) .{0,200}?Total, in % of "
                    r"fiscal revenue (?:[\d.]+ ?% ){4}([\d.]+) ?%", a)
    row = [r for r in sez if r[1].startswith("Tax exemptions")]
    if t33 and row:
        tot, mine = t33.group(1).split(), t33.group(2).split()
        ok = (f"CFAF {tot[-1]} billion in 2013 ({t33.group(3)}% of fiscal revenue)" in row[0][2]
              and f"{max(tot, key=float)} billion at the 2012 peak" in row[0][2] and f"took {mine[-1]} billion" in row[0][2])
        check("W2 Table 3.3 exemptions in the zone table", ok, f"{tot}, {mine}, {t33.group(3)}")
    else:
        check("W2 Table 3.3 exemptions in the zone table", False, f"table {bool(t33)}, row {bool(row)}")


def part_c() -> None:
    """The zone law's own target list, read from the two 2017 laws (official texts, never cleared, so the site no
    longer quotes them): the laws must not contradict where zones_restrictions.py places BCEAO's fishing and services
    sectors from the WTO's summary of the law alone."""
    l6 = ROOT / "data/raw/sez_official/faolex_sen165640.pdf"   # Law 2017-06, the zones
    l7 = ROOT / "data/raw/sez_official/faolex_sen165641.pdf"   # Law 2017-07, the incentives
    if not (l6.exists() and l7.exists()):
        print("info zone law PDFs not on this machine, part C skipped")
        return
    t6, t7 = pdf_text(l6), pdf_text(l7)
    semi = "[;;]"   # the Journal officiel text uses U+037E (Greek question mark), which looks like a semicolon
    aim = re.search(r"orientées vers le développement (.{0,400}?)" + semi, t6)
    targets = aim.group(1) if aim else ""
    check("Law 2017-06 statement of reasons lists services in general among the zones' targets",
          bool(re.search(r"manufacturières et de services\s*$", targets)) and "services médicaux" in targets,
          targets[:200] or "not found")
    a12 = re.search(r"Article 12\..{0,600}?(notamment dans les secteurs [^;;]+)" + semi, t6)
    check("Law 2017-06 Article 12 names services among the sectors the zones should attract",
          bool(a12) and "des services" in a12.group(1), a12.group(1) if a12 else "not found")
    defs = re.search(r"Article 2\..*?Chapitre II", t6)
    check("neither zone law mentions fishing, and agribusiness is named but never defined",
          not re.search(r"p[êe]che|halieuti|poisson", f"{t6} {t7}", flags=re.I) and "agrobusiness" in t6
          and bool(defs) and "agro" not in defs.group(0).lower() and "agro" not in t7.lower(),
          f"definitions found {bool(defs)}")
    # The final build no longer quotes the law. The note places fishing and services from the WTO's summary alone (its
    # agribusiness and medical services may partly cover them), which the three checks above show the law does not
    # contradict.
    note = chart("s7-sez-regime")["note"]
    check("zone chart note places fishing and services from the WTO's summary, without quoting the law",
          "which its agribusiness and medical services may partly cover" in note
          and "zone law itself" not in note and "services in general are a target" not in note)


def main() -> int:
    part_a()
    part_b()
    part_c()
    print(f"\n{fails} check(s) failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
