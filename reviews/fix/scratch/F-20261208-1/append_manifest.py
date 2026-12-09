"""Append the MANIFEST rows for the four raw files saved by this task (direct edit, not write_manifest.py).

Usage: .venv/bin/python reviews/fix/scratch/F-20261208-1/append_manifest.py
Idempotent: a file that already has a row is skipped. Sizes and sha256 are computed here from the saved files, and
the row stops if a file is missing. Line ending "\n" like the rest of the file.
"""
import csv
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
MAN = ROOT / "data" / "MANIFEST.csv"
TASK = "F-20261208-1"
DATE = "2026-12-08"

ROWS = [
    ("data/raw/us_public_law_119_103/PLAW-119publ103.pdf",
     "US Congress, Public Law 119-103 (Continuing Appropriations and Extensions Act, 2027), via GovInfo. Official "
     "text, outside the course's approved source list",
     "https://www.govinfo.gov/content/pkg/PLAW-119publ103/pdf/PLAW-119publ103.pdf", "24",
     "Saved untouched with curl (HTTP 200, application/pdf), no login. Every page is headed PUBLIC LAW 119-103, "
     "SEPT. 2, 2026 (140 Stat. 987 to 1010). Sec. 2008, Extension of African Growth and Opportunity Act (PDF p.15, "
     "140 Stat. 1001), amends Trade Act sec. 506B and AGOA sec. 112(g) by striking 2026 and inserting 2028, and runs "
     "the regional apparel program until December 31, 2028. PDF p.24: Approved September 2, 2026. Backs AGOA's end "
     "date and the law's signing date in section 7, labeled there as official text. No chart value depends on it. "
     "Read by analysis/s7/official_facts.py. rows=24 pages."),
    ("data/raw/imf_waemu_afcfta/imf_sip_2025_071_elibrary_fulltext.html",
     "IMF Selected Issues Paper SIP/2025/071, Unleashing the Benefits of Intra-African Trade Integration for the "
     "WAEMU (June 2025), IMF eLibrary full text",
     "https://www.elibrary.imf.org/view/journals/018/2025/071/article-A001-en.xml", "1",
     "Saved untouched with curl (HTTP 200, text/html), no login. The full PDF could not be saved by script: the "
     "eLibrary PDF link answers with an automated-access check and imf.org media links answer HTTP 403, so quotes are "
     "located by paragraph. Para 13: all WAEMU members are parties to the AfCFTA. Para 14 and footnote 10: all ECOWAS "
     "(and hence WAEMU) countries submitted tariff offers, as a bloc. Para 15: AfCFTA implementation remains work in "
     "progress in WAEMU members, some countries have put their tariff offers into domestic legislation and a select "
     "group traded under a pilot from October 2022, with no country named. Para 24: implement AfCFTA agreements in "
     "domestic law to the extent that this has not yet been done. It gives no ratification dates and does not say "
     "whether Senegal trades under the AfCFTA, so section 7 cites the African Union and the AfCFTA Secretariat for "
     "those, labeled as official text, and cites this paper for its general point only. Mostly page navigation by "
     "size. rows=1 page."),
    ("data/raw/imf_waemu_afcfta/imf_cr_25_111_trade_chapter_elibrary_fulltext.html",
     "IMF Country Report 25/111, West African Economic and Monetary Union: Selected Issues (2025), chapter 2 "
     "(Unleashing the Benefits of Intra-African Trade Integration for the WAEMU), IMF eLibrary full text",
     "https://www.elibrary.imf.org/view/journals/002/2025/111/article-A002-en.xml", "1",
     "Saved untouched with curl (HTTP 200, text/html), no login. The same text, word for word, as Selected Issues "
     "Paper SIP/2025/071 (paragraphs 13 to 15 and 24, footnotes 10 and 11 checked). Chapter 1 of the report is on "
     "revenue mobilization and chapter 3 on food security. Saved to show that neither IMF paper covers Senegal's "
     "AfCFTA ratification date or trading status. rows=1 page."),
    ("data/raw/imf_waemu_afcfta/imf_sip_2025_071_preview_printed_pp5-6.pdf",
     "IMF Selected Issues Paper SIP/2025/071 (June 2025), IMF eLibrary PDF preview",
     "https://www.elibrary.imf.org/previewpdf/view/journals/018/2025/071/article-A001-en.xml", "2",
     "Saved untouched with curl (HTTP 200, application/pdf), no login. The eLibrary's 2-page preview of the paper: "
     "printed pages 5 and 6 of the WAEMU Selected Issues (the chapter's introduction and the start of section B). "
     "Kept to show where the chapter sits in the report. The full PDF could not be saved by script. rows=2 pages."),
]


def main():
    text = MAN.read_text(encoding="utf-8")
    if not text.endswith("\n"):
        sys.exit("MANIFEST.csv does not end with a newline, stop")
    have = {r["file"] for r in csv.DictReader(text.splitlines())}
    header = text.splitlines()[0].split(",")
    if header != ["file", "source", "url", "retrieved", "rows", "notes", "task"]:
        sys.exit(f"unexpected header {header}")
    new = []
    for path, source, url, rows, notes in ROWS:
        p = ROOT / path
        if path in have:
            print("skip (row exists):", path)
            continue
        if not p.exists():
            sys.exit(f"missing file {path}")
        data = p.read_bytes()
        notes = f"{notes} {len(data)} bytes. sha256 {hashlib.sha256(data).hexdigest()}"
        new.append([path, source, url, DATE, rows, notes, TASK])
    with open(MAN, "a", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        for r in new:
            w.writerow(r)
            print("added:", r[0])
    print(f"{len(new)} row(s) added")


if __name__ == "__main__":
    main()
