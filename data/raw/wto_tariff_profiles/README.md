# WTO World Tariff Profiles 2026 (T1.5)
Downloaded 2026-11-07 with curl, no login. Keyless public files on wto.org.
- `<ISO2>_e.pdf`: one-page tariff profile for each ECOWAS/WAEMU member (SN, CI, GH, ML, BJ, BF, GW, NE, TG, CV, GM, GN, LR, NG, SL). URL pattern: https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/<ISO2>_e.pdf
- `TariffProfilesSummary_E.zip`: summary tariff tables for all WTO members (all products, ag, non-ag). https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TariffProfilesSummary_E.zip
- `TradeSummary_E.zip`: summary trade tables (imports, trade-weighted MFN average, duty-free imports, tariffs faced). https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TradeSummary_E.zip
- `TariffProfileTechnicalNotes_E.htm`: definitions.
MFN applied year is 2025 for most members (Nigeria 2024). ttd.wto.org and data.wto.org returned 403 (Azure gateway) from this environment, so these files are the keyless route.
Cleaned by `scripts/t15_policy/clean_wto_tariffs.py`.
