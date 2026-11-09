"""Text citations used in section 6 notes: what an approved report says, where (file and PDF page).

These are statements, not numbers. Each entry carries a short phrase from the page in the report's own
language. analysis/s6/verify_citations.py re-reads the page and checks the phrase is there, so a citation
cannot drift from its source. The files and URLs are in data/MANIFEST.csv.
"""
from __future__ import annotations

BCEAO = "data/raw/bceao/bceao_bdp_peg_senegal_{year}.pdf"

# key: (file, PDF page, phrase that must appear on the page, what we say it supports)
CITES: dict[str, tuple[str, int, str, str]] = {
    "bceao2019_debt_gold_oil": (
        BCEAO.format(year=2019), 38,
        "filiales de multinationales intervenant dans les activités d'exploration et d'exploitation aurifère et pétrolière",
        "debt inflows of subsidiaries of multinationals in gold and oil exploration and production"),
    "bceao2020_summary": (
        BCEAO.format(year=2020), 16,
        "destinés au financement des projets pétroliers et gaziers",
        "debt inflows went to oil and gas projects"),
    "bceao2020_text": (
        BCEAO.format(year=2020), 44,
        "destinés au financement des projets pétroliers et gaziers",
        "debt inflows went to oil and gas projects"),
    "bceao2021_summary": (
        BCEAO.format(year=2021), 17,
        "destinés majoritairement au financement des projets pétroliers et gaziers",
        "debt inflows went mostly to oil and gas projects"),
    "bceao2021_text": (
        BCEAO.format(year=2021), 42,
        "destinés au financement des projets d'hydrocarbures",
        "debt inflows went to hydrocarbon projects"),
    "bceao2022_summary": (
        BCEAO.format(year=2022), 16,
        "dans le cadre du financement des projets d'hydrocarbures",
        "debt inflows financed hydrocarbon projects"),
    "bceao2022_text": (
        BCEAO.format(year=2022), 41,
        "Des investissements directs sont également notés dans les secteurs bancaire et hôtelier ainsi que dans les industries minières",
        "direct investment also in banking, hotels and mining"),
    "bceao2024_repayment": (
        BCEAO.format(year=2024), 44,
        "début du remboursement de la dette contractée pour le financement du projet Sangomar",
        "repayment of the Sangomar project debt began in 2024"),
    "bceao2024_revenue_to_debt": (
        BCEAO.format(year=2024), 44,
        "la quasi-totalité des recettes générées par l’exploitation pétrolière de Sangomar a été affectée à l’amortissement de la dette extérieure",
        "almost all Sangomar oil revenue went to amortising external debt"),
    "bceao2024_sectors": (
        BCEAO.format(year=2024), 44,
        "flux nets d’IDE concentrés vers les secteurs stratégiques",
        "net FDI flows by strategic sector, 2024"),
    "bceao2024_extractive": (
        BCEAO.format(year=2024), 44,
        "exploitation de la mine de BOTO et développement du champ Grand Tortue Ahmeyim",
        "extractive flows linked to the Boto mine and the Grand Tortue Ahmeyim field"),
    "bceao2024_telecoms": (
        BCEAO.format(year=2024), 44,
        "stratégie nationale numérique 2025",
        "telecoms flows linked to the national digital strategy"),
    "bceao2024_partners": (
        BCEAO.format(year=2024), 25,
        "les partenaires Woodside, MODEC et Subsea7",
        "names the Sangomar partners, without their home countries"),
    "wir2019_hubs": (
        "data/raw/unctad_wir/t17_unctad_wir2019_en.pdf", 44,
        "are often gateways for investment in the region",
        "UNCTAD: the Netherlands, Luxembourg, Hong Kong and Singapore are investment hubs"),
    "wir2019_mauritius_hub": (
        "data/raw/unctad_wir/t17_unctad_wir2019_en.pdf", 45,
        "plays the same regional hub role",
        "UNCTAD: Mauritius plays the regional hub role in Africa"),
}


def page(key: str) -> int:
    return CITES[key][1]


def year_of(key: str) -> int:
    """Report year of a BCEAO citation, from its file name."""
    f = CITES[key][0]
    return int(f.rsplit("_", 1)[1].split(".")[0])
