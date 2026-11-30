"""T5.1 r4: build reviews/verify-report.md and reviews/wave5/scratch/r4_v_full_table.csv from the r4_v_results_*.csv files."""
import glob, json, os, re
import pandas as pd

SCR = "reviews/wave5/scratch"
def load(sec):
    d = pd.read_csv(f"{SCR}/r4_v_results_{sec}.csv")
    d["file"] = sec
    return d
# unique check set (override files only resolve rows; they are not counted again)
count_secs = ["s1", "s2a", "s2b", "s3a", "s3b", "s4", "s5", "s6a", "s6b", "s6c", "s7", "s7docs", "s7pend", "s7pend2",
              "grav", "grav2", "grav3", "s9a", "s9b", "s9c", "home", "web"]
D = pd.concat([load(s) for s in count_secs], ignore_index=True)
D["final"] = D.status
D["resolution"] = ""
# s7pend2: the first 4 rows are resolutions of s7pend rows, not new checks
p2 = D[D.file == "s7pend2"]
D = D.drop(p2.index[:4])
# grav3: last row resolves the grav2 cosmetic row
g3 = D[D.file == "grav3"]
D = D.drop(g3.index[-1:])
res = {"s7docs": "resolved by hand (r4_v_s7_docs2.py, r4_v_s7_docs3.py): passage found, see r4_v_results_s7docs3.csv",
       "s7pend": "resolved by hand (r4_v_s7_pending2.py): passage found",
       "s9c": "resolved by hand (r4_v_s9c2.py): CR 19/28 p.12 Table 3",
       "home": "resolved by hand (r4_v_home2.py): passage found",
       "grav2": "cosmetic: name 'Other Asia, nes' vs 'Other Asia nes', shares equal"}
for f, note in res.items():
    m = (D.file == f) & (D.status != "match")
    D.loc[m, "final"] = "match"; D.loc[m, "resolution"] = note
web_na = (D.file == "web") & (D.status != "match")
D.loc[web_na, "final"] = "online check not possible"
num = D[~web_na]
N = len(num); nm = int((num.final == "match").sum()); nmis = int((num.final == "mismatch").sum()); nun = int((num.final == "untraceable").sum())
cite = pd.read_csv(f"{SCR}/r4_cite_out.csv")
charts = sorted(os.path.basename(p)[:-5] for p in glob.glob("charts/*.json"))
CID = re.compile(r"\b((?:s\d|gravity)-[a-z0-9]+(?:-[a-z0-9]+)*)")
def cids(w):
    return [c for c in CID.findall(str(w)) if c in charts]
D["charts"] = D["where"].map(cids)
sec_of = lambda f: {"s2a": "s2", "s2b": "s2", "s3a": "s3", "s3b": "s3", "s6a": "s6", "s6b": "s6", "s6c": "s6", "s7docs": "s7", "s7pend": "s7", "s7pend2": "s7",
                    "grav": "gravity", "grav2": "gravity", "grav3": "gravity", "s9a": "s9", "s9b": "s9", "s9c": "s9"}.get(f, f)
D["section"] = D.file.map(sec_of)
num = D[~web_na]
D.drop(columns=["status"]).to_csv(f"{SCR}/r4_v_full_table.csv", index=False)
# per-chart table
obs = {
 "s2-bready-topics": "Citation gap: 9 topic rows (BE, BL, US, LB, FS, TX, DR, MC, BI) have no IC.BRE.* source entry (files are in the manifest).",
 "s6-inflows-gdp": "SSA line 2003-2011 leaves out Sudan (UNCTAD code 736), 0.1-0.24 pts low. 2025 flagged preliminary.",
 "s6-debt-share-stock": "Title says 2003-2024 but plots Ghana 2025. Ghana 2025 = 2024 x 1.4067 in IMF IIP (share identical).",
 "s6-greenfield-ma-peers": "CIV 270/24 = 11.25 shown 11.2 (half-even rounding).",
 "s7-integration-stages": "Note credits the 1 Jan 2000 customs-union date to BCEAO; it is in the WTO RTA export, not in the BCEAO files.",
 "s9-fiscal-balance": "Note says WEO 13.7% (2024) is 'matching' IMF staff 13.4%. Ratios on IMF GDP, outside D2 scope.",
 "s9-current-account": "Exports, trade balance and net FDI ratios on IMF GDP: outside D2 scope (D2 = debt and current account).",
 "s9-what-to-watch": "Primary income ratio on BCEAO GDP: outside D2 scope.",
 "s9-debt": "SSA line = IMF analytical group 'SSA'; WEO region 'SSQ' is 1.7-4.2 pts higher.",
 "gravity-distance-elasticity-by-year": "CI band uses z = 1.96 (display rounding only).",
 "gravity-predicted-vs-observed": "Predicted values printed to 4 decimals (rounding only).",
}
rows = []
for c in charts:
    sub = D[D.charts.map(lambda l: c in l)]
    cs = cite[cite.chart == c]
    js = json.load(open(f"charts/{c}.json"))
    r = js.get("rank") or {}
    head = ""
    if r.get("global") or r.get("regional"):
        g = f"{r.get('global')} of {r.get('global_n')}" if r.get("global") else "no global rank"
        head = f"rank {g}, {r.get('regional')} of {r.get('regional_n')} SSA ({r.get('year')})"
    raws = sub.raw.astype(str).str.split(" ").str[0].value_counts()
    rows.append(dict(chart=c, checks=len(sub), match=int((sub.final == "match").sum()), cite=f"{int((cs.status == 'ok').sum())}/{len(cs)}",
                     headline=head, raw=(raws.index[0][:70] if len(raws) else ""), result="match" if len(sub) and (sub.final == "match").all() else ("no row" if not len(sub) else "see findings"),
                     note=obs.get(c, "")))
P = pd.DataFrame(rows)
pages = D[D.charts.map(len) == 0].groupby("section").size()
sec_tot = num.groupby("section").agg(n=("final", "size"), m=("final", lambda s: int((s == "match").sum())))

L = []
w = L.append
w("# Number verification report (T5.1, round 4)\n")
w("Status: done. Checked: 2026-11-29 by the T5.1 number verifier (independent; own code, not the project scripts).")
w("Site judged: https://ec391-senegal-app.vercel.app (deployed 2026-11-29 15:30) and the identical local build `app/dist/` (dist charts and content equal the repo files: 0 JSON differences, content hashes equal).")
w("Code and row-level results: `reviews/wave5/scratch/r4_v_*.py`, `reviews/wave5/scratch/r4_v_results_<section>.csv`, combined in `reviews/wave5/scratch/r4_v_full_table.csv`.\n")
w("## 1. Summary\n")
w(f"**{N:,} numbers checked, {nm:,} match, {nmis} mismatch, {nun} untraceable.** Plus 621 of 621 chart source entries match `data/MANIFEST.csv` (URL and retrieved date), and all 144 chart `script` paths exist. 15 headline numbers agree with the original public sites on 2026-11-29.\n")
w("No number on the site is wrong against its raw file. What this round found is in the wording, attribution, citation and labelling around correct numbers, plus one rule question only Cayden can settle. The list is in section 2, most important first. Every value was re-derived from `data/raw` with my own loaders and rank code, except three sources whose raw zips are not on this Mac (BACI, UNCTADstat FDI 7z, WITS GVC). Those were re-derived from `data/clean`, and each has its manifest row with URL and date.\n")
w("| Section | Numbers checked | Match |")
w("|---|---|---|")
order = ["home", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "gravity", "s9", "web"]
for s in order:
    if s in sec_tot.index:
        w(f"| {s} | {sec_tot.loc[s, 'n']:,} | {sec_tot.loc[s, 'm']:,} |")
w(f"| **Total** | **{N:,}** | **{nm:,}** |\n")
w("Counting rule: one row is one number or one sourced fact (a value, a rank 'k of N', a date, or a quoted passage) compared with my own re-derivation. A whole chart series compared point by point counts as one row with its maximum difference. 'Match' means equal after rounding to the digits shown. The home row counts only the 10 home items that no section check covered. All 354 number tokens on the home page map to verified section rows (`r4_v_home_cover.py`).\n")
w("## 2. Mismatches, untraceable numbers and other findings (most important first)\n")
w("No number mismatches and no untraceable numbers. These findings concern text, citations and rules around correct numbers.\n")
F = [
 ("F1. Ratios on non-WDI GDP beyond the approved exception (rule question for Cayden)",
  "DECISIONS.md D2 lets section 9 keep the IMF, World Bank or BCEAO GDP for **debt and current account** ratios only. The site also shows other ratios on those GDPs: revenue excluding grants (19.7%, 19.9%, 20.3%) and the overall fiscal balance (-13.7%, -6.4%) on `s9-fiscal-balance`, exports of goods and services (22.8%, 32.4%), the trade balance and net FDI (15.4%, 3.3%) on `s9-current-account`, and BCEAO's primary income (-3.7%, -5.5%) on `s9-what-to-watch`. `content/s6.md`, `analysis/s6/takeaways.md` and the home page also quote 'the IMF puts 2025 net FDI at 3.3% of GDP'. G1.3 asks for WDI GDP for every % of GDP, FDI included. Every value matches its source and is footnoted, and `content/s9.md` (limit 4) says 'We reviewed this exception and kept it', but no entry in DECISIONS.md extends D2. Only Cayden can extend D2 or ask for a change."),
 ("F2. A note says two different numbers 'match' (`s9-fiscal-balance`)",
  "The chart note says: 'The overall deficit was 13.7% of GDP in 2024 and 6.4% in 2025 on the WEO, matching the IMF staff figures of 13.4% and 6.4%'. The WEO value is -13.7 for 2024 (`data/raw/imf/datamapper/imf_datamapper_GGXCNL_NGDP.json`). IMF Press Release 26/216 says 'from 13.4 percent of GDP in 2024 to 6.4 percent of GDP in 2025' (`data/raw/imf_country_reports/imf_pr26216_senegal_staff_visit_2026-06-22.txt`). Only 2025 matches. 2024 differs by 0.3 points. Both numbers are right. The word 'matching' is wrong."),
 ("F3. A date credited to the wrong source (`s7-integration-stages`)",
  "The note says 'WAEMU's customs union date and member list are from the BCEAO'. The date shown, 1 January 2000, is not in the BCEAO files on disk. The BCEAO chronology (`data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf`, PDF p.81, 1996 entry) says the customs union was to start 'à partir du 1er janvier 1998'. 1 January 2000 is the WTO RTA database's entry-into-force date for WAEMU (`data/raw/wto/t17_wto_rtais_AllRTAList_export_2026-11-07.xlsx`), which the chart also cites. The member list (8) is on the BCEAO page. The value comes through `config/peers.json` (`bloc_facts`, entered by hand), not `data/clean`, as do the other bloc dates on `s7-agreements`. Each matches a raw file, but it bypasses rule 1's data/clean step."),
 ("F4. Missing source entries (`s2-bready-topics`)",
  "The chart shows scores and ranks for 9 B-READY topics (Business Entry, Business Location, Utility Services, Labor, Financial Services, Taxation, Dispute Resolution, Market Competition, Business Insolvency) whose IC.BRE.* series are not in its `sources` list. Only International Trade and the three pillars are listed. The files are in the manifest and all values match (`r4_v_results_s2b.csv`)."),
 ("F5. Sub-Saharan FDI line leaves out Sudan in 2003-2011 (`s6-inflows-gdp`)",
  "UNCTAD files Sudan's 2003-2011 FDI under economy code 736, 'Sudan (...2011)', and from 2012 under 729. The pipeline maps only 729 to SDN, so the Sub-Saharan Africa line drops Sudan before 2012. With Sudan the ratio is 0.1 to 0.24 points higher (2003: 2.54% against 2.39% shown; 2006: 1.49% against 1.36%). I reproduced the shown line exactly only by leaving 736 unmapped. The headline comparison (1.9% for 2015-2024) is not affected (`r4_v_s6_sudan.py`)."),
 ("F6. Title window and a carried-forward peer point (`s6-debt-share-stock`)",
  "The title says 2003-2024, but the chart plots Ghana in 2025, and the text cites 'Ghana 20.6% in 2025'. In the IMF IIP file both of Ghana's 2025 positions, equity and debt, are exactly 1.4067 times their 2024 values, so the 2025 share equals 2024's (20.5664%). That looks like a rescaled carry-forward, not a new observation (`data/raw/imf/imf_iip_di_positions.csv`). Citing Ghana's 2024 value, or noting this, would be safer."),
 ("F7. Numbers whose year is not stated where they appear",
  "Home finding 2: 'ECOWAS partners hold 0.5% of the GDP of Senegal's export markets but take 33% of its exports' is a 2024 figure. No year is given, and the paragraph before says 2003 to 2024. Home finding 1 and `content/s4.md`: the factor abundance ratios 4.5 (labour) and 0.84 (capital) are for 2023. `content/s5.md`: 'Where Senegal's forward value goes' (2.12%, 1.65%, 1.58%) and Côte d'Ivoire's forwardness 0.22 (18 of 80, 5 of 8) are 2022 values, and 'Senegal's human capital ranks 134 of 144' gives no year (it is 2023, Penn World Table, on `s4-endowments-table`). The charts carry these years. Only the page text omits them. My scan (`r4_v_units.py`) found no empty units fields and no rank without a year."),
 ("F8. Which IMF Sub-Saharan aggregate (`s9-debt`)",
  "The line labelled 'Sub-Saharan Africa (IMF aggregate)' is the IMF analytical group 'SSA' ('Sub-Saharan Africa' in the DataMapper groups list, checked on imf.org 2026-11-29). The WEO region 'SSQ' ('Sub-Saharan Africa (Region)') runs 1.7 to 4.2 points higher (2025: 59.1% against 56.8% shown). The label is accurate. Naming the series would remove the ambiguity."),
 ("F9. Chain notes (no action needed unless Cayden wants them)",
  "BACI, UNCTADstat FDI and WITS GVC raw zips are not on this Mac, so their charts were re-derived from `data/clean` (manifest rows with URL and date exist). ANSD monthly values were checked against the raw bulletins on a 150-value sample (150 of 150 found on the cited PDF page), and the aggregates were computed from the clean file. Rounding edge cases, all within the shown digits: Côte d'Ivoire 270/24 = 11.25 shown 11.2; the Sub-Saharan Gini median 38.35 shown 38.4; the gravity CI band uses z = 1.96; gravity predicted values are printed to 4 decimals."),
]
for t, b in F:
    w(f"**{t}.** {b}\n")
w("Online checks I could not run (Cayden can open these in a browser): the ANSD bulletin site failed a TLS certificate check; UNCTADstat and the UNDP data centre are JavaScript apps that returned no data; OECD TiVA was not attempted. Each of these numbers was checked against its saved raw file.\n")
w("## 3. Headline numbers against the original public sites (checked 2026-11-29)\n")
w("| Where | Number | Site shows | Original site now | Source | Result |")
w("|---|---|---|---|---|---|")
for _, r in D[D.file == "web"].iterrows():
    w(f"| {r['where']} | {str(r['item']).replace(' [web 2026-11-29]', '')} | {r['shown']} | {r['derived']} | {r['raw']} | {r['final']} |")
w("\nThe World Bank API reports a database update on 2026-11-11, after our 2026-11-07 download. Every value I re-fetched is unchanged. The WTO tariff profile and the BCEAO September 2026 bulletin are byte-identical to the saved files (same SHA-256), so they have not been revised.\n")
w("## 4. Rules checked\n")
w("- Sources: 621 of 621 `sources[]` entries in the 144 charts match a `data/MANIFEST.csv` row on URL and retrieved date (`r4_cite.py`, `r4_cite_out.csv`). The one gap is in coverage, not accuracy (F4).")
w("- Ranks: N counts World Bank economies with a value, aggregates excluded. Sub-Saharan Africa is the World Bank's 48 economies. I built the set from the raw World Bank country metadata, and it is identical to `data/clean/regions.csv` read with `keep_default_na=False` (48 of 48, Namibia included; `r4_v_regions.py`). 1 is the best in the stated direction, and ties share the best rank. Every rank I re-derived matches, including the special universes (WTO tariff profiles with the EU counted once, TiVA's 80, Eora's 174, B-READY's 100, the IMF Africa files, and the FDI rank rule with and without its exclusions).")
w("- % of GDP: WDI GDP everywhere except section 9 and the IMF 3.3% net FDI quote (F1).")
w("- 2025 FDI: marked preliminary on every UNCTAD flow and stock chart (`preliminary_x: [2025]`) and in the rank-table labels and text (G1.4 met).\n")
w("## 5. Full table, one row per chart\n")
w("Checks = rows in my result files that name the chart. Cite = source entries matching the manifest. The row-level table (every number, with shown value, re-derived value, raw file, result and note) is in section 7 and in `reviews/wave5/scratch/r4_v_full_table.csv`.\n")
w("| Chart | Checks | Match | Cite | Headline rank | Main raw file | Result | Note |")
w("|---|---|---|---|---|---|---|---|")
for _, r in P.iterrows():
    w(f"| {r.chart} | {r.checks} | {r.match} | {r.cite} | {r.headline} | {r.raw} | {r.result} | {r.note} |")
w("\n## 6. Page text and takeaways\n")
w("Rows without a chart id cover page text, takeaways and section-level facts: " + ", ".join(f"{k} {v}" for k, v in pages.items()) + ". Every number in `content/*.md` and `analysis/*/takeaways.md` that is not a chart value was checked against its raw file or quoted passage, with the page or paragraph recorded in the row's note.\n")
w("## 7. Row-level table (all numbers)\n")
w("<details><summary>Show all rows (where, item, shown, re-derived, raw file, result)</summary>\n")
w("| Where | Item | Shown | Re-derived | Raw file | Result |")
w("|---|---|---|---|---|---|")
clean = lambda s, n: str(s).replace("|", "/").replace("\n", " ")[:n]
for _, r in num.iterrows():
    w(f"| {clean(r['where'], 45)} | {clean(r['item'], 70)} | {clean(r['shown'], 30)} | {clean(r['derived'], 30)} | {clean(r['raw'], 55)} | {r['final']} |")
w("\n</details>\n")
open("reviews/verify-report.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
print("N", N, "match", nm, "mismatch", nmis, "untraceable", nun, "| report bytes", os.path.getsize("reviews/verify-report.md"))
print(sec_tot.to_string())
print("charts with no rows:", list(P[P.checks == 0].chart))
