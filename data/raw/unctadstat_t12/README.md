# data/raw/unctadstat_t12 (task T1.2)

**Source:** UNCTADstat (approved source), classification document "UNCTAD product groups and composition (SITC Rev. 3)", generated 09 September 2026.
https://unctadstat.unctad.org/EN/Classifications/DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf
Downloaded 2026-11-07 with curl.

- `T1.2_unctadstat_DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf`: defines the UNCTAD product groups, for example All food items (SITC 0 + 1 + 22 + 4), Fuels (SITC 3), Ores and metals (SITC 27 + 28 + 68), Pearls, precious stones and non-monetary gold (SITC 667 + 971), Manufactured goods (SITC 5 to 8 less 667 and 68).

Used as the concept behind the `unctad_group_hs2_approx` and `commodity_or_manufacture` columns of `config/product_groups.csv`. The HS 2-digit version of these groups is our own approximation (UNCTAD defines them in SITC, not HS). Its known exceptions are listed in the notes column of that file.
Named `unctadstat_t12` so it does not clash with the `unctadstat` folder of the FDI task.
