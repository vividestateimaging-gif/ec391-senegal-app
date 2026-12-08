"""Read WAEMU's customs union date from the BCEAO chronology, straight from the saved PDF, so s7-integration-stages
can credit the BCEAO as a second source next to the WTO RTA database (Cayden's decision of 1 Dec 2026).

The chronology is a table with one row per year: the year is printed in the left column and the dated entries
("1er janvier – ...") in the columns to its right. pypdf's plain text lists a page's year labels before its entries,
so an entry's year is read from the page layout instead. Full-width horizontal rules, drawn from the left margin
through the year column, separate the year rows, and an entry belongs to the year whose label lies between the same
two rules. Shorter rules that start right of the year column only separate entries within a year.

Steps, each stopping the build if anything is off:
 1. The file: the one data/clean/policy_case_facts.csv row waemu_customs_union names, which must match its
    data/MANIFEST.csv row (URL, retrieved date and the sha256 prefix in the row's notes).
 2. The page: the one page whose text holds the row's quote, opened by a day and a French month ("1er janvier –").
 3. The year: the full-width rules of that page, the band that holds the quote's first line, and the single year
    label in that band.
 4. The date: year, month and day must give the clean row's date. agreements.py then checks it against the WTO RTA
    database and config/peers.json before the chart credits both.
Output: analysis/s7/facts/chrono.json
Run: .venv/bin/python -I analysis/s7/run_all.py   (it runs this script after tpr_facts.py)
"""
from __future__ import annotations

import hashlib
import re
import unicodedata

from pypdf import PdfReader
from pypdf.generic import ContentStream

import common as c

FACT_ID = "waemu_customs_union"
MONTHS = {"janvier": 1, "février": 2, "mars": 3, "avril": 4, "mai": 5, "juin": 6, "juillet": 7, "août": 8,
          "septembre": 9, "octobre": 10, "novembre": 11, "décembre": 12}
YEAR_LABEL = re.compile(r"(?:19|20)\d{2}")
SAME_RULE = 2.0  # points: the table draws each border as two lines about one point apart


def norm(s: str) -> str:
    """Composed accents, straight apostrophes and single spaces, so a quote matches however the PDF set it."""
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s).replace("’", "'")).strip()


def _mult(a: list[float], b: list[float]) -> list[float]:
    """Product of two PDF matrices [a b c d e f], a applied first."""
    return [a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3],
            a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3],
            a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5]]


def _apply(m: list[float], x: float, y: float) -> tuple[float, float]:
    return m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]


def horizontal_rules(reader: PdfReader, page) -> list[tuple[float, float, float]]:
    """(y, x0, x1) of every horizontal line, or thin filled box, that the page paints."""
    out = []
    ctm, stack, path, cur = [1.0, 0.0, 0.0, 1.0, 0.0, 0.0], [], [], None
    for operands, op in ContentStream(page.get_contents(), reader).operations:
        op = op.decode() if isinstance(op, bytes) else op
        if op == "q":
            stack.append(ctm[:])
        elif op == "Q":
            ctm = stack.pop() if stack else [1.0, 0.0, 0.0, 1.0, 0.0, 0.0]
        elif op == "cm":
            ctm = _mult([float(v) for v in operands], ctm)
        elif op == "re":
            x, y, w, h = (float(v) for v in operands)
            path.append(("re", _apply(ctm, x, y), _apply(ctm, x + w, y + h)))
        elif op == "m":
            cur = _apply(ctm, float(operands[0]), float(operands[1]))
        elif op == "l" and cur is not None:
            nxt = _apply(ctm, float(operands[0]), float(operands[1]))
            path.append(("line", cur, nxt))
            cur = nxt
        elif op in ("f", "F", "f*", "S", "s", "B", "B*", "b", "b*", "n"):
            if op != "n":  # "n" ends a path without painting it
                for kind, (x0, y0), (x1, y1) in path:
                    flat = abs(y1 - y0) < (3 if kind == "re" else 0.5)
                    if flat and abs(x1 - x0) > 20:
                        out.append(((y0 + y1) / 2, min(x0, x1), max(x0, x1)))
            path, cur = [], None
    return out


def text_pieces(page) -> list[tuple[float, float, str]]:
    """(x, y, text) of every piece of text on the page, in page coordinates (y grows up the page)."""
    out = []

    def visit(text, cm, tm, font, size):
        t = norm(text)
        if t:
            out.append((tm[4] * cm[0] + tm[5] * cm[2] + cm[4], tm[4] * cm[1] + tm[5] * cm[3] + cm[5], t))

    page.extract_text(visitor_text=visit)
    return out


def open_checked(path: str, url: str, retrieved: str) -> tuple[PdfReader, list[str], str]:
    """Step 1: the reader and the normalised text of each page of a saved file, after checking it against its
    data/MANIFEST.csv row (the URL and date the clean row gives, and the sha256 prefix in the row's notes)."""
    man = c.manifest_rows(path)
    man = man[man["url"].str.startswith("http")]
    if len(man) != 1:
        raise ValueError(f"{path}: {len(man)} manifest rows with a URL, expected 1")
    man = man.iloc[0]
    if (man["url"], man["retrieved"]) != (url, retrieved):
        raise ValueError(f"{path}: manifest URL and date {man['url']} {man['retrieved']} differ from the clean row's")
    sha_prefix = re.search(r"sha256 ([0-9a-f]{16,64})", man["notes"]).group(1)
    sha = hashlib.sha256((c.ROOT / path).read_bytes()).hexdigest()
    if not sha.startswith(sha_prefix):
        raise ValueError(f"{path}: sha256 {sha[:16]} is not the manifest's {sha_prefix}, so it is another file")
    reader = PdfReader(str(c.ROOT / path))
    return reader, [norm(p.extract_text() or "") for p in reader.pages], sha


def locate(reader: PdfReader, texts: list[str], quote: str) -> dict:
    """Steps 2 and 3 for one entry: its page, day (if printed) and month, and the year of the table row it sits in.

    The quote may start the entry ("1er janvier – <quote>") or come later in it, as long as no other dated entry
    starts in between. Some entries give a month only ("Février – ..."), and then the date has no day.
    """
    # 2. the page, with the entry's day and month
    quote = norm(quote)
    entry = re.compile(rf"(?:(?P<day>\d{{1,2}})(?:er)? )?(?P<month>{'|'.join(MONTHS)}) [–-] (?:[^–]{{0,300}}? )?"
                       rf"{re.escape(quote)}", re.I)
    hits = [(i + 1, m) for i, t in enumerate(texts) for m in entry.finditer(t)]
    if len(hits) != 1 or sum(t.count(quote) for t in texts) != 1:
        raise ValueError(f"quote {quote!r}: {len(hits)} dated entries, expected exactly 1 in the whole file")
    page_no, m = hits[0]
    page = reader.pages[page_no - 1]

    # 3. the year row: the text piece that opens the quote (a leading dash, when the day sits in its own piece, is
    # not part of the quote), the rules around it and the year label between the same rules
    pieces = text_pieces(page)
    first = [p for p in pieces if len(p[2].lstrip("–- ")) >= 8 and quote.startswith(p[2].lstrip("–- "))]
    if len(first) != 1:
        raise ValueError(f"page {page_no}: {len(first)} text pieces open the quote, expected 1: {first}")
    qx, qy, _ = first[0]
    labels = [p for p in pieces if YEAR_LABEL.fullmatch(p[2]) and p[0] < qx]
    if not labels:
        raise ValueError(f"page {page_no}: no year label left of the entry")
    year_col = min(p[0] for p in labels)
    full = sorted((r for r in horizontal_rules(reader, page) if r[1] < year_col and r[2] > qx), reverse=True)
    borders: list[float] = []
    for y, _, _ in full:  # a border drawn as two close lines counts once
        if not borders or borders[-1] - y > SAME_RULE:
            borders.append(y)
    band = [(hi, lo) for hi, lo in zip(borders, borders[1:]) if hi > qy > lo]
    if len(band) != 1:
        raise ValueError(f"page {page_no}: the entry at y={qy:.1f} is in {len(band)} rows between {borders}")
    hi, lo = band[0]
    in_row = [p for p in labels if hi > p[1] > lo]
    if len(in_row) != 1:
        raise ValueError(f"page {page_no}: {len(in_row)} year labels in the entry's row ({hi:.1f} to {lo:.1f}): {in_row}")
    year = int(in_row[0][2])
    printed = [p[2] for p in pieces if p[2].isdigit() and p[1] > borders[0]]  # the page number above the table
    if len(printed) != 1:
        raise ValueError(f"page {page_no}: {len(printed)} page numbers above the table: {printed}")
    month = MONTHS[m.group("month").lower()]
    day = f"-{int(m.group('day')):02d}" if m.group("day") else ""
    return {"date": f"{year}-{month:02d}{day}", "year": year,
            "day_month": f"{m.group('day') or ''} {m.group('month')}".strip(), "quote": quote, "entry": m.group(0),
            "pdf_page": page_no, "printed_page": printed[0],
            "row": {"top": round(hi, 1), "bottom": round(lo, 1), "year_label_y": round(in_row[0][1], 1),
                    "entry_y": round(qy, 1)}}


def main() -> dict:
    row = c.load("policy_case_facts.csv", dtype=str).set_index("fact_id").loc[FACT_ID]
    reader, texts, sha = open_checked(row["source_file"], row["source_url"], row["retrieved"])
    got = locate(reader, texts, row["quote"])
    # 4. the date
    if got["date"] != row["date_or_period"]:
        raise ValueError(f"BCEAO chronology gives {got['date']}, the clean row {row['date_or_period']}")
    out = {"_source": "saved BCEAO chronology PDF, read by analysis/s7/chrono_facts.py",
           "waemu_customs_union": {**got, "file": row["source_file"], "sha256": sha,
                                   "source": {"url": row["source_url"], "retrieved": row["retrieved"]}}}
    c.write_facts("chrono", out)
    print(f"chrono facts: WAEMU customs union {got['date']} (BCEAO chronology, PDF page {got['pdf_page']}, printed "
          f"page {got['printed_page']}, {got['year']} row between y={got['row']['top']} and y={got['row']['bottom']}, "
          f"entry at y={got['row']['entry_y']})")
    return out


if __name__ == "__main__":
    main()
