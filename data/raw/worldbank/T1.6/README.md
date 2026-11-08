# data/raw/worldbank/T1.6

World Bank documents and data downloaded on 2026-11-07 by task T1.6 (country profile research brief).
All were fetched with a plain HTTPS GET (curl, browser user agent). No sign-in, key or terms were needed.
Files are untouched. Only the file names were changed to describe the content.
Each file's URL, download date, size and SHA-256 are in `data/manifest/T1.6.csv`.
PDFs over 5 MB are git-ignored (see `.gitignore` here) but kept in the folder.

| File | What it is | How obtained |
|---|---|---|
| `wb_senegal_country_overview.html` | World Bank Senegal country overview page (undated, mentions data as of Aug 2026) | GET https://www.worldbank.org/en/country/senegal/overview |
| `wb_mpo_ssa_landing_page.html` | Macro Poverty Outlook page for Sub-Saharan Africa, current edition. Lists 47 country PDFs and no Senegal PDF | GET https://www.worldbank.org/en/publication/macro-poverty-outlook/mpo_ssa |
| `wb_mpo_ssa_2024_04.pdf` | MPO April 2024, Africa volume. Senegal on PDF pages 76 to 77 | GET https://thedocs.worldbank.org/en/doc/77351105a334213c64122e44c2efe523-0500072021/related/mpo-sm24-ssa.pdf |
| `wb_mpo_ssa_2024_10.pdf` | MPO October 2024, Africa volume. Has no Senegal page | same path, `mpo-am24-ssa.pdf` |
| `wb_mpo_ssa_2025_04.pdf` | MPO April 2025. Senegal on PDF pages 76 to 77 | same path, `mpo-sm25-ssa.pdf` |
| `wb_mpo_ssa_2025_10.pdf` | MPO October 2025. Senegal on PDF pages 76 to 77 | same path, `mpo-am25-ssa.pdf` |
| `wb_mpo_ssa_2026_04.pdf` | MPO April 2026. Senegal on PDF pages 76 to 77 | same path, `mpo-sm26-ssa.pdf` |
| `wb_cpf_fy20_24.pdf` | Senegal Country Partnership Framework FY20 to FY24 (Feb 2020) | GET https://documents.worldbank.org/curated/en/608781583719225540/pdf/Senegal-Country-Partnership-Framework-for-the-Period-FY20-FY24.pdf |
| `wb_ieg_senegal_1960_87.pdf` | OED evaluation "The World Bank and Senegal, 1960-87" (1989), scanned with OCR | GET https://documents.worldbank.org/curated/en/922521533559327885/pdf/The-World-Bank-and-Senegal-1960-87.pdf |
| `wb_ieg_cae_2006.pdf` | IEG Senegal Country Assistance Evaluation (2006), scanned with OCR | GET https://documents.worldbank.org/curated/en/254461468166495238/pdf/36286.pdf |
| `wb_hipc_completion_point_2004.pdf` | IMF and IDA, Enhanced HIPC Initiative Completion Point Document for Senegal (26 Mar 2004) | GET https://documents.worldbank.org/curated/en/689861583773296443/pdf/Senegal-Enhanced-Heavily-Indebted-Poor-Countries-HIPC-Debt-Initiative.pdf |
| `wb_per_2012_fr.pdf` | Public Expenditure Review, June 2012 (French) | GET https://documents.worldbank.org/curated/en/258991468113966189/pdf/AAA820P107289000nal000Juin020120pdf.pdf |
| `wb_seu_2024_06.pdf` | Senegal Economic Update, June 2024 ("Seizing the Opportunity") | GET https://documents.worldbank.org/curated/en/099061024131035071/pdf/P500482184b7e40001a04f1cd9ea436625f.pdf |
| `wb_pid_p510613_2025_04.pdf` | Program Information Document, Public Financial and Debt Management and Digitalization Program P510613 (23 Apr 2025) | GET https://documents1.worldbank.org/curated/en/099042325235030909/pdf/P510613-fcae79c4-b620-4afd-9748-dd77bfd9581b.pdf |
| `wb_sal1_news_release_1980.pdf` | World Bank News Release No. 81/39, 22 Dec 1980, first structural adjustment loan and credit | GET https://documents.worldbank.org/curated/en/882201603900528809/pdf/Announcement-of-Senegal-to-Receive-Thirty-Million-US-Dollars-Loan-from-the-World-Bank-and-Thirty-Million-US-Dollars-from-IDA-for-Structural-Adjustment-on-December-22-1980.pdf |
| `wb_projects_api_SN.json` | World Bank Projects API, all 216 Senegal projects with approval dates | GET https://search.worldbank.org/api/v2/projects?format=json&countrycode_exact=SN&rows=500&fl=id,project_name,boardapprovaldate,closingdate,lendinginstr,totalamt,status,url&os=0 |
| `wb_oghist_income_class.xlsx` | World Bank historical income classifications FY89 to FY25 | GET https://datacatalogfiles.worldbank.org/ddh-published/0037712/DR0090754/OGHIST.xlsx |

Checked and not available on 2026-11-07:
- MPO October 2026 for Senegal: https://thedocs.worldbank.org/en/doc/bae48ff2fefc5a869546775b3f010735-0500062021/related/mpo-sen.pdf returned 404.
- Compiled MPO October 2026 Africa volume (`mpo-am26-ssa.pdf` at the path above) returned 404.

Text for checking is extracted on the fly by `scripts/t16_profile_data.py` (pypdf). Nothing here is edited.
