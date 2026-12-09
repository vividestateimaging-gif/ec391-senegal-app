"""Read the three restored official-text facts (DECISIONS.md R1 to R3) straight from their saved files, and check them
against the clean rows the charts use.

These are dates and legal terms from official texts outside the course's approved source list. The charts label each
one "(official text, outside the course's approved source list)" (common.LABEL). Nothing here feeds a computed number,
rank or chart series. This script only proves each restored fact is in its saved file, gives its page, and supplies
the one detail the clean files lack: the date Public Law 119-103 was signed.

Steps, each stopping the build if anything is off:
 1. Each file must match its data/MANIFEST.csv row (one row with a URL, and the sha256 in the row's notes).
 2. AfCFTA, African Union status list (PDF): Senegal's row gives signature, ratification and deposit dates. The
    ratification date must equal the clean row's (data/clean/policy_blocs.csv, SEN AfCFTA).
 3. AfCFTA Secretariat tracker (text saved from the September 2026 page): Senegal must be in step 5 (tariff schedule
    adopted, not yet in national law) and not in step 3 (in national law) or step 4 (trading notified). The West
    African countries in step 4 must be the ones policy_blocs.csv marks as trading.
 4. AGOA, Public Law 119-103 (PDF): the law number and date on its pages, "Approved <date>." on the last page, and
    section 2008, which changes the year of AGOA's general end date (Trade Act section 506B and AGOA section 112(g))
    from 2026 to 2028. The day and month are those of the date it replaces (31 December 2026, clean row
    agoa_extension_2026). The regional apparel program's "until December 31, 2028" in the same section must agree,
    and number and end date must equal the clean row agoa_extension_2028 (from the Federal Register notice).
 5. Zone law 2017-07 (PDF via FAOLEX): article 9's extra tax on turnover made inside the customs territory, which must
    equal the clean row sez_domestic_sales_tax, and article 3's withdrawal of approval for missing the export threshold.
Output: analysis/s7/facts/official.json
Run: .venv/bin/python -I analysis/s7/run_all.py   (it runs this script after chrono_facts.py)
"""
from __future__ import annotations

import hashlib
import logging
import re
import unicodedata

import pandas as pd
from pypdf import PdfReader

import common as c

logging.getLogger("pypdf").setLevel(logging.ERROR)  # font warnings from the government PDFs are noise

PL_FILE = "data/raw/us_public_law_119_103/PLAW-119publ103.pdf"
MONTHS = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August",
                                      "September", "October", "November", "December"], 1)}
# The 15 West African countries of the bloc table (config/peers.json), as the Secretariat's French page names them.
FR_NAMES = {"Bénin": "BEN", "Burkina Faso": "BFA", "Cap-Vert": "CPV", "Côte d'Ivoire": "CIV", "Gambie": "GMB",
            "Ghana": "GHA", "Guinée": "GIN", "Guinée-Bissau": "GNB", "Libéria": "LBR", "Mali": "MLI", "Niger": "NER",
            "Nigeria": "NGA", "Sénégal": "SEN", "Sierra Leone": "SLE", "Togo": "TGO"}


def norm(s: str) -> str:
    """Composed accents, straight quotes and apostrophes, plain hyphens for en dashes and soft hyphens, single spaces.
    Em dashes stay, because the Secretariat's text uses a lone em dash to close each step's list."""
    s = unicodedata.normalize("NFC", s).replace("’", "'").replace("‘", "'").replace("–", "-").replace("\xad", "-")
    return re.sub(r"\s+", " ", s).strip()


def checked(path: str) -> tuple[dict, str]:
    """Step 1: the file's manifest row and sha256. The row must have a URL and the file's full sha256 or a prefix."""
    man = c.manifest_rows(path)
    man = man[man["url"].str.startswith("http")]
    if len(man) != 1:
        raise ValueError(f"{path}: {len(man)} manifest rows with a URL, expected 1")
    row = man.iloc[0]
    want = re.search(r"sha256 ([0-9a-f]{16,64})", row["notes"]).group(1)
    sha = hashlib.sha256((c.ROOT / path).read_bytes()).hexdigest()
    if not sha.startswith(want):
        raise ValueError(f"{path}: sha256 {sha[:16]} is not the manifest's {want[:16]}, so it is another file")
    return {"url": row["url"], "retrieved": row["retrieved"]}, sha


def pdf_pages(path: str) -> list[str]:
    return [norm(p.extract_text() or "") for p in PdfReader(str(c.ROOT / path)).pages]


def one_hit(pages: list[str], pattern: str, what: str) -> tuple[int, re.Match]:
    """The single match of a pattern in a document, with its 1-based PDF page."""
    hits = [(i, m) for i, t in enumerate(pages, 1) for m in re.finditer(pattern, t)]
    if len(hits) != 1:
        raise ValueError(f"{what}: {len(hits)} matches of {pattern!r}, expected 1")
    return hits[0]


def dmy(s: str) -> str:
    """'12/03/2019' -> '2019-03-12'."""
    d, m, y = s.split("/")
    return f"{y}-{m}-{d}"


def us_date(s: str) -> str:
    """'September 2, 2026' or 'December 31, 2028' -> ISO date."""
    m = re.fullmatch(r"([A-Z][a-z]+) (\d{1,2}), (\d{4})", s)
    return f"{m.group(3)}-{MONTHS[m.group(1)]:02d}-{int(m.group(2)):02d}"


def article_before(text: str, pos: int) -> int:
    """Number of the last 'Article N.' heading before a position (the zone law's article headings)."""
    heads = [int(m.group(1)) for m in re.finditer(r"Article (\d+)\. ?-", text[:pos])]
    if not heads:
        raise ValueError("no article heading before the quote")
    return heads[-1]


def afcfta_au(blocs: pd.DataFrame) -> dict:
    """Step 2."""
    row = blocs[(blocs["iso3"] == c.FOCUS) & (blocs["bloc"] == "AfCFTA")].iloc[0]
    path = row["source_file"]
    src, sha = checked(path)
    if (src["url"], src["retrieved"]) != (row["source_url"], row["retrieved"]):
        raise ValueError(f"{path}: manifest URL or date differs from the clean row's")
    pages = pdf_pages(path)
    page, m = one_hit(pages, r"\b\d{1,2} Senegal (\d{2}/\d{2}/\d{4}) (\d{2}/\d{2}/\d{4}) (\d{2}/\d{2}/\d{4})\b",
                      "AU status list, Senegal's row")
    _, lm = one_hit(pages[:1], r"AFRICAINE (\d{2}/\d{2}/\d{4})", "AU status list date")
    signed, ratified, deposited = (dmy(m.group(i)) for i in (1, 2, 3))
    clean = re.search(r"ratified (\d{2}/\d{2}/\d{4})", row["date_joined"]).group(1)
    if ratified != dmy(clean):
        raise ValueError(f"AU list gives ratification {ratified}, the clean row {dmy(clean)}")
    return {"signed": signed, "ratified": ratified, "deposited": deposited, "list_date": dmy(lm.group(1)),
            "pdf_page": page, "line": m.group(0), "file": path, "sha256": sha, "source": src}


def afcfta_secretariat(blocs: pd.DataFrame, cf: pd.DataFrame) -> dict:
    """Step 3. The saved text lists each step as: 'Étape 0N', its count, its title, the country names, then a dash."""
    row = cf.loc["afcfta_senegal_not_domesticated"]
    path = row["source_file"].replace(".html", ".txt")
    src, sha = checked(path)
    if (src["url"], src["retrieved"]) != (row["source_url"], row["retrieved"]):
        raise ValueError(f"{path}: manifest URL or date differs from the clean row's")
    lines = [norm(x) for x in (c.ROOT / path).read_text(encoding="utf-8").splitlines()]
    steps, cur = {}, None
    for i, ln in enumerate(lines):
        m = re.fullmatch(r"Étape 0(\d)", ln)
        if m:
            cur = int(m.group(1))
            steps[cur] = {"count": int(lines[i + 1]), "title": lines[i + 2], "names": []}
        elif cur is not None and ln == "—":
            cur = None
        elif cur is not None and i > 0 and lines[i - 1] != f"Étape 0{cur}" and ln != steps[cur]["title"] \
                and not ln.isdigit():
            steps[cur]["names"].append(ln)
    for k, s in steps.items():
        n = len([x for x in s["names"] if x != "*"])
        if n != s["count"]:
            raise ValueError(f"Secretariat step {k}: {n} names listed, the page says {s['count']}")
    where = sorted(k for k, s in steps.items() if "Sénégal" in s["names"])
    if 5 not in where or 3 in where or 4 in where:
        raise ValueError(f"Senegal is in steps {where}, expected step 5 and not steps 3 or 4")
    if steps[5]["title"] != norm(row["quote"]):
        raise ValueError(f"step 5 title {steps[5]['title']!r} differs from the clean row's quote {row['quote']!r}")
    trading = sorted(FR_NAMES[n] for n in steps[4]["names"] if n in FR_NAMES)
    afc = blocs[blocs["bloc"] == "AfCFTA"]
    clean_trading = sorted(afc.loc[afc["status"].str.contains("trading under AfCFTA"), "iso3"])
    if trading != clean_trading:
        raise ValueError(f"Secretariat step 4 has {trading} from West Africa, policy_blocs.csv marks {clean_trading}")
    return {"senegal_steps": where, "step5_title": steps[5]["title"], "step4_title": steps[4]["title"],
            "trading_west_africa": trading, "n_step4": steps[4]["count"], "n_step5": steps[5]["count"],
            "as_of": row["date_or_period"], "file": path, "sha256": sha, "source": src}


def agoa_law(cf: pd.DataFrame) -> dict:
    """Step 4."""
    src, sha = checked(PL_FILE)
    pages = pdf_pages(PL_FILE)
    heads = {re.search(r"PUBLIC LAW (\d+-\d+) ?[—-] ?([A-Z]+)\. (\d{1,2}), (\d{4})", p).groups() for p in pages}
    if len(heads) != 1:
        raise ValueError(f"Public Law page heads disagree: {heads}")
    number = next(iter(heads))[0]
    title = re.search(r"may be cited as the ''([^']+)''", pages[0]).group(1)
    page_ok, am = one_hit(pages, r"Approved ([A-Z][a-z]+ \d{1,2}, \d{4})\.", "Public Law approval line")
    approved = us_date(am.group(1))
    page_sec, sm = one_hit(pages, r"SEC\. (\d+)\. EXTENSION OF AFRICAN GROWTH AND OPPORTUNITY ACT\.",
                           "AGOA section heading")
    after = pages[page_sec - 1][sm.end():]
    sec_text = after.split(" SEC. ", 1)[0]
    # AGOA's general end date is set by Trade Act section 506B and AGOA section 112(g). Section 2008(a) and (b)(1) change
    # only the year in both, so the day and month are those of the date they replace: 31 December 2026 (clean row
    # agoa_extension_2026, from the May 2026 proclamation in the Federal Register). The one full date in the section,
    # "until December 31, 2028" in (b)(2)(A), belongs to the regional apparel program, so it is only a cross-check (the
    # first build took AGOA's end date from it, found on 9 Dec 2026).
    swaps = {}
    for name, pat in (("506B", r"Section 506B of the Trade Act of 1974 \(19 U\.S\.C\. 2466b\)"),
                      ("112(g)", r"Section 112\(g\) of the African Growth and Opportunity Act \(19 U\.S\.C\. 3721\(g\)\)")):
        ym = re.search(pat + r" is amended by striking ''(\d{4})'' and inserting ''(\d{4})''", sec_text)
        if not ym:
            raise ValueError(f"section 2008 does not change the year in section {name}")
        swaps[name] = (int(ym.group(1)), int(ym.group(2)))
    if len(set(swaps.values())) != 1:
        raise ValueError(f"sections 506B and 112(g) get different years: {swaps}")
    old_year, new_year = next(iter(swaps.values()))
    prior = pd.Timestamp(re.search(r"through (\d{1,2} \w+ \d{4})", cf.loc["agoa_extension_2026", "fact"]).group(1))
    if prior.year != old_year:
        raise ValueError(f"the law replaces {old_year}, but the end date it replaces is {prior.date()}")
    end = str(prior.replace(year=new_year).date())
    em = re.search(r"until ([A-Z][a-z]+ \d{1,2}, \d{4})", sec_text)
    if not em or us_date(em.group(1)) != end:
        raise ValueError(f"the regional apparel program runs {em.group(0) if em else None}, AGOA's end date is {end}")
    stat = re.search(r"(\d+) STAT\. (\d+)", pages[page_sec - 1]).groups()
    # the clean row (from the Federal Register notice of 18 Sep 2026) must give the same law and end date
    fact = cf.loc["agoa_extension_2028", "fact"]
    clean_pl = re.search(r"Public Law ([\d-]+)", fact).group(1)
    clean_end = str(pd.Timestamp(re.search(r"through (\d{1,2} \w+ \d{4})", fact).group(1)).date())
    if (number, end) != (clean_pl, clean_end):
        raise ValueError(f"Public Law file gives {number} to {end}, the clean row {clean_pl} to {clean_end}")
    if not approved < cf.loc["agoa_extension_2028", "date_or_period"]:
        raise ValueError(f"law approved {approved}, not before the notice that reports it")
    return {"public_law": number, "title": title, "approved": approved, "approved_text": c.iso_date(approved),
            "end": end, "end_text": c.iso_date(end), "section": sm.group(1), "pdf_page_section": page_sec,
            "stat_page": f"{stat[0]} Stat. {stat[1]}", "pdf_page_approved": page_ok, "approved_quote": am.group(0),
            "end_rule": f"sections 506B and 112(g): ''{old_year}'' replaced by ''{new_year}''",
            "end_replaced": str(prior.date()), "apparel_quote": em.group(0), "file": PL_FILE, "sha256": sha,
            "source": src}


def zone_law(cf: pd.DataFrame) -> dict:
    """Step 5."""
    row = cf.loc["sez_domestic_sales_tax"]
    path = row["source_file"]
    src, sha = checked(path)
    if (src["url"], src["retrieved"]) != (row["source_url"], row["retrieved"]):
        raise ValueError(f"{path}: manifest URL or date differs from the clean row's")
    pages = pdf_pages(path)
    page_tax, tm = one_hit(pages, r"chiffre d'affaires sur le territoire douanier national, il lui est appliqué une "
                                  r"taxe supplémentaire de (\d+) ?% sur cette partie du chiffre d'affaires",
                           "Law 2017-07 tax on sales inside the customs territory")
    pct = int(tm.group(1))
    if pct != int(float(row["value"])):
        raise ValueError(f"Law 2017-07 gives {pct}%, the clean row {row['value']}")
    page_wd, wm = one_hit(pages, r"L'agrément accordé aux entreprises exonérées peut faire l'objet de retrait pour "
                                 r"non-respect des critères d'éligibilité, notamment celui relatif au seuil "
                                 r"d'exportation", "Law 2017-07 withdrawal of approval")
    law = re.search(r"Loi n\S* (\d{4}-\d{2})", norm(cf.loc["sez_cit_rate", "fact"])).group(1)
    return {"law": law, "tax_pct": pct, "tax_quote": tm.group(0), "tax_article": article_before(pages[page_tax - 1],
                                                                                              tm.start()),
            "tax_pdf_page": page_tax, "withdrawal_quote": wm.group(0),
            "withdrawal_article": article_before(pages[page_wd - 1], wm.start()), "withdrawal_pdf_page": page_wd,
            "file": path, "sha256": sha, "source": src}


def main() -> dict:
    blocs = c.load("policy_blocs.csv", dtype=str)
    cf = c.load("policy_case_facts.csv", dtype=str).set_index("fact_id")
    out = {"_source": "saved official texts, read by analysis/s7/official_facts.py. Shown only with the label "
                      + c.LABEL,
           "afcfta_au": afcfta_au(blocs), "afcfta_secretariat": afcfta_secretariat(blocs, cf),
           "agoa_law": agoa_law(cf), "zone_law": zone_law(cf)}
    c.write_facts("official", out)
    au, sec, pl, zl = out["afcfta_au"], out["afcfta_secretariat"], out["agoa_law"], out["zone_law"]
    print(f"official facts: AfCFTA ratified {au['ratified']} (AU list of {au['list_date']}, PDF page {au['pdf_page']}), "
          f"Secretariat steps {sec['senegal_steps']}, trading in West Africa {sec['trading_west_africa']}; "
          f"Public Law {pl['public_law']} approved {pl['approved']} (PDF page {pl['pdf_page_approved']}), sec. "
          f"{pl['section']} AGOA to {pl['end']} (PDF page {pl['pdf_page_section']}, {pl['stat_page']}); Law "
          f"{zl['law']} tax {zl['tax_pct']}% (article {zl['tax_article']}, PDF page {zl['tax_pdf_page']}), withdrawal "
          f"(article {zl['withdrawal_article']}, PDF page {zl['withdrawal_pdf_page']})")
    return out


if __name__ == "__main__":
    main()
