# data/raw/wits (task T1.2)

**Source:** World Integrated Trade Solution (WITS, World Bank), approved source. Downloaded 2026-11-07 with curl, no sign-in.

- `T1.2_wits_product_metadata_page.html`: https://wits.worldbank.org/Product-Metadata.aspx?lang=en, the page that documents the WITS product groups.
- `T1.2_wits_ProductMetadataforSector.xlsx`: https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx. The "HS 1988/92 Sector" groups (16 groups such as Animal 01-05, Fuels 27, Mach and Elec 84-85) with the HS chapters in each.
- `T1.2_wits_ProductMetadataforSITCRev2.xlsx`: https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSITCRev2.xlsx. The WITS SITC Rev. 2 groups (kept for reference, not used in the mapping).

Used by `scripts/t12_trade/build_product_groups.py` for the `wits_sector` column of `config/product_groups.csv`.
