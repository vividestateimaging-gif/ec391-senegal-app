"""The rule for section 6 ranks: who is left out, and why.

Rule (stated in every rank footnote):
1. Economies with fewer than 1 million people in the rank year (World Bank WDI SP.POP.TOTL, read from
   data/clean/macro_social.csv) are left out, because one project can swing a tiny economy's ratio.
2. Financial centres and investment hubs that UNCTAD itself names in the World Investment Report files
   on disk are left out, because FDI there is mostly money passing through holding companies.

No list was typed from memory. Every entry below cites the approved file and page where UNCTAD names
the economy. The file and URL are in data/MANIFEST.csv. analysis/s6/verify_exclusions.py re-reads those
pages and checks that each name is there. The ISO3 codes are matched to names in data/clean/regions.csv
by the same script.

Kept in: the United Kingdom. UNCTAD says it "saw strong inflows and active M&A and greenfield investment,
with pronounced financial centre effects, reflecting its dual role as a large market and an investment hub"
(WIR 2026, chapter I, PDF p.30 of the full report, printed page 18). We keep it because it is a large market, not
only a hub, so dropping it would also drop real investment. The rule with the UK kept in was approved at Gate 2
(DECISIONS.md, D7). Ids like that belong in code comments only: the table says the reason in plain words (D11).
The list covers only the economies UNCTAD names in the files on disk. Other places often described as
financial centres stay in the ranks unless an approved source on disk names them.

Pages are PDF pages of the full report, for WIR 2019 and WIR 2026 alike. Until 2026-11-30 the WIR 2026 rows cited the
separate chapter I file (wir2026_ch01_en.pdf), whose PDF p.5 and p.18 are the full report's PDF p.17 and p.30, so
the table mixed two page systems. The claim check of Nov 29 read "chapter I, PDF p.18" as a full-report page, and
Gate 3 decision G3.12 asked for the UK row to say PDF p.30 (F-20261129-8 re-read both files with
reviews/fix/scratch/F-20261129-8/s5_find_uk_page.py: the sentence is on chapter-file p.18 and full-report p.30, the
conduit sentence on chapter-file p.5 and full-report p.17). verify_exclusions.py checks each name on its page.
"""
from __future__ import annotations

POP_MIN = 1_000_000  # people, WDI SP.POP.TOTL in the rank year

WIR2019 = "data/raw/unctad_wir/t17_unctad_wir2019_en.pdf"
WIR2026 = "data/raw/unctad_wir/t17_unctad_wir2026_en.pdf"  # full report, the file section 7 also cites

_CARIB = ("UNCTAD names it as a financial centre in the Caribbean, excluded from UNCTAD's own regional totals",
          WIR2019, 230, "World Investment Report 2019, annex table 1, note a")
_HUB = ("UNCTAD names it as a regional investment hub, a gateway for other countries' investment",
        WIR2019, 44, "World Investment Report 2019, chapter I")
_HUB_MUS = ("UNCTAD says it plays the regional hub role in Africa, on a smaller scale",
            WIR2019, 45, "World Investment Report 2019, chapter I")
_CONDUIT = ("UNCTAD names it as an important conduit for FDI from third countries",
            WIR2019, 73, "World Investment Report 2019, chapter II")
_EUROPE = ("UNCTAD names it when it strips conduit flows through major European financial centres",
           WIR2026, 17, "World Investment Report 2026, chapter I")

# iso3, the name exactly as UNCTAD prints it on the cited page (checked by verify_exclusions.py), reason tuple
FINANCIAL_CENTRES: list[tuple[str, str, tuple]] = [
    ("AIA", "Anguilla", _CARIB),
    ("ATG", "Antigua and Barbuda", _CARIB),
    ("ABW", "Aruba", _CARIB),
    ("BHS", "Bahamas", _CARIB),
    ("BRB", "Barbados", _CARIB),
    ("VGB", "British Virgin Islands", _CARIB),
    ("CYM", "Cayman Islands", _CARIB),
    ("CUW", "Curaçao", _CARIB),
    ("DMA", "Dominica", _CARIB),
    ("GRD", "Grenada", _CARIB),
    ("MSR", "Montserrat", _CARIB),
    ("KNA", "Saint Kitts and Nevis", _CARIB),
    ("LCA", "Saint Lucia", _CARIB),
    ("VCT", "Saint Vincent and the Grenadines", _CARIB),
    ("SXM", "Sint Maarten", _CARIB),
    ("TCA", "Turks and Caicos Islands", _CARIB),
    ("NLD", "Netherlands", _HUB),
    ("LUX", "Luxembourg", _HUB),
    ("HKG", "Hong Kong", _HUB),
    ("SGP", "Singapore", _HUB),
    ("MUS", "Mauritius", _HUB_MUS),
    ("CYP", "Cyprus", _CONDUIT),
    ("CHE", "Switzerland", _EUROPE),
    ("IRL", "Ireland", _EUROPE),
]

KEPT_IN: list[tuple[str, str, tuple]] = [
    ("GBR", "United Kingdom",
     ("UNCTAD calls it both a large market and an investment hub. Kept in the ranks because it is a large market, "
      "not only a hub",
      WIR2026, 30, "World Investment Report 2026, chapter I")),
]


def financial_centre_isos() -> set[str]:
    return {iso for iso, _, _ in FINANCIAL_CENTRES}


def entries() -> list[dict]:
    """One dict per named economy, for the exclusions table and the verifier."""
    out = []
    for status, rows in (("left out", FINANCIAL_CENTRES), ("kept in", KEPT_IN)):
        for iso, name, (reason, file, page, doc) in rows:
            out.append({"iso3": iso, "name_in_source": name, "status": status, "reason": reason,
                        "file": file, "pdf_page": page, "document": doc})
    return out
