# Setup check (S5), Sun Nov 8 2026

Run by Claude Code on Cayden's Mac during setup (S2 to S6). Result: **pass**, with two small data notes for Wave 2.

## Environment

| Item | Result |
|---|---|
| Claude Code | 2.1.303 |
| Python | 3.9.6 (macOS system `python3`, the only Python on this Mac) |
| `.venv` | Created. `requirements.txt` installs cleanly and is now pinned to the installed versions |
| Node / npm | v24.21.0 / 11.19.0 |
| gh | 2.101.0, logged in as `vividestateimaging-gif` |
| Git | First commit `ccdb59d`, pushed to the private repo https://github.com/vividestateimaging-gif/ec391-senegal-app |

**Use `.venv/bin/python` for analysis code.** The system `python3` has no pandas. It still runs `scripts/validate_charts.py` and `queue/queue_status.py`, which use only the standard library.

## App build and chart validator

- `cd app && npm install && npm run build` passes. The prebuild step runs the validator and copies data into `app/public/data/`.
- `python3 scripts/validate_charts.py` exits 0 with "No chart files yet", which is expected before Wave 2.
- npm skipped the `fsevents` install script. That only affects file watching in `npm run dev`, not the build.
- `pdftotext` (poppler) is not installed and there is no Homebrew. It is only needed to re-run the BCEAO PDF cleaners. `pypdf` and `pdfplumber` in the venv can read PDFs instead.

## Every data file named in WORKFLOW.md section 3

51 files load: 48 from `data/clean/`, plus `config/product_groups.csv` and the three `t18_*` files T2.9 reads. Files without an `iso3` column show "-" for SEN rows. `regions.csv` was read with `keep_default_na=False`, and Namibia's code `NA` survives.

| File | Rows | Cols | SEN rows | Years | Read by |
|---|---:|---:|---:|---|---|
| trade_world_hs2.parquet | 443,509 | 8 | - | 2002-2024 | T2.5 |
| trade_world_hs4.parquet | 246,670 | 9 | - | 2002-2024 | T2.5 |
| trade_world_hs2_world_totals.csv | 2,208 | 4 | - | 2002-2024 | T2.5 |
| config/product_groups.csv | 96 | 11 | - | - | T2.5, T2.3 |
| macro_pwt.csv | 110,796 | 8 | 704 | 1960-2023 | T2.5 |
| macro_resources.csv | 26,736 | 8 | 132 | 2000-2021 | T2.5 |
| macro_social.csv | 30,558 | 8 | 165 | 2000-2025 | T2.5, T2.1 |
| trade_sen_partner_year.csv | 3,959 | 7 | - | 2002-2024 | T2.4, T2.3 |
| trade_bilateral_totals.parquet | 691,915 | 9 | - | 2002-2024 | T2.4 |
| macro_gdp.csv | 42,930 | 8 | 208 | 2000-2025 | T2.4, T2.2, T2.7 |
| regions.csv | 306 | 13 | 1 | - | T2.4, T2.2, T2.1 |
| trade_partner_capitals.csv | 238 | 22 | 1 | - | T2.4 |
| policy_agreements_dyads_sen.csv | 319 | 13 | - | - | T2.4 |
| macro_trade.csv | 65,933 | 8 | 350 | 2000-2025 | T2.3 |
| trade_sen_hs6.parquet | 1,106,406 | 10 | - | 2002-2024 | T2.3 |
| trade_peers_totals.csv | 5,167 | 9 | - | 2002-2024 | T2.3 |
| trade_sen_baci_vs_wdi.csv | 120 | 16 | - | 2002-2025 | T2.3 |
| trade_sen_comtrade_preview.csv | 693 | 16 | 693 | 2022-2025 | T2.3, T2.9 |
| trade_sen_fuels_hs27.csv | 145 | 9 | - | 2002-2025 | T2.3, T2.9 |
| gvc_country_year.csv | 7,692 | 17 | 57 | 1990-2022 | T2.6 |
| gvc_sector.csv | 20,790 | 15 | 2,238 | 1995-2022 | T2.6 |
| gvc_wb_country_year.csv | 10,813 | 22 | 54 | 1965-2024 | T2.6 |
| gvc_wb_sector.csv | 41,620 | 24 | 2,076 | 1990-2022 | T2.6 |
| gvc_export_crosscheck.csv | 514 | 7 | 57 | 1990-2022 | T2.6 |
| macro_poverty.csv | 7,364 | 8 | 20 | 2000-2025 | T2.2 |
| gov_wgi.csv | 67,364 | 8 | 324 | 1996-2025 | T2.2 |
| gov_cpi.csv | 14,964 | 8 | 84 | 2012-2025 | T2.2 |
| gov_lpi.csv | 19,205 | 8 | 110 | 2007-2023 | T2.2 |
| gov_bready.csv | 1,600 | 8 | 16 | 2025 | T2.2 |
| gov_doing_business.csv | 2,473 | 8 | 13 | 2014-2019 | T2.2 |
| t16_sen_longrun_wdi.csv | 66 | 13 | 66 | 1960-2025 | T2.1 |
| t16_timeline_events.csv | 12 | 14 | - | 1960-2025 | T2.1 |
| macro_hdi.csv | 35,799 | 8 | 185 | 1990-2023 | T2.1 |
| fdi_flows_stocks.csv | 141,064 | 10 | 576 | 1990-2025 | T2.7 |
| fdi_components.csv | 7,576 | 8 | 700 | 1974-2025 | T2.7 |
| fdi_by_source.csv | 32,510 | 12 | 7,437 | 2001-2024 | T2.7 |
| fdi_by_sector.csv | 9 | 8 | 9 | 2023-2024 | T2.7 |
| fdi_greenfield_ma.csv | 55,020 | 8 | 236 | 1990-2025 | T2.7 |
| policy_tariffs.csv | 12,957 | 13 | 278 | 2023-2025 | T2.8 |
| policy_tariffs_freqdist.csv | 810 | 11 | 54 | 2023-2025 | T2.8 |
| policy_tariffs_duties_faced.csv | 150 | 17 | 10 | 2023-2024 | T2.8 |
| policy_agreements.csv | 31 | 38 | - | - | T2.8 |
| policy_blocs.csv | 64 | 13 | 5 | - | T2.8 |
| policy_ntm.csv | 337 | 12 | 117 | - | T2.8 |
| policy_bits.csv | 44 | 10 | - | - | T2.8 |
| t18_case_study_quick_metrics.csv | 239 | 6 | - | 2010-2025 | T2.9 |
| t18_imf_datamapper_checks.csv | 118,021 | 6 | 662 | 1962-2031 | T2.9 |
| t18_wdi_casestudy_checks.csv | 7,038 | 6 | 722 | 2000-2025 | T2.9 |
| policy_national_bceao.csv | 516 | 12 | - | 2019-2025 | T2.9 |
| policy_case_facts.csv | 34 | 9 | - | - | T2.9 |
| macro_prices.csv | 12,541 | 8 | 52 | 2000-2025 | T2.9 |

Not checked here because no task reads it yet: `data/clean/ansd_bmsce_monthly.csv`. D-ANSD creates it.

Other inputs named in section 3 are present and non-empty: `research/profile-brief.md`, `research/policy-brief.md`, `research/policy-sources.md`, `research/case-study-options.md`, `reviews/wave1/T1.3.md`, `reviews/wave1/T1.4.md`, `data/raw/imf/datamapper/` (21 files). `config/peers.json` and `config/class_links.json` (38 links) parse as JSON.

## Notes for Wave 2

1. **The six `gvc_*` clean files have no row in `data/MANIFEST.csv`.** T1.3 logged its raw files (with URLs and checksums) but not the clean files it built from them. Every other Wave 1 task logged both. The raw sources are listed, so the chain back to a download still holds. T2.6 should add a manifest row for each clean file it uses (`gvc_country_year.csv`, `gvc_sector.csv`, `gvc_wb_country_year.csv`, `gvc_wb_sector.csv`, `gvc_export_crosscheck.csv`, `gvc_tiva_forward_by_foreign_industry.csv`).
2. **Four raw files in the manifest are not on the Mac**, all git-ignored bulk downloads whose clean files exist: `data/raw/baci/BACI_HS02_V202601.zip`, `data/raw/wits_gvc/gvc_trade.zip`, `data/raw/wits_gvc/gvc-output.zip` and `data/raw/unctadstat/US_FdiFlowsStock.csv.7z`. CLAUDE.md mentions the first three. The UNCTADstat file is the same case. Re-download from the manifest URL only to re-run its cleaner.
3. Some raw PDFs over 5 MB are kept out of git on purpose by `.gitignore` files that Wave 1 left in `data/raw/worldbank/T1.6/` and `data/raw/bceao/T1.6/`. They are on the Mac and their checksums are in the manifest.

## Unattended run (S6)

- `queue/run_queue.sh` flags checked against Claude Code 2.1.303. `-p`, `--model`, `--permission-mode acceptEdits`, `--allowedTools` and the model id `claude-opus-5-5` are all valid. The script now also passes `--effort max` and `--permission-prompts none`, uses the current tool names (`Agent`, not `Task`, and no `TodoWrite`), allows `vercel` for the deploy, and puts `.venv/bin` first on the PATH.
- Headless tests on Nov 8 (Haiku, the queue's own flags): the class-folder Read rule works with no permission denial, both hooks log in `-p` runs, and the `number-verifier` write guard blocked `touch charts/guard-test.json`.
- The tests found one bug in the prompt-log hook, now fixed: finished subagents' results were logged as human prompts (`reviews/ai-checks/S4.md`).
- `python3 queue/queue_status.py` prints READY. gh is logged in. Vercel CLI 65.12.1 is installed and logged in as `ckhullar-6969` (Cayden signed in through the browser on Nov 8).
