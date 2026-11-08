# BCEAO balance of payments reports for Senegal (T1.4)

Annual reports "Balance des paiements et position exterieure globale du Senegal" from the BCEAO publications page https://www.bceao.int/fr/publications/balance-des-paiements (French, amounts in CFA francs, XOF). Downloaded 2026-11-07 by `scripts/t14_fdi/pull_fdi.py`. Exact URLs and checksums are in `data/manifest/T1.4.csv`.

- `bceao_bdp_peg_senegal_2024.pdf` (posted 1 Sept 2026): used for the 2024 net FDI inflows by sector (PDF page 44, printed page 27) and the annex tables for direct investment flows 2023-2024 and the end-2023 and end-2024 positions (PDF pages 56, 57, 64).
- `bceao_bdp_peg_senegal_2019.pdf`, `_2020.pdf`, `_2021.pdf`, `_2022.pdf`: used for BCEAO's explanation of FDI each year (debt-financed oil and gas projects). Their numbers are not copied into clean files because IMF BOP has the same years in USD.
- The 2023 report page exists on the BCEAO site but has no file attached. The BCEAO statistical database (edenpub.bceao.int) failed TLS verification through this session's proxy and was not used.
