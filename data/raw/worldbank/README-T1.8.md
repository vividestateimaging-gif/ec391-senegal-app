# data/raw/worldbank: files added by T1.8 (case study scoping)

Downloaded 2026-11-07 with plain HTTP GET from the World Bank API and the World Bank documents server. No login or key. Files are untouched.

- `wdi_<indicator>_2000-2025.json`: one file per WDI indicator, raw API response for SEN, CIV, GHA, MLI, MRT, NGA, SSF, EMU, FRA, WLD, years 2000 to 2025. Pulled by the scratch script `pull_wdi.py` (kept in the T1.8 report). 31 indicators covering fuel and food trade shares, resource rents, inflation and CPI, REER, exchange rate, exports, current account, FDI, GDP, sector value added, revenue, fisheries production, undernourishment and food imports.
- `docs/WB_MPO_Senegal_April2026.pdf` and `docs/WB_MPO_Senegal_April2024.pdf`: Macro Poverty Outlook briefs for Senegal (2 pages each).

Known gaps found: `PX.REX.REER` (real effective exchange rate) has no Senegal values at all. Resource rents (`NY.GDP.*.RT.ZS`) stop at 2021. `BN.CAB.XOKA.GD.ZS` stops at 2023. `BX.KLT.DINV.WD.GD.ZS` shows 0.1% of GDP for 2025, far from the IMF figure of 3.3%, so treat the WDI 2025 FDI value as preliminary.
