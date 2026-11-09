"""One-off look at the GVC inputs before building charts. Prints only, writes nothing.

Run: .venv/bin/python analysis/s5/explore_inputs.py
"""
from __future__ import annotations

import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from common import (  # noqa: E402
    EORA_REAL, aggregate_codes, eora_country_year, load_country_year, load_regions, load_wb_country_year,
    load_wb_sector, load_forward_by_foreign_industry, ssa_codes, tiva_country_year, load_baci_hs2,
)


def main() -> None:
    reg = load_regions()
    econ = set(reg["iso3"])
    ssa = ssa_codes(reg)
    agg = aggregate_codes()

    cy = load_country_year()
    print("sources:", cy["source"].value_counts().to_dict())
    tiva = tiva_country_year()
    codes = sorted(tiva["iso3"].unique())
    print("TiVA economies:", len(codes))
    print("TiVA codes not in regions.csv economies:", [c for c in codes if c not in econ])
    print("TiVA codes that are WB aggregates:", [c for c in codes if c in agg])
    print("TiVA SSA economies:", sorted(c for c in codes if c in ssa))
    print("TiVA years:", tiva["year"].min(), tiva["year"].max())
    print("TiVA country names for SEN, CIV:", tiva[tiva["iso3"].isin(["SEN", "CIV"])]["country"].unique())
    print("TiVA data_status:", tiva["data_status"].unique())
    print("TiVA quality flags:", tiva["quality_flag"].dropna().unique()[:10])

    eora_all = eora_country_year(real_only=False)
    print("Eora economies:", eora_all["iso3"].nunique())
    ecodes = sorted(eora_all["iso3"].unique())
    print("Eora codes not in regions.csv economies:", [c for c in ecodes if c not in econ])
    print("Eora data_status by year:", eora_all.groupby("year")["data_status"].first().to_dict())
    eora = eora_country_year(real_only=True)
    print("Eora real years:", eora["year"].min(), eora["year"].max())
    blank = eora[eora["participation"].isna()]["iso3"].unique()
    print("Eora blank (excluded) economies:", sorted(blank))
    print("Eora quality flags:", eora["quality_flag"].dropna().unique()[:10])
    print("Eora SSA economies with data in last real year:",
          eora[(eora["year"] == eora["year"].max()) & eora["iso3"].isin(ssa) & eora["participation"].notna()]["iso3"].nunique())

    wb = load_wb_country_year()
    print("WB tables:", wb["wb_source_table"].value_counts().to_dict())
    sen = wb[(wb["iso3"] == "SEN")]
    print(sen.groupby("wb_source_table")["year"].agg(["min", "max"]))
    print("WB codes not in regions economies (tiva table):",
          sorted(set(wb[wb["wb_source_table"] == "tiva"]["iso3"]) - econ))
    print("WB quality flags:", wb["quality_flag"].dropna().unique()[:10])

    wbs = load_wb_sector()
    print("WB sector tables:", wbs["wb_source_table"].value_counts().to_dict())
    print("WB sector SEN tiva 2022 sect_group:", wbs[(wbs["iso3"] == "SEN") & (wbs["wb_source_table"] == "tiva") & (wbs["year"] == 2022)]["sect_group"].value_counts().to_dict())

    fwd = load_forward_by_foreign_industry()
    print("forward file levels:", fwd["industry_level"].unique())
    sen_f = fwd[(fwd["iso3"] == "SEN") & (fwd["year"] == fwd["year"].max()) & (fwd["industry_level"] == "base (TiVA 50 industries)")]
    print("SEN forward by foreign industry, sum of base shares:", sen_f["dvx_share_of_total_exports"].sum())
    print(sen_f.sort_values("dvx_share_of_total_exports", ascending=False).head(8)[["foreign_export_industry_code", "foreign_export_industry_name", "dvx_share_of_total_exports"]].to_string())

    baci = load_baci_hs2()
    print("BACI hs2 columns:", list(baci.columns), baci.dtypes.to_dict())
    print(baci.head(3).to_string())


if __name__ == "__main__":
    main()
