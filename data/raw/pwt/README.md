# data/raw/pwt (task T1.1)

Penn World Table version 11.0, published 2025-10-07 by the Groningen Growth and Development Centre. 185 countries, 1950 to 2023. Licence CC BY 4.0. Cite: Feenstra, Robert C., Robert Inklaar and Marcel P. Timmer (2015), "The Next Generation of the Penn World Table", American Economic Review 105(10), 3150-3182, www.ggdc.net/pwt.
Downloaded 2026-11-07 by `python3 -I scripts/t11_macro_gov/pull_files.py`. No sign-in, registration or terms (direct file link).

## What is here
- `pwt110.xlsx` the official Excel file (sheets Info, Legend, Data). URL: `https://dataverse.nl/api/access/datafile/554105` (dataset DOI 10.34894/FABVLR, linked from https://www.rug.nl/ggdc/productivity/pwt/). The link redirects to a signed download on objectstore.surf.nl.
- `download_log.csv` URL, date, sha256, size.

## Things to know
- Money values are in million 2021 US$. `cn` (capital stock) and `cgdpo` are at current PPPs and are the right pair for comparing countries in one year. `rnna` and `rgdpna` are at constant national prices and are the right pair for change over time inside one country.
- Capital per worker in the clean file: `PWT.cn_per_emp` = cn / emp and `PWT.rnna_per_emp` = rnna / emp, where emp is persons engaged (millions). Both are in 2021 US$ per person engaged.
- PWT ends in 2023, so it does not show Senegal's oil years.
