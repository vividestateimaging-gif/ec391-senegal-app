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
3. Writes `public/data/index.json`: every chart with its id, section, title and type, plus the lists of page text files and config files. Pages load charts by section from this index.

It refuses to build if a file in `../charts/` is a mock or test chart (`"mock": true` or an id starting with `mock-` or `fixture-`).

## Pages

| Route | Page | Chart sections shown | Page text file |
|---|---|---|---|
| `/` | Home | `home` | `content/home.md` |
| `/profile` | 1 Country profile | `1` | `content/s1.md` |
| `/macro` | 2 Macro and governance | `2` | `content/s2.md` |
| `/trade` | 3 Openness and trade | `3`, then `gravity` under "Does trade follow gravity?" | `content/s3.md`, `content/gravity.md` |
| `/comparative-advantage` | 4 Comparative advantage | `4` | `content/s4.md` |
| `/value-chains` | 5 Value chains | `5` | `content/s5.md` |
| `/fdi` | 6 FDI | `6` | `content/s6.md` |
| `/trade-policy` | 7 Trade policy | `7` | `content/s7.md` |
| `/case-study` | Case study | `9` | `content/s9.md` |
| `/methods` | Methods | none | `content/methods.md`, plus a data table built from `data/MANIFEST.csv` |
| `/prompt-log` | Prompt Log | none | renders `PROMPTS.md`, `OTHER-TOOLS.md` and `AI-CHECKS.md` |
| `/charts` | All charts (linked from the footer) | every chart | none |

Within a section, charts appear in file-name order. To set the order, number the names (`s3-01-openness.json`, `s3-02-balance.json`) or place charts in the page text (below).

Page names, routes and the one-line page intros live in `src/lib/pages.ts`.

## The Chart component

`src/components/Chart.tsx` draws any file that follows `charts/SCHEMA.md`: line, bar, stacked_bar, scatter, heatmap (with the year slider when `year_slider` is true and `data.frames` exists), radar, table and treemap. Every chart shows:

- the title (and subtitle if given)
- axis labels from `x_label` and `y_label`, plus a "Units:" line
- the takeaway right under the chart
- the rank line when `rank` is given ("Rank on LPI (2023): 34th of 139 worldwide, 5th of 41 in Sub-Saharan Africa"). Ranks assume 1 is best.
- the footnote ("Note:") and every source as "Source: name, retrieved date" with the name linked to its URL
- a "Show the numbers as a table" view with a CSV download
- the chart file, the script that made it and its rubric rows

If a required field is missing or the data has the wrong shape, a red error box lists every problem instead of drawing a chart. The browser check (`src/lib/validate.ts`) repeats the rules of `validate_charts.py` and adds data-shape checks.

Other behavior worth knowing:

- **Colors follow the country.** Senegal is always blue, Côte d'Ivoire orange, Ghana aqua, Mali yellow, regional and world averages gray and dashed. Countries added in the switcher take the next free color and keep it. The palette and its order were checked for color-blind separation, so do not change them in `src/lib/colors.ts`.
- **Peer switcher.** Charts with `"peer_switcher": true` get a "Compare Senegal with" control listing only countries from `config/peers.json` that exist in the chart's data (each series needs its `iso3`). Default peers and the regional average start selected. Up to 4 extra countries at a time, so a chart never needs more than 8 colors. Works for line, bar, stacked_bar, scatter and radar.
- **Year slider.** Heatmaps keep one color scale across all years, so colors mean the same thing in every year. Play steps through the years.
- **Long bar labels.** Bar charts with long category names turn horizontal.
- **Phones.** No zoom or drag (so the page scrolls), legends wrap above the chart, the switcher starts folded.
- Plotly (about 4.8 MB) loads only when a page has a chart.

### Optional fields the app understands

These are not in `charts/SCHEMA.md` yet. The validator ignores extra fields, so they are safe to use.

| Field | Where | What it does |
|---|---|---|
| `data.zmid` | heatmap | Centers a red to gray to blue scale on this value. Use `1` for RCA. |
| `x_scale`, `y_scale` | top level, value `"log"` | Log axis with clean 1, 2, 5 ticks (useful for the gravity scatter). |
| `mock` | top level, `true` | Marks a test chart. Shows the MOCK badge. Never allowed in `charts/`. |

## Page text (content/*.md)

- Plain Markdown with tables. Raw HTML is not rendered.
- The page title is already on the page, so a `# Heading` in the file shows as a section heading under it.
- To place a chart inside the text, put `[[chart:s3-openness]]` on its own line. Charts of that section that are not placed this way appear after the text. A wrong id shows an error box.
- Link to another page with `/methods`, to a chart with `#chart-s3-openness`, and to outside sites with full `https://` links (they open in a new tab). Avoid reference-style links.

## From class boxes

Each section block shows its entries from `config/class_links.json` (`section`, `concept`, `lecture_date`, `reading`, `one_line`). The first three show, the rest sit behind "Show more". `source_file` is never shown. If the file is missing or unreadable, the boxes are left out and nothing breaks.

## Deploy on Vercel

**With GitHub (recommended, matches the plan in WORKFLOW.md T4.4):**

1. Push the repo to GitHub. `app/node_modules`, `app/dist` and `app/public/data` are git-ignored.
2. In Vercel: Add New, Project, import the repo.
3. Set **Root Directory** to `app`. Leave "Include files outside the root directory in the Build Step" switched on (the default for new projects). The build needs `../charts`, `../config`, `../scripts` and the rest.
4. Leave the other settings alone. `app/vercel.json` sets the framework (Vite), `npm ci`, `npm run build`, the `dist` output and the routing rewrite.
5. Optional: add the environment variable `VITE_REPO_URL` (for example `https://github.com/<owner>/ec391-senegal-app`) to add code links on charts and the Methods page.
6. Deploy. Every push to the main branch redeploys.

The build runs `python3` for the validator. Vercel's build image includes Python. If a build log ever says python3 is missing, report it before changing anything.

**From the command line instead:** run the Vercel CLI from the repo root, not from `app/`, so the build can see `../charts` and the other folders. First add a `.vercelignore` at the repo root with `data/raw/` so the large raw downloads are not uploaded. Then run `npx vercel` (it asks you to log in and link the project, set Root Directory to `app`) and `npx vercel --prod`.

`vercel.json` sends every address except files under `/data/` and `/assets/` to `index.html`, so deep links like `/trade` work and a missing data file returns a real 404.

## Testing

`npm run test:render` builds the site with the 3 mock charts and the test fixtures in `tests/fixtures/charts/` (bar, horizontal bar, stacked bar, scatter, table, treemap and three broken files), serves it, and checks every page in headless Chrome at desktop and phone sizes. It also tests page text with a placed chart, From class boxes (present, missing, malformed), a missing `peers.json` and a missing index. Screenshots go to `test-output/` (git-ignored). At the end it rebuilds the normal `public/data`. Set `CHROME_PATH` if Chrome is not found. On a Mac with Chrome installed it is found automatically.

## Files

```
app/
  index.html, vite.config.ts, vercel.json, package.json, tsconfig*.json
  scripts/prepare-data.mjs   validate, copy data, write the index (runs before dev and build)
  scripts/test-render.mjs    headless render test
  mock/                      the 3 MOCK charts and the script that writes them (see mock/README.md)
  tests/                     test fixtures and the script that writes them
  public/favicon.svg
  src/
    main.tsx, App.tsx, styles.css
    components/              Chart, PlotlyFigure, PeerSwitcher, YearSlider, ChartLegend,
                             DataTable, ChartError, FromClass, Markdown, Layout, PageParts
    pages/                   Home, Section (1 to 7 and case study), Methods, PromptLog, AllCharts, NotFound
    lib/                     schema types, validation, figure building, colors, peers,
                             class links, data loading, page list
```
