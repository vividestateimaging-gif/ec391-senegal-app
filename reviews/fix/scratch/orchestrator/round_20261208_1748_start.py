"""Orchestrator round Dec 8 17:48: process inbox/s7-restore-approved.md.

Adds DECISIONS.md rows R1 to R3, a SOURCES.md exception note, three tasks
(F-20261208-1 s7, F-20261208-2 app, DEPLOY-1208), puts DEPLOY-1208 in T6.3's
depends_on and marks F-20261208-1 running.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]

# DECISIONS.md
dec = ROOT / "DECISIONS.md"
txt = dec.read_text(encoding="utf-8")
if "## Three section 7 facts restored" not in txt:
    txt = txt.rstrip("\n") + "\n\n" + """## Three section 7 facts restored (Cayden, Tue Dec 8, 5:19pm ET)

Context: `inbox/processed/s7-restore-approved.md`. An exception to G3.13 and C3 for these three facts only. Everything else C3 cut stays cut.

| # | Decision | What agents do |
|---|---|---|
| R1 | **Restore three s7 facts.** (1) AfCFTA: Senegal ratified it on 12 March 2019 and does not yet trade under AfCFTA preferences, because its tariff schedule is not yet in national law. Source it first from an approved organization (IMF SIP/2025/071, IMF Country Report 25/111, or a World Bank or WTO document). If one supports it, no disclaimer. Otherwise the AU and AfCFTA Secretariat, with the disclaimer. "Only Ghana and Nigeria of the 15 trade under AfCFTA so far" may come back if it fits in one sentence. (2) AGOA extended to 31 Dec 2028 by Public Law 119-103 (signed 2 Sept 2026), citing the public law (Congress or govinfo), with the disclaimer. (3) Law 2017-07's 3% tax on zone firms' sales inside Senegal and losing approval for missing the export threshold, citing the Journal officiel via FAOLEX, with the disclaimer, and its s7-sez-regime row back | F-20261208-1 |
| R2 | **Leave out:** the ECOWAS chair, the USTR poultry quote (the ban stays, sourced to the WTO), the AfCFTA zone-goods rule, the ECOWAS exit-goods statement, the July 2026 bilateral-deals warning, and the AfCFTA stage column | None |
| R3 | **Disclaimer.** Inline right after each restored fact, always the same words: "(official text, outside the course's approved source list)". The same line in the note of every chart that uses them. The validator and chart schema allow these hosts again for these rows only, and every number in every chart still comes from an approved source. Methods "About our sources" gains one or two plain sentences: three facts in section 7 (AfCFTA status, AGOA's end date, the zone tax) are dates and legal terms from official texts not on the approved list, labeled where they appear, and no number or chart value depends on them | F-20261208-1 (s7, validator, schema), F-20261208-2 (Methods), DEPLOY-1208 |
"""
    dec.write_text(txt, encoding="utf-8")

# SOURCES.md
src = ROOT / "SOURCES.md"
s = src.read_text(encoding="utf-8")
marker = "## Not used (dropped at Gate 1)"
note = """### Exception (Cayden, Tue Dec 8, 5:19pm ET, DECISIONS.md R1 to R3)

Three section 7 facts come back from official texts, each labeled "(official text, outside the course's approved source list)" where it appears: Senegal's AfCFTA status (AU and AfCFTA Secretariat, only if no IMF, World Bank or WTO document supports it), AGOA's end date of 31 Dec 2028 (Public Law 119-103, on congress.gov or govinfo.gov), and Law 2017-07's zone tax and approval withdrawal (Journal officiel via FAOLEX). Dates and legal terms only. No number or chart value depends on them. Every other row above stays as its fallback.

"""
if "### Exception (Cayden, Tue Dec 8" not in s:
    s = s.replace(marker, note + marker, 1)
    src.write_text(s, encoding="utf-8")

# queue.json
qp = ROOT / "queue" / "queue.json"
q = json.loads(qp.read_text(encoding="utf-8"))
tasks = q["tasks"]
ids = {t["id"] for t in tasks}

COMMON = ("Plain words: short sentences, no em dashes or semicolons, no internal ids (G1.x, C3, R1, F-..., T6.x, E12) "
          "and no file paths in reader-facing text. Run Python with .venv/bin/python (relative path). Keep each Bash call "
          "to one simple command (no &&, ;, heredocs, shell variables or brace expansion), put multi-step logic in a script "
          "under reviews/fix/scratch/<task id>/. ")

new = [
    {
        "id": "F-20261208-1",
        "title": "s7: restore AfCFTA status, AGOA end date and the zone tax with the official-text disclaimer (Cayden Dec 8 5:19pm)",
        "wave": "fix", "kind": "agent", "agent": "section-analyst", "model": "opus",
        "depends_on": [], "not_before": None,
        "workflow_ref": "inbox/processed/s7-restore-approved.md; DECISIONS.md R1 to R3; reviews/fix/F-20261129-12.md (what was cut and how)",
        "done_when": "(a) 7.2 (and 7.3 where it fits) says Senegal ratified the AfCFTA on 12 March 2019 and does not yet trade under AfCFTA preferences because its tariff schedule is not yet in national law, sourced to an approved IMF, World Bank or WTO document if one supports it (then no disclaimer), otherwise to the AU and AfCFTA Secretariat files already in data/raw with the disclaimer. The progress file says plainly whether the IMF papers covered it, with page and quote. (b) 7.2 says AGOA runs to 31 Dec 2028 under Public Law 119-103 (signed 2 Sept 2026), citing the public law on congress.gov or govinfo.gov, with the disclaimer. (c) 7.6 has Law 2017-07's 3% tax on zone firms' sales inside Senegal and the approval withdrawal for missing the export threshold, citing FAOLEX, with the disclaimer, and the s7-sez-regime row is back. (d) Every restored fact is followed inline by exactly '(official text, outside the course's approved source list)', and every chart using one carries that line in its note. Nothing in the DECISIONS.md R2 leave-out list comes back. (e) The validator (scripts/validate_charts.py) and charts/SCHEMA.md no longer approve the six official-text hosts in general. They allow congress.gov, govinfo.gov, au.int, au-afcfta.org and faolex.fao.org only on sources explicitly marked as official text (for example a source field outside_approved_list: true) and only when the chart note carries the disclaimer line. A chart with an unmarked official-text source, or a marked one without the disclaimer, fails. Stale comments in validate_charts.py (about lines 28 and 36) fixed. (f) No number or chart value depends on an official text: diff_numbers style check shows the only new number tokens are the three facts' dates and the 3%, each traced to a saved raw file with a MANIFEST row. analysis/s7/run_all.py byte-identical twice, s7 check_numbers.py and test_g19_modes.py (updated for the new mode) pass, check_content, check_cited_numbers and find_internal_ids clean for s7, python3 scripts/validate_charts.py passes. The 'Official texts we did not use' footnote and SOURCES-facing page text say which three facts are back.",
        "status": "running", "attempts": 1,
        "notes": ("Added Dec 8 17:48 from Cayden's 5:19pm note inbox/processed/s7-restore-approved.md (read it in full). Run before T6.3. "
                  "The cut items and how F-20261129-12 cut them (G19_STATUS final, official() drops items, write_chart() stops on official-text hosts, "
                  "test_g19_modes.py) are in reviews/fix/F-20261129-12.md. The raw files should still be in data/raw/afcfta_secretariat, data/raw/african_union, "
                  "data/raw/us_gov_agoa and data/raw/sez_official. If the public law file is not saved, save it from congress.gov or govinfo.gov with a MANIFEST row. "
                  "For the IMF check: search data/raw/imf and data/raw/imf_country_reports first. If SIP/2025/071 or Country Report 25/111 is not saved, download it "
                  "from imf.org (approved, no login), add a MANIFEST row, and quote the page. Only call AfCFTA status approved-sourced if the IMF, World Bank or WTO text "
                  "itself says Senegal is not yet trading under it (or equivalent). Do not touch app/ (F-20261208-2 updates the Methods note and the app host lists "
                  "from your progress file, so end it with a short 'For the Methods note' section: which facts came back, the exact source of each, and whether the "
                  "IMF covered AfCFTA). Do not touch other sections. Do not edit data/clean/policy_case_facts.csv by hand. Never run write_manifest.py, edit MANIFEST rows directly. "
                  + COMMON +
                  "After editing, run analysis/s7/run_all.py twice (byte-identical), analysis/s7/check_numbers.py, analysis/s7/test_g19_modes.py, scripts/check_content.py, "
                  "scripts/check_cited_numbers.py, scripts/find_internal_ids.py and python3 scripts/validate_charts.py, and report each in the progress file. "
                  "Keep a progress file at reviews/fix/F-20261208-1.md. If it already exists, resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261208-1.md."),
    },
    {
        "id": "F-20261208-2",
        "title": "Methods: 'About our sources' gains the three labeled s7 facts, app host lists match the new validator",
        "wave": "fix", "kind": "agent", "agent": "app-builder", "model": "opus",
        "depends_on": ["F-20261208-1"], "not_before": None,
        "workflow_ref": "inbox/processed/s7-restore-approved.md DISCLAIMER; DECISIONS.md R3; reviews/fix/F-20261208-1.md 'For the Methods note'",
        "done_when": "The Methods 'About our sources' note (app/src/pages/MethodsPage.tsx, #about-our-sources) adds one or two plain sentences: three facts in section 7 (AfCFTA status, AGOA's end date, the zone tax) are dates and legal terms from official texts not on the approved list, labeled where they appear, and no number or chart value depends on them. Its six items stay true to what F-20261208-1 actually did (if the IMF covered AfCFTA, say so and count only the facts that still rest on official texts). app/src/pages/methods/manifest.ts host lists mirror the new scripts/validate_charts.py and SOURCES.md (the official-text hosts are 'not cleared, used only for labeled facts' where used). The render test's ABOUT_ITEMS and NOT_CLEARED_GROUPS checks updated. The restored s7 sentences and the chart-note disclaimer show on the s7 page. npm run build passes, test:render passes, validator passes, no em dashes or semicolons in the changed text. app/README.md's stale validator line fixed",
        "status": "todo", "attempts": 0,
        "notes": ("Added Dec 8 17:48. Runs right after F-20261208-1 in the same round (Cayden asked for the whole restore in one round). "
                  "Read reviews/fix/F-20261208-1.md first, then reviews/fix/F-20261129-13.md (what the About note says now and which render checks pin it). "
                  "Edit only app/ and reviews/. Do not deploy (the orchestrator does DEPLOY-1208). " + COMMON +
                  "Keep a progress file at reviews/fix/F-20261208-2.md. If it already exists, resume from it. Log candidate AI-CHECKS in reviews/ai-checks/F-20261208-2.md."),
    },
    {
        "id": "DEPLOY-1208",
        "title": "Redeploy the live site after the s7 restore",
        "wave": "6", "kind": "main", "agent": "main", "model": "opus",
        "depends_on": ["F-20261208-1", "F-20261208-2"], "not_before": None,
        "workflow_ref": "inbox/processed/s7-restore-approved.md ('run this before T6.3, in one round')",
        "done_when": "vercel deploy --prod --yes succeeded from the repo root, https://ec391-senegal-app.vercel.app answers, the live bundle matches the local build, and the live s7 data has the restored disclaimer line and Methods has the new About sentences",
        "status": "todo", "attempts": 0,
        "notes": "Added Dec 8 17:48. If the Vercel CLI asks for a login, set needs_human and tell Cayden.",
    },
]

pos = next(i for i, t in enumerate(tasks) if t["id"] == "T6.3")
for t in reversed(new):
    if t["id"] not in ids:
        tasks.insert(pos, t)

for t in tasks:
    if t["id"] == "T6.3":
        for d in ("F-20261208-1", "F-20261208-2", "DEPLOY-1208"):
            if d not in t["depends_on"]:
                t["depends_on"].append(d)
        hold = t["notes"].split("DEC 8 2:17pm", 1)
        if t["notes"].startswith("HOLD (Dec 8 17:08)"):
            t["notes"] = ("Dec 8 17:48: the HOLD is now a dependency. T6.3 waits for F-20261208-1, F-20261208-2 and DEPLOY-1208 "
                          "(Cayden's s7 restore, 'run this before T6.3'). DEC 8 2:17pm" + hold[1])

qp.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("ok")
