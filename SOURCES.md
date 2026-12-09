# Sources

Her rule: use only sources approved in class or pre-cleared with her. When in doubt, ask.
Agents may only pull from the **Approved** list. Anything else goes under **Needs clearance** and waits.

## Approved (from her guidelines, Oct 15)

| Source | Where | Use for |
|---|---|---|
| World Bank WDI | data.worldbank.org, API: api.worldbank.org/v2 | GDP, poverty, Gini, openness, FDI % GDP, LPI, resource rents |
| World Bank Governance Indicators (WGI) | info.worldbank.org/governance/wgi (also WDI API source 3) | Six governance dimensions |
| World Bank B-READY / Doing Business (legacy) | worldbank.org | Business climate rank and score |
| World Bank Logistics Performance Index | via WDI | Logistics |
| Transparency International CPI | transparency.org, files on transparencycdn.org | Corruption rank and trend (2012 onward only) |
| UNDP Human Development Index | named in her section 1 | HDI, education |
| IMF WEO and BOP (incl. CDIS for FDI by source) | imf.org/en/data | Current account, FDI by partner, real exchange rate |
| OECD Statistics, OECD TiVA, OECD FDI Statistics | stats.oecd.org / sdmx.oecd.org | Value-added trade, GVC |
| UNCTADstat | unctadstat.unctad.org | FDI flows and stocks, trade |
| UNCTAD Investment Policy Hub (IIA Navigator) | investmentpolicy.unctad.org | Bilateral investment treaties (blocks automated access, save by hand) |
| WTO RTA database, WTO documents (Trade Policy Reviews) | rtais.wto.org, docs.wto.org | Agreements, 2017 Trade Policy Review |
| UNCTAD World Investment Report | unctad.org | Greenfield and M&A |
| UNCTAD TRAINS / WITS NTMs | wits.worldbank.org | Non-tariff measures |
| WTO Data Portal, tariff database, IDB | data.wto.org | Tariffs, MFN, peaks |
| DESTA (Design of Trade Agreements) | designoftradeagreements.org | PTAs and their scope |
| UN Comtrade / WITS | comtrade.un.org (API: comtradeapi.un.org, the same source's data service), wits.worldbank.org | Bilateral trade at HS6 |
| CEPII BACI | cepii.fr | Clean bilateral trade at HS6 for RCA and gravity |
| Observatory of Economic Complexity | oec.world | Cross-check RCA and ECI only. Never copy its charts |
| Penn World Tables | rug.nl/ggdc, file hosted on dataverse.nl | Long-run real GDP, capital stock (K/L). Cite Feenstra, Inklaar and Timmer (2015) |
| WIOD, Eora MRIO, UNCTAD-Eora GVC | wiod.org, worldmrio.com | GVC participation |
| World Bank GVC indicators | worldbank.org | GVC |
| fDi Markets | fdimarkets.com | Greenfield (paywalled, likely skip) |
| Local / national sources | ANSD (Senegal statistics office), BCEAO (central bank of WAEMU) | Recent GDP, trade, FDI not yet in WB/IMF |

## Not cleared, fallbacks final (Tue Dec 8, 2026)

Ramondo did not answer these, so the fallbacks are final as of Tue Dec 8 (G3.13, applied by Cayden's note, DECISIONS.md C1 to C3). The site does not rely on the sources in the first column. It uses the fallback in the last column.

| Source | Why we wanted it | Fallback (final) |
|---|---|---|
| CEPII Gravity dataset | Distance, common language, colonial ties for the gravity regression | Distances computed from World Bank capital coordinates (14 partners without coordinates dropped, 0.15% of trade). No language dummy, since no approved file lists official languages. The France colonial dummy comes from two World Bank documents (Country Partnership Framework FY20-24, IEG Country Assistance Evaluation 2006). Corrected Dec 8: this cell used to say "language and colony dummies coded from WDI country metadata and her lecture", which the gravity script never did |
| ECOWAS Commission (ecowas.int) | Exact dates of the AES exit, Guinea-Bissau suspension, Guinea reintegration | BCEAO chronology for the 29 Jan 2025 exit. Leave the suspensions out |
| African Union and AfCFTA Secretariat (au.int, au-afcfta.org) | Senegal's AfCFTA ratification date and trading status | WTO RTA database (in force 30 May 2019, Senegal is a party). The ratification date and trading status were cut, then restored with a label (see Exception below). The IMF's 2025 WAEMU paper does not cover them |
| USTR and Federal Register (ustr.gov, govinfo.gov) | AGOA extension to 2028 and 2026 eligibility | WTO preference database (Senegal is an AGOA beneficiary, no end date). AGOA's end date restored from Public Law 119-103 on govinfo.gov, with a label (see Exception below) |
| Senegal's Journal officiel via FAOLEX (faolex.fao.org) | SEZ law terms (2017) | 2017 WTO Trade Policy Review description of the SEZ law. The 3% domestic-sales tax and approval withdrawal from Law 2017-07 were cut, then restored with a label (see Exception below) |
| Poverty line choice | Her guideline says $2.15, the World Bank moved to $3.00 in 2025 | Show both, clearly labeled |

### Exception (Cayden, Tue Dec 8, 5:19pm ET, DECISIONS.md R1 to R3)

Three section 7 facts come back from official texts, each labeled "(official text, outside the course's approved source list)" where it appears: Senegal's AfCFTA status (AU and AfCFTA Secretariat, only if no IMF, World Bank or WTO document supports it), AGOA's end date of 31 Dec 2028 (Public Law 119-103, on congress.gov or govinfo.gov), and Law 2017-07's zone tax and approval withdrawal (Journal officiel via FAOLEX). Dates and legal terms only. No number or chart value depends on them. Every other row above stays as its fallback.

## Not used (dropped at Gate 1)
- WCO HS 2002 table (use WITS section names instead)
- Natural Earth (was only a coordinate check)
- Any news source (news only helped find official documents)

## Never
- Charts or tables copied from any site (rebuild from raw data)
- Wikipedia as a cited source
- Any number an AI states without a raw file behind it
