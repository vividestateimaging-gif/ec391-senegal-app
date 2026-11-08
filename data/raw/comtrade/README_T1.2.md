# data/raw/comtrade: files from task T1.2 (prefix `T1.2_`)

Other tasks also save Comtrade files in this folder. This note covers only the files whose names start with `T1.2_`.

**Source:** UN Comtrade (approved source), downloaded 2026-11-07 with curl, no API key, no sign-in.

- `T1.2_comtrade_preview_SEN_<year>_TOTAL.json` (2022, 2023, 2024, 2025): keyless public preview endpoint,
  `https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period=<year>&partnerCode=0&flowCode=X,M&cmdCode=TOTAL&includeDesc=true`.
  Senegal (code 686) as reporter, partner World, total exports and imports in US dollars (exports FOB, imports CIF).
- `T1.2_comtrade_preview_SEN_<year>_AG2.json` (2024, 2025): same endpoint with `cmdCode=AG2`, all HS 2-digit chapters.
- `T1.2_comtrade_preview_SEN_<year>_HS2709-2711_X.json` (2023, 2024, 2025): same endpoint, exports only, `cmdCode=2709,2710,2711`.
- `T1.2_comtrade_reference_H2.json`: UN Comtrade HS 2002 code list (chapter, heading and subheading names),
  `https://comtradeapi.un.org/files/v1/app/reference/H2.json`.

**Limits of the preview endpoint:** one period per call (a multi-year call returns the error "Maximum number of periods for preview is 1") and at most 500 records per call. Values for 2024 and 2025 are in HS 2022 (classification code H6).
