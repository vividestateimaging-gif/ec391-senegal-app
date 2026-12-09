# app

The website for the EC391 Senegal Country App. Vite + React + TypeScript + Plotly, built as a static site and deployed on Vercel (free Hobby plan). Scaffold built in Wave 1 (task T1.10). Real charts and page text get wired in during Wave 4.

## Run it locally

You need Node 20.19 or newer (tested with Node 22) and Python 3 (the build runs the chart validator).

```sh
cd app
npm install            # first time only
npm run dev            # http://localhost:5173 with the real charts from ../charts
npm run dev:mock       # same, plus the 3 MOCK charts from app/mock (testing only)
npm run build          # validate charts, copy data, type-check, build into app/dist
npm run preview        # serve the built site at http://localhost:4173
npm run test:render    # headless Chrome test of every chart type and page (needs Chrome)
npm run lint           # oxlint
```

`npm run build` is the command Vercel runs. It never includes mock charts.

## How data gets into the site

The site reads only files in `public/data/`. Never edit that folder by hand. `scripts/prepare-data.mjs` rebuilds it before every `npm run dev` and `npm run build` (the `predev` and `prebuild` scripts):

1. Runs `python3 ../scripts/validate_charts.py`. If any chart fails, the build stops. Set `PYTHON=/path/to/python3` if `python3` is not on your PATH.
2. Wipes `public/data/` and copies in `../charts/*.json`, `../config/*.json`, `../content/*.md` (not README.md), `../prompt-log/PROMPTS.md`, `../prompt-log/OTHER-TOOLS.md`, `../AI-CHECKS.md` and `../data/MANIFEST.csv`.
3. Writes `public/data/index.json`: every chart with its id, section, title and type (plus its `rubric_rows` and `rank`, copied as written, for "Answers by question" and the rank lines in "On this page"), the lists of page text files and config files, and `official_texts`, the web addresses that real charts cite on sources marked `"outside_approved_list": true` (for the Methods data dictionary). Pages load charts by section from this index.

It refuses to build if a file in `../charts/` is a mock or test chart (`"mock": true` or an id starting with `mock-` or `fixture-`), or still has the retired `pending_clearance` field. The fallbacks became final on Tue Dec 8 2026 (DECISIONS.md C1 to C4), so no chart may carry it, and the site no longer shows it.

## Pages

| Route | Page | Chart sections shown | Page text file |
|---|---|---|---|
| `/` | Home | `home` | `content/home.md`: a story strip of the five finding headings (each linked to its finding, the case study marked as the destination), the opening note, "Senegal at a glance" with its `## ` parts as tabs, then the findings (`splitHomeText` in `src/lib/pageText.ts`, which falls back to one block if the file changes shape) |
| `/answers` | Answers by question | none | Every numbered question 1.1 to 9.2, read from the section pages' `## ` headings, with the lead chart's rank line and full takeaway and up to five chart links (`src/pages/AnswersPage.tsx`, `src/lib/answers.ts`) |
| `/profile` | 1 Country profile | `1` | `content/s1.md` |
| `/macro` | 2 Macro and governance | `2` | `content/s2.md` |
| `/trade` | 3 Openness and trade | `3`, then `gravity` under the gravity text's own first heading ("3.7 Does Senegal's trade follow gravity?") | `content/s3.md`, `content/gravity.md` |
| `/comparative-advantage` | 4 Comparative advantage | `4` | `content/s4.md` |
| `/value-chains` | 5 Value chains | `5` | `content/s5.md` |
| `/fdi` | 6 FDI | `6` | `content/s6.md` |
| `/trade-policy` | 7 Trade policy | `7` | `content/s7.md` |
| `/case-study` | Case study | `9` | `content/s9.md` |
| `/methods` | Methods | none | written in `src/pages/MethodsPage.tsx` and `src/pages/methods/` (formulas in MathML, rank rules, choices, sources with the "About our sources" note on the three labeled section 7 facts from official texts outside the approved list and the six items we did not get cleared with what the site does instead, code, AI use), plus the data dictionary built from `data/MANIFEST.csv`. Optional extra text from `content/methods.md` |
| `/prompt-log` | Prompt Log | none | `PROMPTS.md` as browsable entries (filter, search, hide repeats, download, each day folded, word-for-word repeats hidden at first, "Show all entries" brings them back, a search opens every day with a match, a link to one entry opens its day), then `OTHER-TOOLS.md` and `AI-CHECKS.md` (intro, entries, folded template, a plain "No entries yet" when empty) |
| `/charts` | All charts (linked from the footer) | every chart | none |

Within a section, charts appear in file-name order. To set the order, number the names (`s3-01-openness.json`, `s3-02-balance.json`) or place charts in the page text (below).

Page names, routes and the one-line page intros live in `src/lib/pages.ts`.

The approval badges in the Methods data dictionary mirror the host lists of `scripts/validate_charts.py` and `SOURCES.md` (the lists at the top of `src/pages/methods/manifest.ts`, DECISIONS.md G3.12 and R1 to R3):

- "Approved" is the validator's `APPROVED_DOMAINS`. At the United Nations only UN Comtrade is approved, so its hosts (`comtrade.un.org` and its data service `comtradeapi.un.org`) are listed rather than all of `un.org`.
- The validator's `OFFICIAL_TEXT_DOMAINS` (`congress.gov`, `govinfo.gov`, `au.int`, `au-afcfta.org`, `faolex.fao.org`) are official texts that were never cleared. A chart may cite one only on a source marked `"outside_approved_list": true`, with the label "(official text, outside the course's approved source list)" in its note and after the fact, for the three section 7 facts restored on Dec 8 (AfCFTA status, AGOA's end date, the zone tax). A publisher on these hosts reads "Not cleared, used only for labeled facts" when a chart cites one of its files that way (`prepare-data.mjs` lists those addresses in `index.json` as `official_texts`), and "Not cleared, not used" otherwise.
- The ECOWAS Commission and the US Trade Representative (`ecowas.int`, `ustr.gov`) read "Not cleared, not used". The validator rejects both hosts, so no chart can cite them.
- "Dropped, not used" is the Not used list of `SOURCES.md`.

A publisher's name can depend on the path. On `govinfo.gov` the public laws (`content/pkg/PLAW-`, such as the one that extended AGOA) belong to "US Congress", with `congress.gov`, and the Federal Register notices (`content/pkg/FR-`) to "US Trade Representative and Federal Register", with `ustr.gov`. Change `SOURCES.md`, `manifest.ts` and the validator together. The render test checks that the app's lists match the validator's.

## The Chart component

`src/components/Chart.tsx` draws any file that follows `charts/SCHEMA.md`: line, bar, stacked_bar, scatter, heatmap (with the year slider when `year_slider` is true and `data.frames` exists), radar, table and treemap. Every card has one layout, in this order:

- "Answers question 2.7" above the title for the numbered rubric rows. Checklist ids such as G2 or X2 are internal and not shown (Gate 2, D11).
- the title (and subtitle if given), then the country picker and the year slider when the chart has them
- the plot or table, with axis labels from `x_label` and `y_label`. A long y-axis title wraps onto two lines. On phones a long x-axis title breaks onto as many lines as it needs to fit (see "Axis titles and long names on phones" below), always in the file's own words.
- a key under the plot when the chart has preliminary points or numbered events (see below)
- the takeaway right under the chart
- the rank line when `rank` is given ("Rank in 2023 on LPI: 34th of 139 worldwide and 5th of 41 in Sub-Saharan Africa."). Ranks assume 1 is best. With `"global": null` the line adds "No worldwide rank is available for this measure." The words come from `src/lib/rank.ts`, which "Answers by question" and "On this page" share.
- the footnote's first sentence, "Note: ...", never folded (her rule is footnotes on the figure, DECISIONS.md G3.15). It is the note's own text up to the end of its first sentence, and a first sentence under 60 characters ("19 dated events.") takes the next sentence with it (`src/lib/noteLead.ts`). Chart ids in it link to their charts.
- one short visible line: "Units: ... Source: <first source, linked> and N more."
- one toggle, "Full note, all N sources and the numbers" (44 px tall), holding the whole footnote ("Full note:", chart ids in it link to their charts), every source as a list ("name, retrieved date" with the name linked to its URL), the "Show the numbers as a table" view with a CSV download (plus an events table when the chart has events) and the chart file with the script that made it. A note of one sentence is already whole on the card, so the toggle then reads "All N sources and the numbers". It is a native details element, so the text stays in the page for search and screen readers, and every fold opens before printing.

If a required field is missing or the data has the wrong shape, a red error box lists every problem instead of drawing a chart. The browser check (`src/lib/validate.ts`) repeats the rules of `validate_charts.py` and adds data-shape checks.

Other behavior worth knowing:

- **Colors follow the country** on every chart that compares economies (two or more `iso3` codes). Senegal is always blue, Côte d'Ivoire orange, Ghana aqua, Mali yellow. Other countries take the switcher colors (magenta, green, violet, red), then the colors of default peers that are not on that chart, and never Senegal's blue. Aggregates (the regional aggregate, `WLD`, `SSA`, `SSF` and the blocs in `peers.json`, such as `WAEMU`) are gray and dashed. On such a chart, series with no `iso3` (medians, class benchmarks, fitted lines, "not specified") are gray references. The palette and its order were checked for color-blind separation, so do not change them in `src/lib/colors.ts`.
- **Several series of one country** keep its color and differ by line style: the first solid, then dashed, dotted and so on. Names written `"Country: variant"` give the same variant the same style in every country (s5-export-coverage: TiVA solid, Eora dashed for all four countries). If two series of one color would still look the same, the later one gets a darker shade of that color (s9-current-account's two dotted Senegal lines, s4-capital-per-worker's two medians).
- **Charts about one economy** (every series has the same `iso3`, or none has one): the series are measures or parts of a whole, so the color names the measure, in the palette's order, starting with that economy's color. Line series named `"Group: variant"` or `"Group (qualifier)"` share the group's color and differ by line style (s3-baci-vs-wdi: imports blue, exports orange, each source its own line style). The lower and upper edges of a band (`"95% band, lower"`) take the color of the line before them. Colors and styles are worked out once for the whole chart, so a line never changes look when the switcher adds or removes a country. The rules live at the top of `src/lib/peers.ts`.
- **Peer switcher.** Charts with `"peer_switcher": true` get a "Compare Senegal with" picker listing only countries from `config/peers.json` that exist in the chart's data (each series needs its `iso3`). One chip shows or hides every series of that country. The picker is left off (with a note in the browser console for chart authors) when Senegal is not on the chart, when there are fewer than two countries or groups to choose from, or when the chart shows a fixed set with countries outside `peers.json` (s5-ssa-participation shows all 8 Sub-Saharan economies in TiVA and ranks Senegal "of 8", so every economy stays). The default view is Senegal, the default peers, the region and world series, and any listed country the title, subtitle or takeaway names, so the chart shows what its takeaway talks about. Up to 4 extra countries at a time, so a chart never needs more than 8 colors. Preliminary points stay lighter for every country added (G1.4 in DECISIONS.md). "Default view" and "Senegal only" buttons. The picker starts folded on every screen (one summary line naming the countries shown), because a page such as /macro has a dozen comparison charts. It sits between the title and the plot, so it never covers the axis labels, takeaway, rank, units, note or sources. Works for line, bar, stacked_bar, scatter and radar.
- **Year slider.** Heatmaps with `"year_slider": true` and `data.frames` get a slider with Play. One color scale covers all years, so colors mean the same thing in every year. The slider opens on the year the takeaway names (the frame equal to `data.z` if it names several), else on the frame equal to `data.z`, else on the last year. On any other year a line says "The takeaway describes 2023." with a button back. The year shown is also in the color bar title and the tooltips, so a saved image keeps it, and the table view says "Showing 2023."
- **Capped heatmap colors.** When a heatmap's colors stop at `data.z_cap` (s4-rca-heatmap stops at RCA 5), the cells, the tooltips, the table view and its CSV print the true values from `data.text` and `data.text_frames` (Côte d'Ivoire's cocoa reads 109.3, not 5), the color bar's top label reads "5 or more" ("5+" on a phone's flat bar), and the table caption adds "Colours stop at 5, but every number here is the true value." (spelled as the card's own chart text spells it). `data.z` and `data.frames` hold the capped values and set the colors only (G3.15).
- **Long bar labels.** Bar charts with long category names turn horizontal. On phones, names over 24 characters (20 on screens under 360px wide) then wrap onto short, even lines.
- **Zeros and missing values.** A value of exactly 0 is data, a `null` is missing. A bar of 0 has no height, so it gets a small "0" at the axis where the bar starts (grouped bars, vertical or horizontal, desktop and phone, in the tick label size). In a stack a label would cover the parts next to it, so stacked bars name their zeros in the key under the chart instead ("Liquefied natural gas is 0, not missing, in January to April 2025."). A line keeps a 0 as a point at zero, and a value with a gap on each side gets a dot, so it never looks like a gap. A `null` still draws nothing: no bar, no label, no point, no tooltip line, and "n/a" in the table. Tooltips and the table show a 0 as "0". A chart with no 0 and no lone value draws exactly as before. On a phone a chart with many thin bars (s6-greenfield-ma, 46 bars) lets the "0" overlap the next bar by a pixel or two.
- **Wide tables.** Every table sits in a box (`src/components/TableScroll.tsx`). A chart table that is wider than its box on a laptop first tries to fit: its cells drop the fixed minimum column widths (long text still wraps in lines of at least 9em), and if that is not enough a table chart widens its card to the whole main column, with 12px type and closer columns. A step is kept only when the whole table then fits, so a table that already fits never changes. At 1440px and 1280px every table chart fits (s3-concentration-table uses the wider card, s7-agreements and s7-integration-stages the column step). Otherwise, and always on a phone, the table scrolls sideways inside its box, with "Scroll sideways to see the whole table." above it and a fade on each edge that has more to see. Page text tables, the data dictionary and the All charts index never change their columns.
- **Phones.** No zoom or drag (so the page scrolls), legends wrap above the chart, the switcher starts folded. Wide tables scroll sideways inside their own box, with the hint line and edge fades (see Wide tables), and keep their first column in view. Text tables (table charts with five columns or fewer and a long text column, or with two or more long text columns) show each row as a block, its first cell in bold and one "Column: value" line per cell. Heatmap row names wrap onto short lines, the cell numbers are sized so the longest one fits (left out below 10px on a phone and 8px elsewhere rather than cut, the colors, tooltips and table keep them), and the color bar title wraps. On the flat color bar a capped scale's top label reads "5+" ("5 or more" ran past the edge, where Plotly dropped it, or crowded the labels until Plotly tilted them all). The radar circle is a little narrower under 360px, so "Government Effectiveness" fits. Toggles, chips and buttons are at least 44 px tall on touch screens. "On this page" folds to one line, and the From class box shows its first entry with the rest under "Show more".
- **Frozen first column.** Any table that scrolls sideways keeps its first column (the row names) in view, with a shadow on its edge once scrolled.
- **"More detail" folds.** The ten cross-check charts listed in `MORE_DETAIL_CHARTS` in `src/lib/pages.ts` show as one line, "More detail: <title>", and are drawn when opened (Plotly needs a visible box). A link to one (`#chart-<id>`) opens its fold and scrolls to it. Take an id out of the list to show the chart in full.
- **Where am I.** On a section page the left navigation lists the page's parts under its own link and marks the part on screen (an IntersectionObserver, `src/components/SectionNav.tsx`). On phones a slim bar under the header names the part on screen and opens the list. A quiet green line under the header shows how far down the page you are (CSS scroll-driven animation, no script, none in browsers without it). Under each question in "On this page" sits the rank line of the chart that leads its answer, outside the link.
- **No pending-clearance marks.** The fallbacks became final on Tue Dec 8 2026 (DECISIONS.md C1 to C4, F-20261129-13), so the page banner, the card line and the "(pending clearance)" badge were removed, with `src/components/PendingBanner.tsx` and `src/lib/pending.ts`. No such words are left in `content/` or `charts/`. The Methods page explains the final source choices in its "About our sources" note.
- **Chart ids in text** read as quiet references: a little smaller, muted, with a light dotted underline and the chart's title in the tooltip. The id stays the visible text.
- **Axis titles and long names on phones.** Plotly centers the x-axis title on the plot, and tick labels on the left push the plot to the right, so on a phone a long title would run off the right edge ("Inward FDI position, million current U") and the long names of horizontal bars off the left edge (the 35% tariff band read "5%"). So on phones only, the names of horizontal bars wrap onto even lines of at most 24 characters, 20 under 360px (a row grows when a name takes three lines or more), and the x-axis title of every chart with axes breaks at spaces onto as many even lines as it needs, worked out for a 360px screen (320px on narrower ones). The chart grows by each added title line, so the plot keeps its size. Nothing is cut or reworded: the lines are the file's own `x_label`, `y_label` and names. Wider screens draw exactly as before. The rules and the measured text widths behind them are in `src/lib/figure.ts` (`wrapPhoneCategories`, `fitPhoneXTitle`).
- Plotly (about 4.8 MB) loads only when a page has a chart.

### Optional fields the app understands

The validator ignores extra fields, so they are safe to use. The browser check (`src/lib/validate.ts`) shows the error box when one of these lists has the wrong type, and skips (with a console warning) a single event or guide line it cannot use. Test fixtures for each one are in `tests/fixtures/charts/fixture-*.json` (written by `tests/make_fixtures.py`).

| Field | Where | What it does |
|---|---|---|
| `data.zmid` | heatmap | Puts the neutral gray of a red to gray to blue scale at this value. Use `1` for RCA. The scale runs from the lowest to the highest value in any year (and always includes `zmid`), so an index that cannot go below 0 gets no negative ticks, and each side of `zmid` gets the full red or blue ramp. |
| `data.z_cap`, `data.text`, `data.text_frames` | heatmap | A capped color scale (charts/SCHEMA.md): `z_cap` is where the colors stop, `text` holds the true value of every cell of `z` and `text_frames` the true values of every frame (same years as `frames`). The cells, tooltips and table print these, and the color bar's top label reads "5 or more" ("5+" on phones). A `text` matrix of the wrong shape or a year missing from `text_frames` shows the error box, and a color value that is not its true value capped at `z_cap` is a console warning (s4-rca-heatmap). |
| `x_scale`, `y_scale` | top level, value `"log"` | Log axis with clean 1, 2, 5 ticks (useful for the gravity scatter). |
| `mock` | top level, `true` | Marks a test chart. Shows the MOCK badge. Never allowed in `charts/`. |
| `series[].dash` | line, scatter, radar | `"dot"`, `"dash"`, `"dashdot"`, `"longdash"`, `"longdashdot"` or `"solid"`. Wins over the default style. In `bar` and `stacked_bar` a series with a dash is drawn as a line over the bars (s9-inflation-gap). |
| `series[].style` | line | Older spelling of `dash`: `"dashed"`, `"dotted"` or `"solid"` (s3-fuel-export-share). Any other word is ignored with a console warning. |
| `series[].mode` | line, scatter | `"lines"`, `"markers"` or `"lines+markers"` (gravity charts). |
| `series[].forecast` | line, bar | `true` for an outlook series (World Bank MPO in s9). Dotted unless it sets its own dash. |
| `series[].preliminary` | line, bar | `true` for a series that continues an earlier series with the same `iso3` (s6 "Senegal, 2025 preliminary"). It keeps that series' color and is dotted. |
| `preliminary_x` | top level, list of x values | Points at these x values are drawn lighter: a dotted, paler segment and an open marker on lines, a paler hatched bar on bars, "(preliminary)" or "(estimate or forecast)" in the tooltip, a key line under the chart and a sentence in the table caption (G1.4). If the chart has series with `"forecast": true`, only those series are marked (s9: the World Bank's estimate and forecast years). Otherwise every series is (s6: 2025 is preliminary for every economy). |
| `events` | line, bar, stacked_bar, scatter | List of `{x, label, date, description, priority, y, same_year_index}`. With a numeric `y` the event is a numbered diamond on the line (open when `priority` is `"optional"`), stacked by `same_year_index`, with a numbered key under the chart (s1-income-timeline). Without `y` it is a dotted vertical line with a label running up beside it (s9). Lines closer than 16 px get numbers instead. Every event is also listed with its description in the table view. |
| `reference_lines` | line, bar, scatter | List of `{axis: "y" or "x", value, label}`: a dashed guide line with its label (s1-income-timeline "1960 level"). |
| `rank.global: null` | `rank` | Only a regional rank exists (set `global_n` to 0). |
| `pending_clearance` | retired | No longer drawn, since the fallbacks are final (DECISIONS.md C1 to C4). `scripts/prepare-data.mjs` stops the build if a chart in `charts/` still has it. Two test fixtures keep it, so the render test checks that it shows nothing. |
| `sources[].outside_approved_list` | a source, value `true` | Marks an official text outside the approved list (DECISIONS.md R3). Unlike the fields above, the validator checks it: only on its official-text hosts, and only with the label in the note and after the fact. The card lists the source like any other. The build copies its address into `index.json` `official_texts`, which the Methods data dictionary reads. |

String x values work too. Months written `"YYYY-MM"` (s9-monthly-*) get a date axis with "Jan 2024" ticks and "June 2024" in tooltips. Other text categories stay in file order, and long ones such as `"2025 (Senegal's report)"` wrap onto two lines. Series with few points over many years (survey years, index editions) get a dot at every observation. Names at the ends of lines are used only when there are 2 to 6 lines, the names fit (28 characters or fewer) and the ends do not crowd each other. Otherwise the legend names the lines.

## Page text (content/*.md)

- Plain Markdown with tables. Raw HTML is not rendered.
- On a section page, a `# Title` on the first line of the page's first text file becomes the page title (the h1), without its section number: `# 9. Senegal's oil arrived...` titles the case study page "Senegal's oil arrived...". Without one, the title from `src/lib/pages.ts` is used. In a later block (gravity on page 3) a `#` heading shows as a section heading, as before.
- Every `## ` heading of the first text file becomes a section of the page (an h2 with an anchor id) and an entry in the "On this page" list at the top. Write the question number first (`## 2.1 How big is the economy?`), since chart footers say "Answers question 2.1".
- A later block with `headingFromText` in `src/lib/pages.ts` (gravity on page 3) takes its text's first `## ` heading as its own heading: shown once, at the top of the block, and listed in "On this page". The block's other `## ` headings are sub-sections (h3). The block's `heading` is only the fallback for a text with no `## ` heading.
- The From class box sits after the text's opening paragraphs, right before its first heading. Under a lifted heading it sits where that heading stood.
- A block's `boxes` in `src/lib/pages.ts` lists sub-headings (`### `) that show as a box together with the one paragraph right under them. Page 5 uses it for "The sources disagree" (TiVA against Eora, DECISIONS.md G1.2). Text after that paragraph carries on as normal.
- A `## ` section whose heading starts with "A note on" ("A note on the data" on pages 3 to 7, "A note on sources" on the case study) is folded under its heading, closed at first (`FOLDED_SECTION` in `src/lib/pages.ts`, `TextFold` in `src/components/PageParts.tsx`, DECISIONS.md G3.17). The heading stays in view with a "Show" or "Hide" hint, keeps its anchor id, and stays in "On this page" and the side navigation. It is a native details element, so the line works with the keyboard (Tab, then Enter or Space), the text stays in the page for the browser's find, and it opens before printing. A link to the heading, or to a chart placed inside (`/trade#chart-s3-baci-vs-wdi`), opens it. A chart placed inside is drawn once the fold has been opened, since Plotly needs a visible box ("More detail" charts keep their own fold). The section runs to the next `# ` or `## ` heading, so a closing paragraph inside it (the bridge to the gravity part at the end of page 3's note) folds with it.
- Checklist and decision ids are internal (Gate 2, D11). A page text heading that starts with one (`## X1 Our regression...`) shows without it ("Our regression..."), in the heading and in "On this page". Question numbers such as `3.7` stay.
- Class citations written `(class, Sep 8, config/class_links.json)` show as "(class, Sep 8)": the file path means nothing to a reader, and the From class box on the page lists the lecture. Writers can leave the path out.
- To place a chart inside the text, put `[[chart:s3-openness]]` on its own line. Charts of that section that are not placed this way appear after the text. A wrong id shows an error box.
- A chart id written in the text, such as `(s9-debt)`, becomes a link to that chart, on the same page or on the page that shows it. Ids inside links, headings and code stay plain.
- Link to another page with `/methods`, to a chart with `#chart-s3-openness`, and to outside sites with full `https://` links (they open in a new tab). Avoid reference-style links.
- Direct links to a section (`/case-study#limits`) or a chart (`/case-study#chart-s9-debt`) scroll there once the text and charts have loaded.

## From class boxes

Each section block shows its entries from `config/class_links.json` (`section`, `concept`, `lecture_date`, `reading`, `one_line`). The first three show, the rest sit behind "Show more". `source_file` is never shown. If the file is missing or unreadable, the boxes are left out and nothing breaks. The box title is an h2 in a page's first block and an h3 under a block heading. Home has no box, since it is not a section.

## Deploy on Vercel

**With GitHub (recommended, matches the plan in WORKFLOW.md T4.4):**

1. Push the repo to GitHub. `app/node_modules`, `app/dist` and `app/public/data` are git-ignored.
2. In Vercel: Add New, Project, import the repo.
3. Set **Root Directory** to `app`. Leave "Include files outside the root directory in the Build Step" switched on (the default for new projects). The build needs `../charts`, `../config`, `../scripts` and the rest.
4. Leave the other settings alone. `app/vercel.json` sets the framework (Vite), `npm ci`, `npm run build`, the `dist` output and the routing rewrite.
5. Optional: add the environment variable `VITE_REPO_URL` (for example `https://github.com/<owner>/ec391-senegal-app`) to add code links on charts. The Methods and Prompt Log pages already link to the `origin` repository (`src/pages/repo.ts`), and `VITE_REPO_URL` overrides that address too.
6. Deploy. Every push to the main branch redeploys.

The build runs `python3` for the validator. Vercel's build image includes Python. If a build log ever says python3 is missing, report it before changing anything.

**From the command line instead:** run the Vercel CLI from the repo root, not from `app/`, so the build can see `../charts` and the other folders. First add a `.vercelignore` at the repo root with `data/raw/` so the large raw downloads are not uploaded. Then run `npx vercel` (it asks you to log in and link the project, set Root Directory to `app`) and `npx vercel --prod`.

`vercel.json` sends every address except files under `/data/` and `/assets/` to `index.html`, so deep links like `/trade` work and a missing data file returns a real 404.

## Testing

`npm run test:render` builds the site with the 3 mock charts and the test fixtures in `tests/fixtures/charts/` (bar, horizontal bar, stacked bar, scatter, table, treemap, three broken files, one fixture per optional field above, and four `fixture-zero-*` files that put values of exactly 0 next to missing values in grouped, horizontal and stacked bars and in a line), serves it, and checks every page in headless Chrome at desktop and phone sizes. It also tests page text with a placed chart, From class boxes (present, missing, malformed), a missing `peers.json` and a missing index. Screenshots go to `test-output/` (git-ignored). At the end it rebuilds the normal `public/data`. Set `CHROME_PATH` if Chrome is not found. On a Mac with Chrome installed it is found automatically.

The real pages listed in `REAL_PAGES` in `scripts/test-render.mjs` (every section page, block by block, plus a separate check of home) are checked against the repo itself: the page title is the text's title, "On this page" lists every `## ` section in order (and the gravity heading on page 3), each block's From class box holds all of its class links after the opening text, a lifted block heading shows once, the "sources disagree" box shows, no heading shows an internal id, class citations show no file path, every `[[chart:id]]` and every chart file of the section is drawn without an error box, every chart id in the text links to the page that shows that chart, the app prints no internal ids, every chart shows its axis titles (unless a table, radar or treemap), units, note, linked and dated sources, takeaway and rank line (G5, G2), and every optional field of every chart on the page is drawn. Home is checked for its site title, its sections and sub-sections, tables, placed charts, links and labels. Every page is also opened on a 390px and a 320px phone, where every axis title and tick label of every chart (real, mock and fixture) must sit inside the chart's svg, and the titles must be the chart file's own `x_label` and `y_label` word for word (only the line breaks may differ). Add a page to the list when a new one gets text.

The control checks run on test fixtures (`fixture-variants`, `-measures`, `-band`, `-fixed-set`, `-one-peer`, `-world`, `-switcher-prelim`, `-slider`) and on every real chart file with `"peer_switcher"` or `"year_slider"`, on whichever page shows it, so sections 3 to 6 are covered before they are added to `REAL_PAGES`. The test works out from each chart file and `config/peers.json` (not from the app code) whether the chart should get a picker and what its default view is, then clicks a chip, "Senegal only" and "Default view", steps through every slider year, and checks country colors, preliminary marks, that the drawn values are the file's own, and that the axis titles, units, note, sources, takeaway and rank stay on screen.

Gate 3 (F-20261129-11) added checks for its fixes. On every real page each chart's footnote line is outside any fold inside the card, starts the chart file's note word for word and ends a sentence, and the fold holds the whole note. Every "A note on ..." section of the text starts folded to its heading line with its anchor id, a link to its heading opens it and lands there, a link to a chart inside opens it, and its line opens with Enter and closes with Space. Every slider year of a capped heatmap prints the file's true values in the cells and the table (read back as numbers, so 109.3 matches 109.27) and draws its color bar labels level and inside the chart, with "5 or more" at the top on a laptop and "5+" on a phone. Every real radar's axis names sit inside the chart at 1280 and 1440px, and the phone checks at 390 and 320px count radar axis names as tick labels. The Prompt Log shows as many AI checks as `AI-CHECKS.md` has under "## Entries", and "No entries yet" only when it has none.

The design track added checks too: "Answers by question" lists every numbered question of `RUBRIC-CHECKLIST.md` in order, each linked to its own heading (worked out from the page text), with chart links to the right pages and takeaways that are the chart files' own words in full. The ten cross-check charts start folded and undrawn, every page check opens them first (so they are drawn and checked like every other chart), and a link to one opens its fold and lands on it. The side navigation marks the part a link jumped to, and on a phone the parts bar shows, lists every part and closes with Escape. Page links in these checks are found by `.nav-page`, so a part title can never collide with a page name.

Since the fallbacks became final (F-20261129-13), every real section page, home and the case study fixtures are checked for no pending-clearance banner, badge, card line or "waiting for the professor" wording, also beside the two fixtures that keep the retired field. The real Methods page is checked for its "About our sources" note: a heading in Data sources that opens with the three section 7 facts taken from official texts (labeled, no number or chart value depending on them), then the six items we did not get cleared, each with what the site does instead and a link to the chart that shows it, in plain words, with no old block, no sentence the restore made untrue and no restored date or rate. Its data dictionary must mark exactly the African Union and AfCFTA Secretariat, FAOLEX and US Congress "Not cleared, used only for labeled facts" and the ECOWAS Commission and the US Trade Representative and Federal Register "Not cleared, not used", list every official text a chart file cites under a used publisher, and put the public law under US Congress. The app's host lists must equal the validator's (read from both files). Every same-page link needs a target, and on 390 and 320 px phones nothing scrolls sideways and every badge fits its group. A fixture test checks the grouping with and without `official_texts` in the index. On /trade-policy every sentence of `content/s7.md` that ends with the label shows with it, as many times as the text has it, and each chart with a marked source shows the label in its note and after each restored fact, with the official texts linked. No other chart shows the label (F-20261208-2).

The zero checks run on the `fixture-zero-*` files at desktop and phone size: every bar of exactly 0 has a "0" at the axis and no other bar has one (a missing value, a tiny 0.01, any other value), stacked bars name their zeros in the key, a line keeps every 0 and every gap as in the file and dots its lone values, a lone 0 is drawn at zero, tables show "0" and "n/a", tooltips list a 0 and leave a missing value out, and charts without a 0 get no labels and no key line.

To look at the built site by eye, run `npm run build`, then `node scripts/shoot-charts.mjs /case-study s9-debt s9-monthly-ramp` (add `--phone` for the phone size, `--top` for the first screen, `--all` for every chart, `--at=#the-sources-disagree` for one screen starting at an element, `--outline` to print the headings and "On this page", `--port=4191` to serve on another port). It prints the page's chart states, error boxes, sideways overflow and console errors, and saves images to `test-output/shots/`.

## Files

```
app/
  index.html, vite.config.ts, vercel.json, package.json, tsconfig*.json
  scripts/prepare-data.mjs   validate, copy data, write the index (runs before dev and build)
  scripts/test-render.mjs    headless render test
  scripts/shoot-charts.mjs   screenshots of chosen charts in the built site (for review, not a test)
  mock/                      the 3 MOCK charts and the script that writes them (see mock/README.md)
  tests/                     test fixtures and the script that writes them
  public/favicon.svg
  src/
    main.tsx, App.tsx, styles.css
    components/              Chart, ChartFold, PlotlyFigure, PeerSwitcher, YearSlider, ChartLegend,
                             DataTable, ChartError, ChartRef, FromClass, Markdown, Layout, PageParts,
                             SectionNav
    pages/                   Home, Section (1 to 7 and case study), Answers, Methods, PromptLog, AllCharts, NotFound
      methods/               formulas (MathML), data dictionary
      promptlog/             prompt log and record file parsing and views
    lib/                     schema types, validation, figure building, colors, peers,
                             class links, data loading, page list, page text and outline
                             (pageText, pageOutline, useAnchorScroll), chart id links
                             (chartRefs), rank words (rank), questions and their charts
                             (answers), the footnote's
                             first sentence (noteLead), placed charts, boxes and folded
                             sections (embeds)
```
