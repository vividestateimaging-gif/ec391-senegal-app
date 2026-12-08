# Chart file schema

One JSON file per chart or table in `charts/`, named `<section>-<short-name>.json` (e.g. `s4-rca-heatmap.json`).
`python3 scripts/validate_charts.py` checks every file. The app will not build if any file fails.

## Required fields

| Field | Type | Example |
|---|---|---|
| `id` | string, equals file name without `.json` | `"s3-openness"` |
| `section` | one of `1`..`7`, `9`, `gravity`, `home` | `"3"` |
| `title` | string | `"Trade openness, 2003-2023"` |
| `type` | `line`, `bar`, `stacked_bar`, `scatter`, `heatmap`, `radar`, `table`, `treemap` | `"line"` |
| `x_label` | string with units (not needed for `table`, `radar`, `treemap`) | `"Year"` |
| `y_label` | string with units (not needed for `table`, `radar`, `treemap`) | `"(Exports + Imports) / GDP, %"` |
| `units` | string | `"percent of GDP"` |
| `data` | object, see below | |
| `sources` | list of `{name, url, retrieved}`, `retrieved` as YYYY-MM-DD | `[{"name": "World Bank WDI, NE.TRD.GNFS.ZS", "url": "https://data.worldbank.org/indicator/NE.TRD.GNFS.ZS", "retrieved": "2026-11-10"}]` |
| `note` | string: footnote with definitions, formula, caveats | `"Openness = (X+M)/GDP. SSA = World Bank Sub-Saharan Africa aggregate."` |
| `takeaway` | string, one or two plain sentences | `"Senegal is more open than the regional average and..."` |
| `rubric_rows` | list of ids from `RUBRIC-CHECKLIST.md` | `["3.1"]` |
| `script` | path of the script that made it | `"analysis/s3/openness.py"` |

## Optional fields
`subtitle`, `peer_switcher` (true if the app should show the country dropdown), `year_slider` (true for the slider), `rank` (`{"global": 34, "global_n": 139, "regional": 5, "regional_n": 41, "year": 2023, "index": "LPI"}`).

Also optional (the app reads these): `data.zmid` (center a heatmap color scale, e.g. 1 for RCA), `x_scale` / `y_scale` set to `"log"` (e.g. the gravity scatter) and `mock: true` (test files only, never in `charts/`).

Retired: the pending-clearance field (a list of `DECISIONS.md` ids for a chart that rested on a source Ramondo had not cleared). The fallbacks became final on Tue Dec 8 2026 (`DECISIONS.md` C1 to C3), so no chart carries it and no chart may add it.

Conventions: every country series carries its `iso3`, so the peer switcher works. Ranks use 1 as best and always say "of N". Writers place a chart inside page text with a line `[[chart:<id>]]`.

## `data` shapes
- `line` / `bar` / `stacked_bar` / `scatter`: `{"series": [{"name": "Senegal", "iso3": "SEN", "x": [...], "y": [...]}]}` (scatter may add `"size"` and `"label"` lists)
- `heatmap`: `{"x": [...], "y": [...], "z": [[...]], "frames": {"2013": [[...]], "2023": [[...]]}}` (`frames` only with the year slider). Optional, when the colour scale is capped: `"z_cap": 5` (where the colour stops), `"text": [[...]]` (the true value of every cell, same shape as `z`, printed in the cell and the tooltip) and `"text_frames": {"2013": [[...]], ...}` (same keys as `frames`). `z` and `frames` then hold the capped values for colour only.
- `radar`: `{"axes": [...], "series": [{"name": ..., "iso3": ..., "values": [...]}]}`
- `table`: `{"columns": [...], "rows": [[...]]}`
- `treemap`: `{"labels": [...], "parents": [...], "values": [...]}`
