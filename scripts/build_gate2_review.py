"""Build reviews/gate2-review.md, the Gate 2 review sheet for Cayden.

Usage: python3 scripts/build_gate2_review.py

Part 1 (the decisions) is written below by hand. Parts 2 and 3 are copied word for word
from the files, so nothing is paraphrased and nothing is missed:
  - Part 2: each rubric row's headline answer from analysis/<section>/takeaways.md
  - Part 3: every candidate in reviews/ai-checks/*.md (a "### [date] title" block)
Re-run it after new takeaways or candidates appear. It overwrites the sheet, so write
your answers in a copy (see "How to use this sheet").
Standard library only.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "reviews" / "gate2-review.md"

# Section order on the site, with each section's takeaways file.
SECTIONS = [
    ("Section 1: Country profile", "analysis/s1/takeaways.md"),
    ("Section 2: Macro, business climate, governance", "analysis/s2/takeaways.md"),
    ("Section 3: Openness and trade patterns", "analysis/s3/takeaways.md"),
    ("Gravity (on the section 3 page)", "analysis/gravity/takeaways.md"),
    ("Section 4: Comparative advantage", "analysis/s4/takeaways.md"),
    ("Section 5: Global value chains", "analysis/s5/takeaways.md"),
    ("Section 6: FDI", "analysis/s6/takeaways.md"),
    ("Section 7: Trade policy", "analysis/s7/takeaways.md"),
    ("Section 9: Case study", "analysis/s9/takeaways.md"),
]

# Candidate files in the order Cayden reads them: newest wave first, then Wave 1 and setup.
WAVE_ORDER = ["T3.", "G2", "T2.", "D-ANSD", "S", "T1."]

CHECKLIST_ROW = re.compile(r"^\|\s*([0-9X][0-9.]*)\s*\|[^|]*\|[^|]*\|\s*(.*?)\s*\|\s*$")

ROW_TABLE = re.compile(r"^\|\s*([0-9X][0-9.]*)\s+([^|]+?)\s*\|(.*)\|\s*([^|]*)\|\s*$")
ROW_HEADING = re.compile(r"^##\s+([0-9X][0-9.]*)\s+(.+?)\s*$")
BOLD = re.compile(r"\*\*(.+?)\*\*")
CANDIDATE = re.compile(r"^###\s+\[(\d{4}-\d{2}-\d{2})\]\s+(.+?)\s*$")
NOT_AN_ERROR = re.compile(r"^#{2,3} .*not an error", re.I | re.M)
FIELD = re.compile(r"^- \*\*(.+?):\*\*\s*(.*)$")
SHOW_FIELDS = ["Section", "What the AI said or produced", "What was actually true", "How we caught it", "Fix"]

# Where a candidate's fix has changed since it was written (checked by the orchestrator).
STATUS_ON = "Nov 9"
STATUS_NOTES = {
    "T1.10-1": "Fixed. `scripts/validate_charts.py` line 82 now requires a YYYY-MM-DD string "
               "(`isinstance(r, str) and re.fullmatch(...)`), and has since the first commit on the Mac (Nov 8).",
    "S4-2": "Still open. None of the six `gvc_*` clean files has its own row in `data/MANIFEST.csv`. See decision D16.",
    "D-ANSD-1": "Still open. `data/clean/t18_case_study_quick_metrics.csv` still says \"thousand tonnes\". "
                "No chart uses that row, and section 9 reads the values as tonnes in its own code. See decision D16.",
    "T2.9-3": "Same issue as D-ANSD-1, still open. See decision D16.",
    "T2.9-4": "Done at the Wave 2 merge: the s4-fuel-share note now says \"made from imported crude\" "
              "(item 3 in `reviews/wave2-report.md`).",
    "T2.9-5": "Done at the Wave 2 merge, in both places the claim appeared (item 4 in `reviews/wave2-report.md`, "
              "and candidate T2.10-3).",
    "T2.4-5": "Still open. The gravity entry in `config/class_links.json` still says \"We test French-speaking "
              "partners\", and the From-class box on the section 3 page would show it. Added to T4.1's queue notes.",
    "T3.1-1": "Still open. See decision D9.",
    "T3.1-2": "Still open. See decision D17.",
    "T3.1-5": "Fixed in the 12:24 restart of round 4. T3.3 reworded the s9-debt note and takeaway, "
              "`analysis/s9/takeaways.md` and `content/s9.md`: the Court of Auditors' report (99.7%) and the audit "
              "firm's reconciliation (111.0%) are now two separate steps, and `analysis/s9/check_numbers.py` fails if "
              "\"the 2025 audit\" comes back. The section 1 page now cites s1-timeline-events for 99.7%.",
    "T3.2-1": "Fixed on the page. The chart and the takeaway still lack the scope. See decision D17 (d).",
    "T3.3-1": "Queued for T3.4, which writes the section 3 page.",
}

DECISIONS = """\
## Part 1. Decisions only you can make (about 20 minutes)

Each item says what is open, what we recommend and why. Write your answer after **Your call:**. Items 1 to 5 are about the case study, which carries most of the 20% case study criterion.

**D1. Confirm the 2016 gas find (section 9).** Round 3 queued a fix to stop naming the GTA field for the 2016 gas find, because the IMF page it cited (Country Report 19/28, page 5) does not name it. The Wave 2 merge searched the whole report and found that page 8, paragraph 8 does: "large gas reserves were found in the Greater Tortue deposit, notably in the Grand Tortue/Ahmeyim (GTA) and Terranga fields in 2016." So the fact was kept and its quote moved to page 8, where the script checks it. This departed from the queued instruction.
We recommend: confirm. Candidate T2.10-1 in Part 3 records it.
**Your call:**

**D2. The GDP basis of the section 9 ratios (G1.3).** G1.3 says every "% of GDP" uses World Bank WDI GDP. Section 9's debt and current account ratios use the IMF's, the World Bank's or BCEAO's own GDP instead, footnoted on every chart, because no approved file gives Senegal's 2024 and 2025 debt stock or current account in a currency to divide by WDI GDP.
We recommend: approve the footnoted exception. The other choice is a data task to find those levels.
**Your call:**

**D3. "Oil output is already at capacity" (section 9, what to watch).** The World Bank's April 2026 Macro Poverty Outlook says oil output is "already at capacity" and "eases from its 2025 peak". ANSD's crude tonnes for January to September 2026 are 13.1% above the same months of 2025. The page reports both.
We recommend: keep both, side by side, since the forecast was published before most of the 2026 months were in. The other choice is to drop the quote.
**Your call:**

**D4. "About 18 months" in G1.1.** The computed count of production months is 19 in the annual data (June 2024 to December 2025) and 28 in ANSD's monthly data (to September 2026). The site uses the computed counts.
We recommend: update G1.1's wording to match. Nothing on the site changes.
**Your call:**

**D5. The case study verdict.** "No Dutch disease is visible after 19 months of oil. The live risk is fiscal: debt 127.7% of GDP in 2025, 181 of 190 worldwide (1 = lowest)." Do you believe it, and is it the argument you want to make to Ramondo?
**Your call:**

**D6. Which version of three late-2025 ANSD totals.** ANSD posted three late-2025 monthly totals twice. We use the June 2026 re-posting, which matches ANSD's own year-to-date total and UN Comtrade. The oil and gas lines are the same in both versions.
We recommend: keep the June 2026 version.
**Your call:**

**D7. The FDI rank rule (section 6).** FDI ranks leave out economies under 1 million people and 24 financial centres named by UNCTAD (the UK stays in), with the all-economy ranks shown alongside. In 2024 that gives 8 of 144 under the rule and 20 of 192 for all economies.
We recommend: approve, because tax-haven flows swamp small-country FDI ratios and both ranks are shown.
**Your call:**

**D8. Why foreign firms invest (section 6).** The split of 2024 inflows into "resource-seeking" and "market-seeking" is our own grouping of BCEAO's sector names.
We recommend: approve, with the grouping stated on the page.
**Your call:**

**D9. How strictly to read G1.10 (section 1).** G1.10 says the profile names the president "and nothing more" about elections. The facts table (s1-facts-table) and the section 1 takeaway also say how the president is elected (direct vote, five-year term, two terms at most, the 2016 referendum). The facts table adds "elected in 2024", and both section 1 timelines (s1-timeline-events, s1-income-timeline) give the 24 March 2024 election. Each of them then says it gives no other election details, which contradicts itself (candidate T3.1-1). The page text (`content/s1.md`) follows G1.10 strictly. The looser wording is ready to paste in `reviews/wave3/T3.1.md`.
We recommend: keep G1.10 strict and ask the section 1 analyst to cut the election rules and the election date from those three charts, so they match the page. Or loosen G1.10 to allow the rules for electing a president and the 2024 election date, which come from World Bank, WTO or BCEAO documents, not from news. Either way, the "no other election details" lines go.
**Your call:**

**D10. The "top quarter" count (section 2).** Section 2 says Senegal is in the top quarter of Sub-Saharan Africa on 9 of 12 index measures. It counts a rank as top quarter when (rank minus 1) / (N minus 1) is 0.25 or less, so 7 of 27 counts. Counting rank / N of 0.25 or less, as most readers would, gives 7 of 12 (an orchestrator recount in round 2, not yet in a chart).
The page (`content/s2.md`, section 2.7) leads with the ranks themselves and states the current rule in plain words. The swap wording for either choice is in `reviews/wave3/T3.1.md`.
We recommend: use rank / N, say the rule on the page, and have the section 2 analyst recompute the count.
**Your call:**

**D11. Internal ids in chart text.** 34 chart files, in every section, show our internal ids (for example "G1.8" or "T1.2") to readers: 33 in their notes, and 3 section 5 charts in the takeaway line under the chart. Readers can't decode them. `python3 scripts/find_internal_ids.py` lists them (gravity 6, section 1: 4, 2: 2, 3: 3, 4: 8, 5: 8, 7: 1, 9: 2). The Wave 2 report named only sections 1, 2 and 7. The page text written in Wave 3 was asked to use plain words instead.
We recommend: plain words in the charts too, as one small fix task per section after Gate 2.
**Your call:**

**D12. The gravity headline (section 3).** Her Problem Set 1 template is OLS: distance elasticity -1.17 and GDP elasticity 0.82 (R squared 0.45, 193 partners). PPML keeps the zero-trade partners and gives a distance elasticity of -0.61 (p = 0.06).
We recommend: OLS as the headline because it is her template, with PPML as the robustness check.
**Your call:**

**D13. Wigs in the top five RCA products (section 4).** Wigs and hair articles (HS 67) are in Senegal's top five RCA list but are a 1.2% niche of exports.
We recommend: keep them, since that is her Problem Set 1 method, and say on the page why a small product can have a high RCA. The other choice is a minimum export share filter.
**Your call:**

**D14. Fix the "17 partners" in G1.8.** G1.8 says 17 partners lack capital coordinates (under 1% of trade). The gravity analyst found it is 14 (0.15% of trade), because Hong Kong, Israel and Macao do have coordinates.
We recommend: correct G1.8 to 14. No chart changes.
**Your call:**

**D15. Mali's trade data (section 3).** Mali's BACI figures look unreliable in 2003 and 2024 (for example, a 2003 "95.3% manufactures" that is an artefact). Section 3 keeps Mali as a peer with a caveat on those charts.
We recommend: keep Mali with the caveat.
**Your call:**

**D16. Two small data fixes before the Wave 5 checks.** (a) None of the six `data/clean/gvc_*` files has its own row in `data/MANIFEST.csv` (candidate S4-2). Their raw files are listed and section 5's chart sources point at the raw rows, but the step from clean file to raw file is not written down, and the Wave 5 number checker will look for it. (b) `data/clean/t18_case_study_quick_metrics.csv` labels crude exports "thousand tonnes" when the values are tonnes (candidates D-ANSD-1 and T2.9-3). No chart uses that row.
We recommend: yes to both, as one short data-puller fix task.
**Your call:**

**D17. Four small things the page writers found (sections 1, 2 and 7).** (a) Section 2 says Senegal's best regional WGI rank is Government Effectiveness (6 of 48), but Control of Corruption ties at 6 of 48. The script keeps the first of two tied items without saying so (candidate T3.1-2, `analysis/s2/governance.py` line 62). The page already names both. (b) The section 1 and 2 pages mention three lectures that `config/class_links.json` files under other sections: Fort (Oct 22, filed under section 5) on the section 1 page, and Costa Rica and Intel (Oct 29, filed under section 6) on the section 2 page. The sentences to delete, if you want them gone, are under "Checked, left as is" in `reviews/wave3/T3.1.md`. (c) The s7-bloc-members chart shows Guinea-Bissau's suspension from ECOWAS decision-making, marked pending clearance as G1.9 allows. The section 7 page leaves it out, because `SOURCES.md` says to leave the suspensions out until the ECOWAS texts are cleared. The sentence to add if Ramondo clears them is ready in `reviews/wave3/T3.2.md`. (d) "Only Ghana and Nigeria trade under the AfCFTA so far" (the s7-bloc-members takeaway and row 7.3 of the section 7 takeaways) is true only of the 15 West African countries in that chart. The page now says so (candidate T3.2-1).
We recommend: (a) yes, as one small fix to the section 2 script (name every tied dimension, and check the other "best" and "worst" picks), together with the D11 fixes. (b) keep them, since each answers that page's question. (c) keep the page as it is until Ramondo answers. (d) yes, add "of these 15" in the section 7 script with the D11 fixes, so no other page can lift the sentence without its scope.
**Your call:**

**D18. Anything else.** Write any other flag here (a takeaway you don't believe, a page you want changed). Each becomes a fix task.
**Your call:**

### Waiting on Ramondo (nothing for you to decide)
- G1.6 poverty line: both lines are shown.
- G1.8 CEPII distances: the gravity charts use World Bank capital coordinates.
- G1.9 official texts: 11 section 7 facts carry "(pending clearance)". If she has replied, paste her reply into `inbox/ramondo-reply.md`.
"""

HEADER = """\
# Gate 2 review sheet (for Fri Nov 13, about 1 hour)

Built {built} by `scripts/build_gate2_review.py` for queue task G2-REVIEW. Background: `reviews/wave2-report.md`.

Wave 2 answered every rubric question from 1.1 to 9.2 with our own charts (142 chart files, all passing the validator). Gate 2 is where you read those answers as a reader would and decide the open calls. Nothing waits on you before then. The queue keeps writing pages in the meantime and has written each open call so it is easy to change. Pages drafted so far: `content/s1.md`, `s2.md`, `s7.md` and `s9.md` (Wave 3), plus the section 3 and 4 drafts. Each writer's progress file in `reviews/wave3/` lists every sentence that depends on a call below, with the wording to swap in.

## How to use this sheet

1. **Part 1, the decisions (about 20 minutes).** {n_decisions} calls, each with our recommendation. Write your answer after "Your call:".
2. **Part 2, every takeaway (about 20 minutes).** One headline answer per rubric row, copied word for word from the section's takeaways file. For each: do you understand it, do you believe it, and does it answer her question? Write a note only where the answer is no. The full detail is in the file named under each section.
3. **Part 3, every AI-check candidate (about 20 minutes).** {n_candidates} candidates, each a time an AI output was wrong and how we caught it. For each: keep it for `AI-CHECKS.md` (yes or no) and write "Our take" in your own words (one or two sentences on why it happened and what it teaches about using AI for data work). The rubric row G6 "analyze AI output critically" stays open until `AI-CHECKS.md` has entries, and only your words can go in "Our take".
4. **Hand it back.** Save your filled-in copy as `inbox/gate2-notes.md` (or paste only your answers there) and restart the queue. The next round turns each kept candidate into an `AI-CHECKS.md` entry with your words as "Our take", and each flag into a fix task. Re-running the script overwrites this file, so write in the copy.

"""


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def join_names(names):
    """'A', 'A and B', 'A, B and C'."""
    if len(names) < 2:
        return "".join(names)
    return ", ".join(names[:-1]) + " and " + names[-1]


def headline_from_cell(cell):
    m = BOLD.search(cell)
    if m:
        return m.group(1).strip()
    text = cell.strip()
    return text.split(" Detail:")[0].strip()


def checklist_where():
    """{row id: the "Where" column of RUBRIC-CHECKLIST.md}."""
    where = {}
    for line in read("RUBRIC-CHECKLIST.md").splitlines():
        m = CHECKLIST_ROW.match(line)
        if m:
            where[m.group(1)] = m.group(2)
    return where


def takeaway_rows(rel, where):
    """[(row id, row title, headline, charts)] from a takeaways file, in file order.

    Table rows (sections 1 to 7) carry their own chart list. Heading rows (gravity, 9)
    don't always name their charts inline, so they take the checklist's "Where" column.
    """
    lines = read(rel).splitlines()
    rows = []
    for i, line in enumerate(lines):
        m = ROW_TABLE.match(line)
        if m and not m.group(1).startswith("-"):
            row_id, title, answer, charts = m.groups()
            rows.append((row_id, title.strip(), headline_from_cell(answer), charts.strip()))
            continue
        m = ROW_HEADING.match(line)
        if m:
            row_id, title = m.groups()
            body = []
            for nxt in lines[i + 1:]:
                if nxt.startswith("## "):
                    break
                body.append(nxt)
            rows.append((row_id, title.strip(), headline_from_block(body), where.get(row_id, "")))
    return rows


def headline_from_block(body):
    """The bold opening sentence if there is one, else the first paragraph (plus its list if it ends with a colon)."""
    paras, cur = [], []
    for line in body + [""]:
        if line.strip():
            cur.append(line.strip())
        elif cur:
            paras.append(cur)
            cur = []
    if not paras:
        return ""
    first = " ".join(paras[0])
    m = BOLD.match(first)
    if m:
        return m.group(1).strip()
    if first.endswith(":") and len(paras) > 1:
        return first + "\n" + "\n".join(paras[1])
    return first


def candidates(path):
    """[(date, title, {field: text})] for every "### [date] title" block in a candidate file."""
    out, cur = [], None
    field = None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = CANDIDATE.match(line)
        if m:
            cur = (m.group(1), m.group(2), {})
            out.append(cur)
            field = None
            continue
        if line.startswith("### ") or line.startswith("## "):
            cur, field = None, None
            continue
        if cur is None:
            continue
        f = FIELD.match(line)
        if f:
            field = f.group(1).strip()
            cur[2][field] = f.group(2).strip()
        elif field and line.strip() and not line.startswith("- **"):
            cur[2][field] += " " + line.strip()
    return out


def candidate_files():
    files = [p for p in (ROOT / "reviews" / "ai-checks").glob("*.md")]

    def key(p):
        name = p.stem
        wave = next((i for i, w in enumerate(WAVE_ORDER) if name.startswith(w)), len(WAVE_ORDER))
        nums = [int(n) for n in re.findall(r"\d+", name)]
        return (wave, nums, name)

    return sorted(files, key=key)


def build(built):
    parts = []
    n_decisions = len(re.findall(r"^\*\*D\d+\.", DECISIONS, re.M))
    files = candidate_files()
    all_cands = [(p, c) for p in files for c in candidates(p)]
    parts.append(HEADER.format(built=built, n_decisions=n_decisions, n_candidates=len(all_cands)))
    # Blank lines so each recommendation and answer line renders as its own paragraph.
    parts.append(DECISIONS.replace("\nWe recommend:", "\n\nWe recommend:").replace("\n**Your call:**", "\n\n**Your call:**"))

    parts.append("\n## Part 2. Every takeaway, row by row\n")
    parts.append("Each line is the headline answer copied from the takeaways file, with the charts behind it. "
                 "Ranks always say \"of N\" and give the direction. Write a note only where you don't understand it, "
                 "don't believe it, or it doesn't answer her question.\n")
    n_rows = 0
    where = checklist_where()
    for label, rel in SECTIONS:
        rows = takeaway_rows(rel, where)
        parts.append("\n### %s\n\nFull detail: `%s`\n" % (label, rel))
        for row_id, title, headline, charts in rows:
            n_rows += 1
            parts.append("\n**%s %s**\n" % (row_id, title))
            parts.append("> " + headline.replace("\n", "\n> ") + "\n")
            if charts:
                parts.append("\nCharts: %s\n" % charts)
            parts.append("\nYour note:\n")

    parts.append("\n## Part 3. Every AI-check candidate\n")
    notes = [p.stem for p in files if NOT_AN_ERROR.search(p.read_text(encoding="utf-8"))]
    parts.append("Copied word for word from `reviews/ai-checks/`. Each one is a time an AI output (an agent's, the "
                 "orchestrator's, or a Wave 1 brief's) turned out wrong. Ids such as T2.3-1 mean the first candidate "
                 "in `reviews/ai-checks/T2.3.md`. The \"not an error, but worth recording\" notes (in %s) are not "
                 "candidates and are left out.\n" % join_names(notes))
    parts.append("\n| File | Candidates |\n|---|---|\n")
    for p in files:
        n = len(candidates(p))
        if n:
            parts.append("| `reviews/ai-checks/%s` | %d |\n" % (p.name, n))
    parts.append("| **Total** | **%d** |\n" % len(all_cands))

    for p in files:
        cands = candidates(p)
        if not cands:
            continue
        parts.append("\n### `reviews/ai-checks/%s`\n" % p.name)
        for i, (date, title, fields) in enumerate(cands, 1):
            cid = "%s-%d" % (p.stem, i)
            parts.append("\n**%s. %s** (%s)\n\n" % (cid, title, date))
            for f in SHOW_FIELDS:
                if fields.get(f):
                    parts.append("- *%s:* %s\n" % (f, fields[f]))
            if cid in STATUS_NOTES:
                parts.append("- *Status on %s (orchestrator):* %s\n" % (STATUS_ON, STATUS_NOTES[cid]))
            parts.append("- **Keep for AI-CHECKS.md (yes or no):**\n- **Our take:**\n")

    text = "".join(parts)
    used = set(re.findall(r"^\*\*([A-Z0-9.-]+-\d+)\. ", text, re.M))
    for cid in STATUS_NOTES:
        if cid not in used:
            raise SystemExit("status note for %s matches no candidate" % cid)
    return text, n_rows, len(all_cands), n_decisions


def main(argv):
    built = argv[0] if argv else "today"
    text, n_rows, n_cands, n_decisions = build(built)
    if "—" in text:
        print("note: the sheet contains an em dash copied from a source file")
    OUT.write_text(text, encoding="utf-8")
    print("wrote %s: %d decisions, %d takeaway rows, %d candidates" % (OUT.relative_to(ROOT), n_decisions, n_rows, n_cands))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
