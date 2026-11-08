# Case study options for Senegal (T1.8, Wave 1)

Written 2026-11-07 by the case-study-lead agent for GATE 1 and Packet 1. Every number below is in `data/clean/t18_case_study_quick_metrics.csv`, and each row of that file names the raw file it came from. Raw files are listed in `data/manifest/T1.8.csv`. Page numbers refer to the printed page of each PDF unless marked "pdf p.".

## 1. Bottom line

**Recommend Option A: the start of offshore oil and gas production (Sangomar, June 2024, and GTA, December 2024) and the risk of Dutch disease under the CFA franc peg.**

Why, in four lines:
- Every key fact can be verified from approved sources (BCEAO, IMF, World Bank, UN Comtrade). Option B cannot clear that bar after 2017.
- The data already shows the shock. Crude oil and gas went from 0.6% of Senegal's exports in 2023 to 28.5% in 2025. Senegal has reported 2025 trade data to UN Comtrade, so we are not stuck with 2024.
- The peg gives us a real analytical twist that ties to her material on the real exchange rate, comparative advantage and factor endowments. The early numbers are interesting: a real appreciation happened, but it came through the euro, not through Senegalese prices. That is a finding, not a filler.
- Honest framing works. "Early evidence and risks to watch" is the truth and it still makes a strong page.

**Fallback: Option B, the EU fisheries agreement and the fishmeal debate.** Use it only if Ramondo clears EU Commission and FAO sources, because the facts after 2017 (the 2019 protocol, its end in late 2024, the fishmeal plants) are not in any approved source I could find. Even then it would be the weaker case on data.

Scores against her rubric line (details in section 5): Option A 4.4 out of 5, Option B 2.9 out of 5.

## 2. What I checked and what was reachable

| Source | Reachable from this session | Used for |
|---|---|---|
| World Bank WDI API, World Bank documents server | Yes | 31 indicators for Senegal and peers, Macro Poverty Outlook April 2024 and April 2026 |
| IMF DataMapper API (WEO Oct 2026, AFR Regional Economic Outlook Oct 2026) | Yes | Real effective exchange rate, non-oil growth, current account, debt, inflation |
| IMF press releases and Country Reports (imf.org) | Yes | Dates, program facts, 2019 oil and gas chapter, 2023 external sector assessment |
| IMF SDMX data service (dataservices.imf.org) | No, proxy returned 502 | Not needed, the DataMapper covered it |
| UN Comtrade public preview API (no key) | Yes, one year per call, 500 records max | Senegal's exports by HS code and destination, 2019 to 2025 |
| WTO (wto.org) | Yes | Fisheries Subsidies Agreement acceptances, 2017 Trade Policy Review of Senegal |
| BCEAO main site (bceao.int, cofeb.bceao.int) | Yes | Senegal balance of payments 2024, WAEMU monetary policy report, WAEMU trade report 2024, CFA franc history |
| BCEAO data portal (edenpub.bceao.int) | No, TLS failure | Would hold monthly and quarterly series |
| ANSD (ansd.sn) | No, proxy refused with 502 | Monthly trade notes, quarterly GDP. Cayden may be able to reach it from his Mac |
| CEPII BACI | Yes (T1.2 is downloading it) | Not processed here, by design |

Not approved and not used: EU Commission fisheries pages, FAO FishStat, company announcements (Woodside, bp, Kosmos), news sites. Where a fact would need them, I say so.

## 3. Option A: oil and gas start-up and Dutch disease under the peg

### 3.1 The story in plain English

Senegal found oil in 2014 (the SNE field, now called Sangomar) and gas in 2015 and 2016 (Greater Tortue Ahmeyim, GTA, on the border with Mauritania and shared with it). The IMF put the discoveries at about 1 billion barrels of oil and 40 trillion cubic feet of gas, most of the gas shared with Mauritania, and expected production from 2022. Production slipped twice. By late 2023 the IMF expected it in the second half of 2024. It came on time: Sangomar's first oil was 11 June 2024 and GTA's first well opened on 31 December 2024. 2025 was the first full year of oil.

The economy felt it fast. Senegal's merchandise exports rose from 5.3 billion dollars in 2023 to 6.3 billion in 2024 and 10.0 billion in 2025. Crude oil and gas were 0.6% of exports in 2023, 12.3% in 2024 and 28.5% in 2025. Real GDP grew 6.5% in 2024 and 6.7% in 2025, but growth outside hydrocarbons was only 3.0% and 2.2%. The current account deficit, which had reached almost 20% of GDP in 2022 and 2023 while the platforms were being built, shrank to 11.5% in 2024 and 1.2% in 2025 on IMF numbers.

The twist is the currency. The CFA franc has been fixed at 655.957 per euro since 1 January 1999. A country that strikes oil usually sees its currency strengthen, which makes its other exports dearer abroad. Senegal's currency cannot strengthen on its own. So if oil hurts Senegal's other exporters, it has to do it through prices at home rising faster than prices abroad.

A second twist is timing. The oil arrived into a debt crisis. In 2025 an audit found that public debt had been under-reported for 2019 to 2023. The IMF now puts central government debt at 111.0% of GDP at end-2023 and 118.8% at end-2024 on the revised figures, and the IMF program went off track. A new program was agreed at staff level on 1 September 2026. So the first oil money met a government that had already borrowed against it. That is part of the case study, not a side note.

### 3.2 Verified facts and exactly where they sit

| Fact | Source and location |
|---|---|
| Oil found in SNE and FAN wells in 2014, gas in GTA in 2016. About 1 billion barrels and 40 Tcf found 2014 to 2017 | IMF Country Report 19/28, Selected Issues, p.4 (para 1) and p.7 (para 8, Table 1). File `data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf` |
| GTA shared with Mauritania, 50-50 initial split. SNE production was expected 2021-22, GTA gas 2022 | Same report, p.7 (paras 9 and 10) |
| IMF pre-production projection: hydrocarbons 4.6 to 6.4% of GDP, hydrocarbon exports 5.8 to 7.3% of GDP, hydrocarbon fiscal revenue 0.5 to 1.6% of GDP | Same report, Table 3, p.11 |
| Production postponed to the second half of 2024 | IMF Country Report 23/435, p.7, para 12 and Text Figure 4 on p.8. File `CR23-435_2023-12_senegal_first-reviews.pdf` |
| Sangomar First Oil 11 June 2024. GTA first well opened 31 December 2024 | BCEAO, Balance des paiements et position exterieure globale du Senegal 2024, printed p.6 ("le Senegal a officiellement integre le groupe des pays producteurs de petrole depuis le 11 juin 2024") and Box 3, p.8. File `data/raw/bceao/t18_BCEAO_BdP_PEG_Senegal_2024.pdf` |
| Petroleum exports rose from 692.4 to 1,285.8 billion CFA francs in 2024 (+85.7%). Crude by volume went 65.0% to China, 16.2% Italy, 9.0% Netherlands, 8.3% Spain | Same BCEAO report, p.13 and Graphique 14 |
| Crude oil exports in customs data: 0 (2019 to 2021), 1.4 (2022), 15.6 (2023), 471.6 billion CFA francs (2024) | BCEAO, Rapport sur le commerce exterieur de l'UEMOA 2024, Table A.43, pdf pp.97-98. File `t18_BCEAO_Rapport_commerce_exterieur_UEMOA_2024.pdf` |
| 2024 current account deficit 11.3% of GDP. FDI inflows fell to 1,963.1 from 2,862.6 billion CFA francs as Sangomar project debt started to be repaid | Same BCEAO BOP report, summary paras 8 and 15 (pdf pp.16-17) |
| Local content law n°2019-04. Sangomar and GTA generated about 864 billion CFA francs of local spending, near 4.0% of GDP | Same BCEAO BOP report, Box 3, p.8 |
| Q1 2025 growth 12.1% year on year "following the start of production at the Sangomar and GTA fields", non-hydrocarbon growth 3.1% | IMF press release 25/282, 26 Aug 2025. File `data/raw/imf/press/pr25282_2025-08-26_staff-visit-senegal.html` |
| 2025 growth 6.7% "as oil production entered its first full year", non-hydrocarbon growth 2.2%, inflation 1.4%. New 36-month ECF of about 2.2 billion dollars agreed at staff level | IMF press release 26/282, 1 Sept 2026. File `pr26282_2026-09-01_sla-ecf-senegal.html` |
| Debt revised to 111.0% of GDP at end-2023 and 118.8% at end-2024. Court of Auditors report published 12 Feb 2025 | IMF press release 25/282 |
| CFA franc devalued 12 Jan 1994, pegged to the euro at 655.957 since 1 Jan 1999 | BCEAO, Histoire du franc CFA. File `data/raw/bceao/t18_bceao_histoire-du-franc-cfa.html` |
| REER fell 9.7% in 2022 because the euro fell against the dollar. Oil project imports were 1.7% of GDP in goods and 5.2% in services in 2022 | IMF Country Report 23/250, pp.44-45. File `CR23-250_2023-07_senegal_program-request.pdf` |
| 2022 hydrocarbon revenue law: a stabilization fund and an intergenerational fund, at least 10% of oil and gas revenue to the latter each year. Fiscal rule on the non-hydrocarbon primary balance | Same report, Annex IV, p.50, and p.12 |
| WAEMU real effective exchange rate up 12.8% year on year in Q2 2024, nominal effective rate up 17.0%, CFA franc up 177.1% against the naira, inflation gap of 4.2 points in WAEMU's favor | BCEAO, Rapport sur la politique monetaire dans l'UMOA, Sept 2024, pp.36-37 and Table 14. File `t18_BCEAO_Rapport_politique_monetaire_UMOA_sept2024.pdf` |
| World Bank: hydrocarbon production started in 2024, 2025 growth 6.7%, current account deficit 12.5% (2024) to 5.5% (2025), growth to slow to 2.2% in 2026 as oil output "already at capacity, eases from its 2025 peak" | World Bank Macro Poverty Outlook Senegal, April 2026, pp.1-2. File `data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf` |

Not verified from an approved source, so not to be stated on the site: the date of the first LNG cargo from GTA, the names and shares of the operators, barrels per day, and the price Senegal receives. The 2025 Comtrade data does show LNG exports (HS 2711) of 209 million dollars, mostly to Egypt, the Netherlands and the UK, so gas exports in 2025 are a fact we can show without naming a cargo date.

### 3.3 What we can actually measure

| What the case needs | Approved source | Years | Status and gaps |
|---|---|---|---|
| Oil, gas and refined exports by HS code and destination | UN Comtrade, Senegal as reporter, annual HS | 1996 to 2025 (2025 already reported, 89,025 records) | The keyless preview gave totals and partner splits for 2709, 2710, 2711. The full pull needs the free key from T0.5. 2025 is Senegal's own report, not yet cleaned or mirrored |
| Same, cleaned and reconciled with partner reports | CEPII BACI HS02 V202601 | 2002 to 2024 | Captures the first half-year of oil (Senegal reported 764 million dollars of crude in 2024). 2025 will not be in BACI until 2027. T1.2 owns this |
| Monthly ramp-up of oil exports | UN Comtrade monthly | Stops at April 2022 for Senegal | Gap. ANSD monthly trade notes would fill it but ansd.sn was refused here. BCEAO data portal failed TLS |
| Real effective exchange rate | IMF AFR Regional Economic Outlook (DataMapper code EREER, 2010 = 100) | 2004 to 2025, annual | Good. WDI has no REER for Senegal at all (checked, zero values). BCEAO reports give WAEMU-wide quarterly REER by partner group in PDF tables |
| Nominal effective exchange rate | IMF AFR REO (ENEER) | 2004 to 2025 | Good |
| Inflation, Senegal vs euro area | WDI FP.CPI.TOTL.ZG, IMF WEO PCPIPCH | to 2025 | Good |
| Bilateral real exchange rate vs euro area | Computed: CPI Senegal / CPI euro area, nominal rate fixed | 2010 to 2025 | We build it ourselves from WDI CPIs. Formula goes on the Methods page |
| Non-oil GDP growth | IMF AFR REO (NGDPXO_RPCH) | 2004 to 2025 | Good |
| Current account, exports and imports as % of GDP, trade balance | IMF WEO and AFR REO | to 2025 | Good. WDI current account stops at 2023. BCEAO gives 2024 in detail |
| FDI inflows as % of GDP | IMF AFR REO (BFD_GDP), WDI | to 2025 | WDI's 2025 value (0.1% of GDP) disagrees with the IMF's (3.3%). Treat WDI 2025 as preliminary, use IMF |
| Resource rents as % of GDP | WDI NY.GDP.TOTL.RT.ZS | stops at 2021 | Gap. Cannot show the rents jump yet. Say so |
| Government oil and gas revenue, actual | IMF program documents | Projections only (CR 23/250, CR 19/28) | Gap. 2024 and 2025 actuals are not in a published approved source yet. The new program's staff report, when the Board approves it, should have them |
| Manufacturing and agriculture value added shares, sector employment | WDI | to 2025 | Available. Manufacturing fell from 17.0% of GDP in 2012 to 13.2% in 2025, a trend that predates oil, so it is context, not evidence |
| Medium-term projections | IMF WEO | None for Senegal past 2025 | In WEO October 2026 only Afghanistan, Lebanon, Senegal and West Bank and Gaza stop at 2025. Every other economy runs to 2031. Use the World Bank MPO April 2026 (to 2028) instead and footnote the gap |

### 3.4 Dutch disease and the real exchange rate, in plain English (for the "From class" box)

Dutch disease is named after what happened to the Netherlands after it found a giant natural gas field in the late 1950s. Gas exports made the country richer but its factories struggled. The idea, formalized by Corden and Neary in 1982, has two parts.

1. The spending effect. Oil money gets spent. Much of it goes on things that cannot be imported, like housing, construction, restaurants and local services. Their prices rise. Wages rise with them. Exporters of other goods, like fish, groundnuts or cement, now face higher costs at home but sell at world prices they cannot change. They lose.
2. The resource movement effect. Workers and capital move into the oil sector and into the booming local-services sector, and out of farming, fishing and manufacturing. For offshore oil this effect is small, because a platform employs few people. Senegal's platforms are offshore, so this channel should be weak.

Both effects show up as a rise in the real exchange rate. The real exchange rate is the nominal exchange rate adjusted for prices. In words: how much a basket of Senegalese goods costs compared with the same basket abroad. Written out, RER = (nominal rate in foreign currency per CFA franc) times (Senegal's price level divided by the foreign price level). A rise is a real appreciation and means Senegal got more expensive relative to its partners.

Normally a boom works through the first term. Dollars pour in, the currency strengthens, and the whole economy gets more expensive abroad overnight. Senegal cannot do that. The CFA franc has been 655.957 per euro since 1999. So against the euro area, which is Senegal's main supplier, the only way the real exchange rate can rise is through the second term: Senegalese inflation running above euro area inflation. That is the test. If Senegal's prices rise faster than Europe's after June 2024, the disease is showing. If they do not, it is not, at least not yet.

Two complications make this honest rather than tidy. First, the peg is to the euro only. Against the dollar, the naira, the cedi or the yuan, the CFA franc moves whenever the euro moves. In the year to mid-2024 the CFA franc gained 177% against the Nigerian naira, so Senegal lost competitiveness against a neighbor for reasons that have nothing to do with oil. The effective rate, which weights all partners, can therefore move a lot while Senegal's own prices stay calm. Second, how big the spending effect is depends on how much money reaches the government and households. The IMF expected hydrocarbon revenue of only 0.5 to 1.6% of GDP, and the 2022 law parks part of it in two funds. A small, partly sterilized windfall means a small spending effect. That is itself a prediction we can check.

Course links. Comparative advantage and RCA: oil will push Senegal's RCA in fuels above one and will mechanically pull down every other sector's RCA because total exports rise. We should compute RCA with and without fuels, and say why. Heckscher-Ohlin and factor endowments: Senegal becomes more resource-abundant and exports the resource, which is what H-O predicts, and the question becomes what happens to its labor-abundant exports. Trade policy: the local content law, the hydrocarbon revenue law and the fiscal rule are the policy response to the Dutch disease risk. FDI: the platforms were built with foreign direct investment that peaked at 15.4% of GDP in 2023 and fell to 3.3% in 2025 as the projects moved from building to producing. This is resource-seeking FDI, the opposite of the efficiency-seeking FDI in the Costa Rica and Intel case from class. Gravity: oil goes to China, the Netherlands, Italy, Spain and the United States, far away, while fish goes to Cote d'Ivoire, Guinea and Mali, next door. Distance matters less for a homogeneous good shipped by tanker, which is a nice contrast with our gravity regression.

### 3.5 What the early numbers already say (honestly)

| Check | Numbers | What it says |
|---|---|---|
| Export shock | Crude plus gas share of exports 0.6% (2023), 12.3% (2024), 28.5% (2025). All fuels incl. refined re-exports 21.4%, 32.5%, 43.1%. Total exports 5.3, 6.3, 10.0 billion dollars | The shock is large and visible in approved data |
| Growth split | Total real growth 6.5% (2024), 6.7% (2025). Non-hydrocarbon growth 3.0%, 2.2% | Headline growth is oil. The rest of the economy slowed. The IMF blames arrears, construction and chemicals, and fiscal tightening, so this is not clean evidence of Dutch disease |
| Price channel | Inflation Senegal 0.8% (2024), 1.5% (2025) vs euro area 2.3%, 2.5%. Gap minus 1.5 and minus 1.0 points. Bilateral real rate vs euro area (2010 = 100) 100.1 (2023), 98.7 (2024), 97.7 (2025) | No sign of the Dutch disease price channel. Against the euro area Senegal got slightly cheaper |
| Effective real rate | IMF REER (2010 = 100) 93.4 (2022), 95.6 (2023), 98.3 (2024), 101.1 (2025), up 8.2%. NEER up 13.3% over the same years | A real appreciation did happen, but the nominal effective rate rose more than the real one. The appreciation was imported through the euro and through partner currencies collapsing, not generated by Senegalese prices |
| External balance | Current account minus 19.8% of GDP (2023), minus 11.5% (2024), minus 1.2% (2025). Trade balance minus 17.3% to minus 1.1%. Exports 22.8% to 32.4% of GDP | The investment phase ended and oil exports began. Terms of trade index 93 (2022) to 121 (2025) |
| FDI | 15.4% of GDP (2023), 10.1% (2024), 3.3% (2025) | Build phase over, repayment of project debt began |
| Fiscal | Revenue excl. grants 19.7% (2023), 19.9% (2024), 20.3% of GDP (2025). General government gross debt (IMF WEO) 120.6%, 136.1%, 127.7% | No visible oil windfall in revenue yet. The debt overhang dominates. Debt coverage differs by source: the IMF press release gives central government debt of 111.0% (2023) and 118.8% (2024), the World Bank 111.0%, 122.7%, 118.9% for 2023 to 2025. Whichever we chart must be labelled |
| Outlook | World Bank: growth 2.2% in 2026 as oil output plateaus, declining oil export quantities weigh on the trade balance in 2027-28 | Phase 1 is a plateau, not a ramp. Phase 2 of both fields has no final investment decision in the approved record |

Verdict: the truthful framing is "early evidence and the risks to watch". Eighteen months of production cannot show a disease that develops over years. What we can show is that the classic nominal channel is shut, that the price channel has not opened, that a real appreciation came from outside, and that the real risk so far has been fiscal, not industrial. That is a complete argument with limits stated, which is exactly what rubric row 9.2 asks for.

### 3.6 Charts Option A would need (and their limits)

| Chart id (planned) | Type | Series and source | Limit to state |
|---|---|---|---|
| `s9-export-mix` | stacked bar, 2015 to 2025 | Senegal exports by group: crude (HS 2709), gas (2711), refined (2710), fish (03, 1604), gold (7108), other. BACI 2015 to 2024, Comtrade reporter data for 2025 | 2025 is Senegal's own report, not reconciled with partners. Refined products are re-exports of imported crude, say so |
| `s9-rer-under-peg` | line, 2004 to 2025 | IMF REER and NEER (2010 = 100) plus our bilateral real rate vs euro area from WDI CPIs. Vertical marker at June 2024 | IMF index is annual and its weights are not published in the file. Our bilateral rate uses euro area inflation, which is not Senegal's full partner set |
| `s9-inflation-gap` | bar, 2010 to 2025 | Senegal inflation minus euro area inflation, WDI. Peers CIV and MLI as thin lines | Food prices drive Senegal's CPI, so swings can come from harvests, not oil |
| `s9-oil-vs-nonoil-growth` | line, 2010 to 2025 | Total vs non-hydrocarbon real GDP growth, IMF AFR REO | 2024-25 non-oil slowdown coincides with the debt crisis, so attribution is impossible. State it |
| `s9-external-balance` | line, 2010 to 2025 | Current account, exports and FDI as % of GDP, IMF | IMF, World Bank and BCEAO disagree on the 2024-25 current account (minus 11.5 vs minus 12.5 vs minus 11.3 for 2024, minus 1.2 vs minus 5.5 for 2025). Use IMF and footnote the others |
| `s9-crude-destinations` | bar, 2024 and 2025 | Crude exports by destination (China, Netherlands, Italy, Spain, USA) next to frozen fish destinations (Cote d'Ivoire, Guinea, Mali, Spain). Comtrade | Partner names come from the Comtrade code list, values are Senegal-reported |
| `s9-timeline` | table | Discovery 2014, GTA 2016, local content law 2019, revenue law 2022, IMF program June 2023, first oil 11 June 2024, GTA first well 31 Dec 2024, audit 12 Feb 2025, new program SLA 1 Sept 2026 | Every row cites the table in 3.2 |
| Optional `s9-rca-with-without-fuels` | heatmap, 2023 vs 2025 | RCA by HS section computed with fuels in and out of the denominator, with T2.5 | Needs the full Comtrade pull with key or BACI 2024 only |

### 3.7 Limits to state on the site

- Only about eighteen months of production data exist. Dutch disease is a multi-year process.
- WDI resource rents stop at 2021, so the standard "resource-rich" indicator cannot yet show the change.
- Actual government oil revenue for 2024 and 2025 is not yet in a published approved source.
- No monthly series from approved sources reachable here. If Cayden can open ansd.sn from his Mac, the monthly external trade notes would add the ramp-up chart.
- The 2024-25 slowdown outside oil overlaps with the hidden-debt crisis and fiscal consolidation. We cannot separate the two.
- 2025 trade data are Senegal's own reports and will only be cleaned in BACI in 2027.
- The IMF publishes no medium-term projections for Senegal in the October 2026 WEO. We lean on the World Bank for 2026 to 2028.
- Different approved sources give different current account numbers for 2024 and 2025.

## 4. Option B: the EU fisheries agreement and the fishmeal debate

### 4.1 The story in plain English

Fishing is Senegal's biggest traditional export and a big employer. The WTO's 2017 review put the sector at about 2% of GDP, or 3.2% with related activities, with landings of 487 thousand tonnes in 2016, nine tenths of it from small-scale canoes. Fish products (HS 03 plus canned fish and fishmeal) were 13.6% of Senegal's exports in 2019 and 11.0% in 2023, falling to 6.1% in 2025 only because oil swelled the total. Senegal signed a fisheries partnership agreement with the EU in November 2014 for five renewable years. It let 28 tuna seiners, 8 pole-and-line boats and 2 hake trawlers fish in Senegalese waters for 13.9 million euros over the life of the agreement, with a landing obligation for the pole-and-line boats to supply local canneries. The public debate is about two things: foreign industrial boats competing with local canoes, and fishmeal plants grinding small pelagic fish (sardinella) that local people eat into feed for export.

### 4.2 Verified facts and where they sit

| Fact | Source and location |
|---|---|
| Fisheries about 2% of GDP (3.2% with related activities, ANSD estimate). Landings 443 to 487 thousand tonnes a year 2009 to 2016, 82 to 91% small-scale. Export volume doubled 2009 to 2016 to 192 thousand tonnes, value about 199 billion CFA francs | WTO WT/TPR/S/362, Annex 7 Senegal, para 4.21 and Table 4.4, p.447. File `data/raw/wto/WT-TPR-S-362_2017_WAEMU_annex7_senegal.pdf` |
| EU took 42.5% of fish export value in 2015, African markets 68.5% of volume | Same, para 4.21, p.447 |
| EU fisheries partnership agreement signed November 2014, five renewable years, 28 seiners, 8 pole-and-line, 2 hake trawlers, 13.9 million euros (8.7 compensation, 5.2 licences), landing obligation, EU support against IUU fishing | Same, para 4.25, p.448 |
| Maritime Fisheries Code, Law 2015-18 of 13 July 2015. Reciprocity agreements with The Gambia and Guinea-Bissau | Same, paras 4.23 and 4.26, pp.447-448 |
| Fish exports 496.3 billion CFA francs in 2024, falling since 2022 "en lien avec le repli de la peche industrielle (-44.0%)". Frozen fish 356.8 (vs 413.2), canned 67.1, fresh 54.9 billion | BCEAO BOP Senegal 2024, p.12. File `t18_BCEAO_BdP_PEG_Senegal_2024.pdf` |
| Customs fish exports 330.8, 277.9, 313.0, 423.3, 345.2, 496.6 billion CFA francs for 2019 to 2024 | BCEAO trade report 2024, Table A.43, pdf pp.97-98 |
| Senegal's fish exports (HS 03) 496, 604, 491, 436, 535 million dollars for 2019, 2022, 2023, 2024, 2025. Fishmeal (HS 230120) 4.7, 7.9, 16.2, 19.4, 9.7 million dollars. 2024 fishmeal went to Viet Nam 30%, Turkiye 27%, Spain 16%, Tunisia 9% | UN Comtrade public preview, files `data/raw/comtrade/t18_sen_reporter_X_world_fishchapters_<year>.json` and `t18_sen_reporter_X_partners_230120_2024.json` |
| Capture fisheries production 424 to 535 thousand tonnes a year 2015 to 2024, 500 thousand in 2024 | WDI ER.FSH.CAPT.MT (FAO data). File `data/raw/worldbank/wdi_ER.FSH.CAPT.MT_2000-2025.json` |
| Undernourishment 10.4% of the population in 2015, 5.3% in 2024 | WDI SN.ITK.DEFC.ZS |
| WTO Agreement on Fisheries Subsidies adopted June 2022, in force 15 September 2025. Senegal deposited its acceptance on 14 February 2024 | WTO acceptances page and site data file. Files `data/raw/wto/wto_fish_acceptances_e.html`, `wto_library_news_vars_e.js` (record SEN) |

Facts the case would need that are **not** in any approved source I found: the 2019 to 2024 EU protocol and its terms, the end of the protocol in late 2024 and whether it was renewed, the EU's 2024 warning to Senegal on illegal fishing, the number and ownership of fishmeal plants, catches by species (sardinella), local fish prices and per-person fish consumption, and EU vessels' actual catches. These live on EU Commission pages, in FAO databases and in the press. Using them needs Ramondo's clearance.

### 4.3 What we can actually measure

| What the case needs | Approved source | Years | Status |
|---|---|---|---|
| Fish exports by product and destination | BACI, Comtrade | 2002 to 2025 | Good, and the reporter data run to 2025 |
| Fishmeal and fish oil exports and destinations | BACI, Comtrade (HS 230120, 1504) | 2002 to 2025 | Good but tiny: 0.1 to 0.3% of exports |
| EU imports of fish from Senegal (mirror) | Comtrade, EU members as reporters | to 2025 | Good |
| Catch volumes | WDI (FAO-based capture production) | to 2024 | Aggregate only, no species, no split between canoes and industrial boats |
| Food security | WDI undernourishment and food insecurity | to 2024 | National level only. The trend improves, which cuts against a crisis narrative |
| Fish share of GDP, employment | WTO TPR 2017 | 2016 | Dated |
| EU agreement terms after 2017 | None approved | | Gap that blocks the core of the story |
| Fisheries subsidies | WTO | 2024, 2025 | Good hook for a trade-policy angle |
| Fishmeal plant count, ownership, FDI | None approved | | Gap |

### 4.4 Course theory tie-in

Comparative advantage: fish is where Senegal's RCA has been highest for twenty years, and the BACI heatmap will show it. Heckscher-Ohlin: a resource and labor-abundant country exporting a resource and labor-intensive good. Trade policy: access agreements, licence fees, the landing obligation, export restrictions, and the WTO fisheries subsidies deal that Senegal accepted. Market access: the EU is the high-value market and sets the sanitary rules. Trade in a renewable resource with weak property rights: theory (Brander and Taylor 1997) says opening trade can lower welfare for the resource exporter because open access leads to over-fishing. That is the deepest idea here, but I do not know whether it was covered in EC391, and T1.9 should check the notes.

### 4.5 Charts Option B would need

| Chart | Series and source | Limit |
|---|---|---|
| Fish exports by product, 2003 to 2025 | BACI and Comtrade | Three sources disagree on 2023 (customs 345 billion CFA francs, BOP-adjusted about 512 billion, Comtrade 491 million dollars). Must pick one and explain |
| Destinations: Africa vs EU vs Asia shares | BACI | Fine |
| Fishmeal and fish oil exports and destinations | Comtrade | Small values. The debate is about volumes of fish ground up, which we cannot see |
| Catch vs export volume | WDI capture production, Comtrade net weight | No species detail |
| Undernourishment and food insecurity | WDI | National, improving trend |
| Timeline of the EU agreement and WTO fisheries subsidies | WTO for 2014 agreement and 2024-25 subsidies, nothing approved after 2017 for the EU protocol | The headline event of the story cannot be cited |

### 4.6 Limits

Option B's problem is not interest, it is sourcing. The thing the story turns on (what happened to the EU agreement in 2024 and what the fishmeal plants do) cannot be stated from the approved list. The measurable part (export values) does not carry the story, because fishmeal is a rounding error in export value and total fish exports have been roughly flat. We would end up describing a controversy with other people's facts and decorating it with our charts, which is the opposite of what rubric row 9.2 asks.

## 5. Scoring against "appropriateness of case study"

Her rubric asks for one policy, shock or episode distinctive to Senegal (row 9.1), argued with our own data with limits stated (row 9.2). I scored each option 1 to 5 on seven criteria that follow from those rows and from her guiding principles G1 and G3.

| Criterion | Option A: oil and Dutch disease | Option B: EU fisheries and fishmeal |
|---|---|---|
| Distinctive to Senegal | 5. A brand-new oil exporter inside a currency union with a euro peg is rare | 4. Many West African coasts have the same debate. The Senegal-specific angle is the lapsed EU deal |
| Fits the course (trade theory, RCA, H-O, trade policy, FDI, exchange rates) | 5. Touches every section of her outline | 3. Comparative advantage and trade policy yes, FDI and exchange rates barely |
| Every key fact from an approved source | 5. Dates, values and policy facts all verified above | 2. Core facts after 2017 need EU and FAO sources |
| Argued with our own data from approved raw files | 4. Strong on exports, REER, inflation, growth, balance of payments. Weak on fiscal oil revenue and rents | 3. Export data good, but the data do not carry the argument |
| Data freshness | 5. Comtrade 2025, IMF 2025, BCEAO 2024 | 3. Fine for trade, dated for the policy facts |
| Limits are real but manageable | 4. The main limit (too early) is honest and can be stated | 2. The main limit (cannot cite the key facts) breaks the story |
| Risk of running thin or being wrong | 3. Risk that the page reads as "nothing happened yet". Handled by the "risks to watch" framing | 3. Risk of relying on news and getting a date wrong |
| **Average** | **4.4** | **2.9** |

## 6. Recommendation, fallback and what happens next

**Pick Option A.** Frame the page as "Senegal's oil arrived into a peg and a debt crisis: early evidence and the risks to watch". The strongest finding to lead with: the real exchange rate did appreciate about 8% between 2022 and 2025, but Senegalese inflation ran below the euro area's, so the appreciation came through the euro, not through the Dutch disease channel. The second finding: the windfall is small relative to GDP and arrived into a 130% debt ratio, so the first risk is fiscal, not industrial.

**Fallback.** If Ramondo rejects Option A, or wants something less macro, run Option B only after asking her to clear EU Commission fisheries pages and FAO FishStat for the policy facts. Without that clearance Option B should not be attempted.

**A small bridge between the two.** Fish is Senegal's largest non-oil export. Option A's export-mix chart will show fish falling from 11% to 6% of exports purely because oil grew, and the BCEAO notes that fish exports have fallen since 2022 for reasons of their own (a 44% drop in industrial fishing). One sentence on that is enough. It shows we considered the alternative without stretching the sources.

**Hand-offs to other tasks.**
- T1.2: pull Comtrade annual data with the key for Senegal as reporter for 2019 to 2025, all HS6, and partner detail for HS 2709, 2710, 2711. Check that BACI 2024 shows crude exports of roughly 764 million dollars for Senegal. The quick-check files in `data/raw/comtrade/t18_*.json` show what to expect.
- T1.5: the BCEAO BOP report for Senegal 2024 and the WAEMU trade report 2024 are already in `data/raw/bceao/` with the `t18_` prefix. Table A.43 is a ready-made product series for 2019 to 2024 in CFA francs.
- T2.5: compute RCA with and without fuels for 2023 and 2024 (BACI) and 2025 (Comtrade), and explain the denominator effect.
- T2.9: the chart list in 3.6, the quick-metrics CSV, and the two pull scripts in `analysis/s9/` are the starting kit.
- T1.9: check whether Dutch disease, the real exchange rate or the Brander and Taylor idea appear in her lectures, so the "From class" box cites the right day.

**Only Cayden can do these.**
1. Try `https://www.ansd.sn` from his Mac. If it opens, download the monthly "Note sur le commerce exterieur" issues for 2024 and 2025 and the quarterly national accounts. They are the only approved route to a monthly oil ramp-up chart and to quarterly non-oil GDP.
2. Get the free UN Comtrade key (T0.5). The keyless preview cannot pull all of 2025 at HS6 by partner.
3. Ask Ramondo, in the email already drafted in `TEAM.md`, whether ANSD and BCEAO publications may be cited for 2024 and 2025 (her table already lists them, so this is a confirmation), and whether she is fine with the "early evidence and risks to watch" framing.

## 7. Candidate AI-check entries

Written to `reviews/ai-checks/T1.8.md` for Cayden's review. In short: the plan documents said BACI "usually runs about two years behind" and that the newest oil years might only exist in national data. In fact BACI V202601 runs through 2024 and already contains the first oil exports, and UN Comtrade already holds Senegal's full 2025 report. The plan also assumed the IMF would supply the real effective exchange rate, which is right, but the obvious route (WDI's REER series, which is sourced from the IMF) has no Senegal values at all. Neither is an error on the site, both are planning assumptions that the data check corrected.

## 8. Numbers in this document

All quoted values, with the raw file behind each one, are in `data/clean/t18_case_study_quick_metrics.csv` (columns: metric, year, value, unit, source_file, note). Quick checks were run with `analysis/s9/t18_pull_wdi.py` and `analysis/s9/t18_pull_imf_datamapper.py`. Comtrade calls are recorded by their exact URL inside each JSON file.
