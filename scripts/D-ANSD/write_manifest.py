"""D-ANSD: write manifest rows for every raw and clean file of this task.

Usage (from the project folder):
    .venv/bin/python -I scripts/D-ANSD/write_manifest.py data/raw/ansd scripts/D-ANSD/download_log.csv data/clean data/MANIFEST.csv data/manifest/D-ANSD.csv

Writes data/manifest/D-ANSD.csv and appends the same rows to the end of data/MANIFEST.csv.
Other rows of MANIFEST.csv are kept byte for byte: the file is edited as text lines, and only
lines whose task column is D-ANSD (from an earlier run of this script) are replaced.
"""
import csv
import hashlib
import io
import os
import sys

from pypdf import PdfReader

TASK = "D-ANSD"
FR_MONTH = ["", "January", "February", "March", "April", "May", "June", "July", "August",
            "September", "October", "November", "December"]
LISTING = "https://www.ansd.sn/Indicateur/bulletin-mensuel-des-statistiques-du-commerce-exterieur"
BIG = 5 * 1024 * 1024


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def csv_rows(path):
    with open(path, newline="") as f:
        return sum(1 for _ in csv.reader(f)) - 1


def main(raw_dir, log_csv, clean_dir, manifest, part):
    log = {}
    with open(log_csv, newline="") as f:
        for r in csv.DictReader(f):
            log[os.path.basename(r["file"])] = r
    rows = []

    # listing pages saved with curl
    pages = [
        ("ansd_home_2026-11-09.html", "https://www.ansd.sn/",
         "ANSD home page. Its news ticker lists the BMSCE bulletins up to September 2026 and links them to /node/13514."),
        ("ansd_node_13514_2026-11-09.html", "https://www.ansd.sn/node/13514",
         "Redirects to the BMSCE listing, page 1: bulletins Aug 2025 to Sep 2026 and the partners xlsx."),
        ("ansd_bmsce_listing_p2_2026-11-09.html", LISTING + "?page=0%2C%2C%2C1",
         "BMSCE listing page 2: bulletins Apr 2024 to Jul 2025."),
        ("ansd_bmsce_listing_p3_2026-11-09.html", LISTING + "?page=0%2C%2C%2C2",
         "BMSCE listing page 3: bulletins Apr 2023 to May 2024, products xlsx to Feb 2024."),
        ("ansd_bmsce_listing_p4_2026-11-09.html", LISTING + "?page=0%2C%2C%2C3",
         "BMSCE listing page 4: bulletins Jan to Mar 2023, then Oct to Dec 2022 and the 2010 archive, method note."),
        ("ansd_bmsce_listing_p5_2026-11-09.html", LISTING + "?page=0%2C%2C%2C4",
         "BMSCE listing page 5: 2010-2011 archive only. Saved to show the listing holds nothing newer past page 4."),
    ]
    for name, url, note in pages:
        p = os.path.join(raw_dir, "pages", name)
        rows.append(dict(file="data/raw/ansd/pages/" + name,
                         source="ANSD (Agence nationale de la statistique et de la demographie), web page",
                         url=url, retrieved="2026-11-09", rows=1,
                         notes="D-ANSD. %s Saved with curl, no headers. %d bytes, sha256 %s." % (
                             note, os.path.getsize(p), sha256(p)), task=TASK))

    # bulletins
    for name in sorted(n for n in os.listdir(raw_dir) if n.startswith("bmsce_") and n.endswith(".pdf")):
        p = os.path.join(raw_dir, name)
        y, m = int(name[6:10]), int(name[11:13])
        r = log.get(name, {})
        npages = len(PdfReader(p).pages)
        size = os.path.getsize(p)
        how = ("saved with curl" if name == "bmsce_2026_09.pdf"
               else "saved by scripts/D-ANSD/download_bmsce.py (plain requests)")
        big = " Over 5 MB, kept out of git (data/raw/ansd/.gitignore)." if size > BIG else ""
        rows.append(dict(
            file="data/raw/ansd/" + name,
            source="ANSD, Bulletin mensuel des statistiques du commerce exterieur (BMSCE), %s %d" % (
                FR_MONTH[m], y),
            url=r.get("url", ""), retrieved=r.get("retrieved", "2026-11-09"), rows=npages,
            notes=("D-ANSD. %d pages, %d bytes, sha256 %s.%s Linked from %s page %s. %s. Tables used: 1-2 "
                   "(totals, FCFA and kg), 11-12 (exports by grouped product, million FCFA and thousand "
                   "kg), 15-16 (imports by grouped product), 19-20 (exports by HS chapter, chapter 27)."
                   % (npages, size, sha256(p), big, LISTING, r.get("listing_page", "?"), how)),
            task=TASK))

    extras = [
        ("ansd_partners_imports_exports_2010-01_2026-02.xlsx",
         "ANSD, Partenaires (imports et exports), janv2010 - fev.2026 (xlsx)",
         "Monthly imports and exports by partner, FCFA, Jan 2010 to Feb 2026, sheets Import_Partenaire and Export_Partenaire with a Total row. Used only as a cross-check of monthly totals.", 1),
        ("ansd_exports_products_value_volume_2010-01_2024-02.xlsx",
         "ANSD, Exportations des produits (valeur et volume), janv2010 - fev.2024 (xlsx)",
         "Monthly exports by HS2 chapter, FCFA and kg, Jan 2010 to Feb 2024. Used only to cross-check chapter 27.", 3),
        ("ansd_methodo_bmsce.docx",
         "ANSD, Note methodologique du Bulletin mensuel du Commerce Exterieur (docx)",
         "Method note: special trade, customs declarations completed with company data, imports CIF, exports FOB, '-' means exactly zero, '0' means near zero, sub-annual figures can be revised.", 4),
    ]
    for name, src, note, pg in extras:
        p = os.path.join(raw_dir, name)
        r = log.get(name, {})
        if name.endswith(".xlsx"):
            import openpyxl
            wb = openpyxl.load_workbook(p, read_only=True)
            nrows = sum(ws.max_row for ws in wb.worksheets)
        else:
            nrows = 1
        rows.append(dict(file="data/raw/ansd/" + name, source=src, url=r.get("url", ""),
                         retrieved=r.get("retrieved", "2026-11-09"), rows=nrows,
                         notes="D-ANSD. %s Linked from %s page %d. %d bytes, sha256 %s." % (
                             note, LISTING, pg, os.path.getsize(p), sha256(p)), task=TASK))

    # clean files
    clean = [
        ("ansd_bmsce_monthly.csv",
         "Main monthly series, Jan 2022 to Sep 2026 (Jan 2023 onward is the task window): one row per month x series x measure, value from the most recently posted bulletin that prints the month (upload month in the URL, ties broken by reference month), with bulletin, pdf page, table, French label, first printed value and revision. version_note flags Oct-Nov 2025 imports and Dec 2025 exports, which have two posted versions. Series: exports and imports totals (Tableaux 1-2, FCFA and kg), crude oil, LNG, other petroleum products (Tableaux 11-12), HS chapter 27 (Tableaux 19-20), imports of crude and other petroleum products (Tableaux 15-16). Built by scripts/D-ANSD/clean_bmsce.py."),
        ("ansd_bmsce_vintages.csv",
         "Every value as printed in every bulletin (monthly and year-to-date columns), for the revision check. Built by scripts/D-ANSD/clean_bmsce.py."),
        ("ansd_bmsce_annual_crosscheck.csv",
         "Annual sums of the monthly series next to BCEAO (BdP 2024 report, table A.43 of the 2024 foreign trade report) and Comtrade (Senegal reporter, USD at WDI PA.NUS.FCRF). Built by scripts/D-ANSD/check_bmsce.py."),
    ]
    for name, note in clean:
        p = os.path.join(clean_dir, name)
        rows.append(dict(file="data/clean/" + name,
                         source="derived from the ANSD BMSCE bulletins in data/raw/ansd/",
                         url="(local)", retrieved="2026-11-09", rows=csv_rows(p),
                         notes="D-ANSD. " + note, task=TASK))

    with open(manifest, "rb") as f:
        raw = f.read()
    # use the manifest's own line ending (the csv module default is \r\n); refuse mixed endings
    if raw.count(b"\r") == raw.count(b"\r\n") == raw.count(b"\n"):
        eol = "\r\n"
    elif raw.count(b"\r") == 0:
        eol = "\n"
    else:
        sys.exit("MANIFEST.csv has mixed line endings: not editing it, append by hand")
    old = raw.decode("utf-8")
    lines = old.split(eol)
    if lines and lines[-1] == "":
        lines = lines[:-1]
    if any(ln == "" for ln in lines):
        sys.exit("MANIFEST.csv has blank lines: not editing it, append by hand")

    cols = ["file", "source", "url", "retrieved", "rows", "notes", "task"]
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator=eol)
    w.writeheader()
    w.writerows(rows)
    text = buf.getvalue()
    os.makedirs(os.path.dirname(part), exist_ok=True)
    with open(part, "w", newline="") as f:
        f.write(text)

    body = text.split(eol, 1)[1]
    keep = [ln for ln in lines if not ln.endswith("," + TASK)]
    with open(manifest, "w", newline="") as f:
        f.write(eol.join(keep) + eol + body)
    print("rows written:", len(rows), "| manifest lines before:", len(lines),
          "kept:", len(keep), "after:", len(keep) + len(rows), "| line ending:", repr(eol))


if __name__ == "__main__":
    main(*sys.argv[1:6])
