# data/raw/comtrade: files added by T1.8 (case study scoping)

Downloaded 2026-11-07 from the UN Comtrade public preview API (`https://comtradeapi.un.org/public/v1/preview/C/A/HS`). No key. The preview allows one period per call and at most 500 records, which is why there is one file per year. Each `t18_*.json` holds `url` (the exact request) and `response` (the raw API reply). Values are `primaryValue` in current US dollars and `netWgt` in kilograms. Reporter 686 = Senegal, flow X = exports, partner 0 = World.

- `t18_sen_reporter_X_world_<year>.json`: HS 2709 (crude oil), 2710 (refined), 2711 (gas), 230120 (fishmeal), 0303 (frozen fish), 1504 (fish oils), TOTAL, for 2019, 2021 to 2025.
- `t18_sen_reporter_X_world_fishchapters_<year>.json`: HS 03, 16, 23, 2301, 1604, 0304, 0306, 0307.
- `t18_sen_reporter_X_partners_<hs>_<year>.json`: destinations of crude 2024 and 2025, LNG 2025, fishmeal 2024, frozen fish 2024 and 2025. Partner names are blank in the preview, map `partnerCode` with `t18_ref_partnerAreas.json`.
- `t18_sen_data_availability*.json`: which periods Senegal has reported (annual 1996 to 2025, monthly only to April 2022).

Files prefixed `T1.2_` belong to the trade data agent, not to T1.8.
