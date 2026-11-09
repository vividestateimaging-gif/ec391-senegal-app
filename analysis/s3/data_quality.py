"""Data-quality note (G1.5): the BACI vs WDI gap for Senegal, computed, not copied.

Source: data/clean/trade_sen_baci_vs_wdi.csv (T1.2 sanity check built from the
BACI zip, the WDI API and Senegal's Comtrade reports). Gap = BACI / WDI minus 1.
Run: .venv/bin/python analysis/s3/data_quality.py
"""
from __future__ import annotations

import pandas as pd

import common as c

SCRIPT = "analysis/s3/data_quality.py"
BN = 1e9


def main() -> dict:
    d = pd.read_csv(c.CLEAN / "trade_sen_baci_vs_wdi.csv")
    d = d[d["year"] >= c.START_YEAR]
    sen = d[d["country_iso3"] == c.FOCUS].sort_values("year").set_index("year")
    cnames = c.country_names()

    bop = sen.dropna(subset=["gap_imports_vs_bop_pct", "gap_exports_vs_bop_pct"])
    wto = sen.dropna(subset=["gap_imports_vs_wto_pct"])
    ct = sen.dropna(subset=["gap_imports_vs_comtrade_pct"])

    peers_med = {}
    for iso in c.peer_isos()[1:]:
        pp = d[d["country_iso3"] == iso]
        peers_med[iso] = {"imports_vs_bop_median": float(pp["gap_imports_vs_bop_pct"].median()),
                          "exports_vs_bop_median": float(pp["gap_exports_vs_bop_pct"].median())}

    latest_baci = int(sen.dropna(subset=["baci_imports_usd"]).index.max())
    latest_ct = int(sen.dropna(subset=["comtrade_reported_imports_usd"]).index.max())

    facts = {
        "bop_years": [int(bop.index.min()), int(bop.index.max())],
        "imports_gap_bop_min": float(bop["gap_imports_vs_bop_pct"].min()),
        "imports_gap_bop_max": float(bop["gap_imports_vs_bop_pct"].max()),
        "imports_gap_bop_median": float(bop["gap_imports_vs_bop_pct"].median()),
        "imports_gap_bop_years_within_10": int((bop["gap_imports_vs_bop_pct"].abs() <= 10).sum()),
        "exports_gap_bop_min": float(bop["gap_exports_vs_bop_pct"].min()),
        "exports_gap_bop_max": float(bop["gap_exports_vs_bop_pct"].max()),
        "exports_gap_bop_median": float(bop["gap_exports_vs_bop_pct"].median()),
        "exports_gap_bop_years_within_10": int((bop["gap_exports_vs_bop_pct"].abs() <= 10).sum()),
        "n_bop_years": int(len(bop)),
        "imports_gap_wto_median": float(wto["gap_imports_vs_wto_pct"].median()),
        "imports_gap_wto_latest": float(wto["gap_imports_vs_wto_pct"].iloc[-1]),
        "imports_gap_comtrade": {str(int(y)): float(v) for y, v in ct["gap_imports_vs_comtrade_pct"].items()},
        "exports_gap_comtrade": {str(int(y)): float(v) for y, v in ct["gap_exports_vs_comtrade_pct"].items()},
        "latest_baci_year": latest_baci,
        "baci_imports_latest_bn": float(sen.loc[latest_baci, "baci_imports_usd"]) / BN,
        "wto_imports_latest_bn": float(sen.loc[latest_baci, "wdi_wto_merch_imports_usd"]) / BN,
        "baci_exports_latest_bn": float(sen.loc[latest_baci, "baci_exports_usd"]) / BN,
        "wto_exports_latest_bn": float(sen.loc[latest_baci, "wdi_wto_merch_exports_usd"]) / BN,
        "comtrade_latest_year": latest_ct,
        "comtrade_exports_latest_bn": float(sen.loc[latest_ct, "comtrade_reported_exports_usd"]) / BN,
        "comtrade_imports_latest_bn": float(sen.loc[latest_ct, "comtrade_reported_imports_usd"]) / BN,
        "wto_exports_comtrade_year_bn": float(sen.loc[latest_ct, "wdi_wto_merch_exports_usd"]) / BN if pd.notna(sen.loc[latest_ct, "wdi_wto_merch_exports_usd"]) else None,
        "wto_imports_comtrade_year_bn": float(sen.loc[latest_ct, "wdi_wto_merch_imports_usd"]) / BN if pd.notna(sen.loc[latest_ct, "wdi_wto_merch_imports_usd"]) else None,
        "peers_median_gaps": peers_med,
    }

    def ser(col: str, name: str) -> dict:
        s = sen.dropna(subset=[col])
        return {"name": name, "iso3": c.FOCUS, "x": s.index.astype(int).tolist(), "y": (s[col] / BN).tolist()}

    c.write_chart({
        "id": "s3-baci-vs-wdi",
        "title": f"Three measures of Senegal's goods trade: BACI vs WDI, {c.START_YEAR} to {latest_baci}",
        "type": "line",
        "x_label": "Year",
        "y_label": "Billion current US dollars",
        "units": "billion current USD",
        "data": {"series": [
            ser("baci_imports_usd", "Imports: BACI (partner-reconciled, FOB)"),
            ser("wdi_wto_merch_imports_usd", "Imports: WDI merchandise, customs basis (CIF)"),
            ser("wdi_bop_goods_imports_usd", "Imports: WDI balance of payments (FOB)"),
            ser("baci_exports_usd", "Exports: BACI (partner-reconciled, FOB)"),
            ser("wdi_wto_merch_exports_usd", "Exports: WDI merchandise, customs basis (FOB)"),
            ser("wdi_bop_goods_exports_usd", "Exports: WDI balance of payments (FOB)"),
        ]},
        "sources": [c.baci_source(), c.wdi_source("BM.GSR.MRCH.CD", "Goods imports, BoP"), c.wdi_source("BX.GSR.MRCH.CD", "Goods exports, BoP"),
                    c.wdi_source("TM.VAL.MRCH.CD.WT", "Merchandise imports, WTO basis"), c.wdi_source("TX.VAL.MRCH.CD.WT", "Merchandise exports, WTO basis"),
                    c.comtrade_source("T1.2_comtrade_preview_SEN_2024_TOTAL.json", "totals 2024")],
        "note": (f"Gap = BACI / WDI minus 1. Over {facts['bop_years'][0]} to {facts['bop_years'][1]}, BACI's Senegal imports were "
                 f"{c.fmt(facts['imports_gap_bop_min'])}% to {c.fmt(facts['imports_gap_bop_max'])}% above the WDI balance-of-payments figure "
                 f"(median {c.fmt(facts['imports_gap_bop_median'])}%), and exports ranged from {c.fmt(facts['exports_gap_bop_min'])}% to "
                 f"{c.fmt(facts['exports_gap_bop_max'])}% (median {c.fmt(facts['exports_gap_bop_median'])}%). BACI removes shipping and "
                 "insurance from import values, so valuation alone would make BACI smaller than Senegal's CIF customs figure, not larger. "
                 "The gap comes from partners reporting more shipped to Senegal than Senegal's customs record (the partner-by-partner "
                 "breakdown, computed in partners.py, is in chart s3-import-partners). Goods landing in Dakar for inland neighbours, "
                 "under-recorded imports and timing differences are "
                 "possible reasons, not findings. Peers show the same pattern on imports: median BACI vs BoP gaps "
                 + ", ".join(f"{cnames.get(i, i)} {c.fmt(v['imports_vs_bop_median'])}%" for i, v in peers_med.items()) + "."),
        "takeaway": (f"Senegal's trade has three official-looking sizes. In {latest_baci} BACI puts imports at "
                     f"{c.fmt(facts['baci_imports_latest_bn'])} billion USD against {c.fmt(facts['wto_imports_latest_bn'])} billion in Senegal's "
                     f"customs data ({c.fmt(facts['imports_gap_wto_latest'])}% higher), while exports differ less "
                     f"({c.fmt(facts['baci_exports_latest_bn'])} vs {c.fmt(facts['wto_exports_latest_bn'])} billion). So this section uses WDI for "
                     "levels (openness, balances) and BACI only for shares (products, partners)."),
        "rubric_rows": ["3.3", "3.4", "G1"],
        "script": SCRIPT,
    })

    c.write_facts("data_quality", facts)
    return facts


if __name__ == "__main__":
    f = main()
    print("data quality: import gap vs BoP", round(f["imports_gap_bop_min"], 1), "to", round(f["imports_gap_bop_max"], 1),
          "median", round(f["imports_gap_bop_median"], 1), "| exports", round(f["exports_gap_bop_min"], 1), "to",
          round(f["exports_gap_bop_max"], 1))
