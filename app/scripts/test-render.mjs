#!/usr/bin/env node
// Headless render test. Run with: npm run test:render
//
// 1. Prepares public/data with the 3 mock charts and the test fixtures
//    (prepare-data.mjs --fixtures), builds the site into dist-test/ and
//    serves it with `vite preview`.
// 2. Opens every page in headless Chrome (desktop and phone sizes) and checks
//    that each chart type renders with its title, axis labels, units, note,
//    linked sources and takeaway, that broken files show the error box, that
//    the peer switcher, year slider, page text, From class boxes, routing and
//    the phone menu work, and that the browser console has no errors.
//    The control checks (T4.2) run on test fixtures and on every real chart
//    file with "peer_switcher" or "year_slider", on whichever page shows it:
//    which charts get a picker (worked out here from the file and peers.json),
//    the default view, every chip, "Senegal only", "Default view", country
//    colors, preliminary marks, every slider year, and that the labels, units,
//    note, sources, takeaway and rank stay on screen. On every real page at a
//    390px and a 320px phone, every axis title and tick label must sit inside
//    its chart and the titles must be the chart files' own words (F-20261125-19).
//    The fallbacks are final (F-20261129-13): no page shows a pending-clearance
//    banner, badge or wording, even beside the two fixtures that keep the
//    retired field, and Methods shows the "About our sources" note. Three
//    section 7 facts come from official texts outside the approved list
//    (F-20261208-1 and F-20261208-2): the trade policy page shows each with
//    its label, the Methods note says so, its data dictionary marks those
//    publishers from what the chart files cite, and the app's host lists
//    match the chart validator's.
// 3. Saves screenshots in test-output/ and restores the normal public/data.
//
// Needs Chrome or Chromium. Set CHROME_PATH if it is not found.

import { spawnSync } from 'node:child_process'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { chromium } from 'playwright-core'
import { build, preview } from 'vite'

const APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const ROOT = path.resolve(APP, '..')
const OUT_DIR = 'dist-test'
const SHOTS = path.join(APP, 'test-output')
const PORT = Number(process.env.TEST_PORT || 4179)
const BASE = `http://127.0.0.1:${PORT}`
const FIX = path.join(APP, 'tests', 'fixtures')

const COLORS = { SEN: '#2a78d6', CIV: '#eb6834', GHA: '#1baf7a', MLI: '#eda100', AGG: '#6b6a65' }

const results = []
function check(name, ok, detail = '') {
  results.push({ name, ok: !!ok })
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${!ok && detail ? `\n        got: ${detail}` : ''}`)
}

/**
 * Screenshots are for review by eye, not checks. On a busy machine a long
 * page can take minutes to capture, so a capture that fails leaves a note
 * instead of stopping the run before the remaining checks.
 */
async function shot(target, opts) {
  try {
    await target.screenshot(opts)
  } catch (e) {
    console.log(`NOTE  screenshot ${path.basename(opts.path)} not saved: ${String(e?.message ?? e).split('\n')[0]}`)
  }
}

function findChrome() {
  const candidates = [
    process.env.CHROME_PATH,
    '/usr/bin/google-chrome',
    '/usr/bin/google-chrome-stable',
    '/usr/bin/chromium',
    '/usr/bin/chromium-browser',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
    'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
  ]
  return candidates.find((p) => p && fs.existsSync(p))
}

function prepare(...flags) {
  const r = spawnSync(process.execPath, [path.join(APP, 'scripts', 'prepare-data.mjs'), ...flags], {
    cwd: APP,
    stdio: 'inherit',
  })
  if (r.status !== 0) throw new Error(`prepare-data ${flags.join(' ')} failed`)
}

async function openPage(browser, { mobile = false, width = 390, desktopWidth = 1280 } = {}) {
  const context = await browser.newContext(
    mobile
      ? { viewport: { width, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }
      : { viewport: { width: desktopWidth, height: 900 }, deviceScaleFactor: 1 },
  )
  // Generous limits for clicks and screenshots: on a busy machine (other
  // agents building at the same time) a long page can take more than
  // Playwright's 30 seconds. A limit is not a check, so this weakens nothing.
  context.setDefaultTimeout(90000)
  // A page load waits for the 4.6 MB chart library. Under the same load, two
  // T4.1 runs stopped on a 90 second navigation limit before any check failed.
  context.setDefaultNavigationTimeout(180000)
  const page = await context.newPage()
  const errors = []
  page.on('console', (m) => {
    if (m.type() === 'error') errors.push(m.text())
  })
  page.on('pageerror', (e) => errors.push(String(e)))
  return { context, page, errors }
}

/** When a wait for charts runs out, say which charts were not drawn yet (and in what state). */
async function chartsNotDone(page) {
  return page
    .evaluate(() =>
      [...document.querySelectorAll('figure.chart')]
        .filter((f) => f.dataset.state !== 'ready' && f.dataset.state !== 'error')
        .map((f) => `${f.id.replace(/^chart-/, '')}:${f.dataset.state}`),
    )
    .catch((e) => [`(could not read the page: ${String(e).split('\n')[0]})`])
}

async function waitCharts(page, ids) {
  try {
    await page.waitForFunction(
      (list) =>
        list.every((id) => {
          const f = document.getElementById(`chart-${id}`)
          return f && (f.dataset.state === 'ready' || f.dataset.state === 'error')
        }),
      ids,
      // The same limit as waitAllCharts: these pages also draw every real chart of their section.
      { timeout: 180000 },
    )
  } catch (e) {
    const missing = await page.evaluate((list) => list.filter((id) => !document.getElementById(`chart-${id}`)), ids).catch(() => [])
    throw new Error(`${String(e).split('\n')[0]} on ${page.url()}. Not drawn yet: ${(await chartsNotDone(page)).join(', ') || 'none'}. Not on the page: ${missing.join(', ') || 'none'}`)
  }
}

async function inspect(page, id) {
  return page.evaluate((cid) => {
    const fig = document.getElementById(`chart-${cid}`)
    if (!fig) return null
    const q = (s) => fig.querySelector(s)
    const txt = (s) => q(s)?.textContent?.replace(/\s+/g, ' ').trim() ?? null
    const plot = q('.js-plotly-plot')
    const body = plot ?? q('.table-scroll')
    const takeaway = q('.chart-takeaway')
    const full = plot?._fullLayout
    return {
      state: fig.dataset.state,
      title: txt('.chart-title'),
      xTitle: plot ? [...plot.querySelectorAll('.g-xtitle text, .g-xtitle')].map((n) => n.textContent).join(' ') : null,
      yTitle: plot ? [...plot.querySelectorAll('.g-ytitle text, .g-ytitle')].map((n) => n.textContent).join(' ') : null,
      units: txt('.chart-units'),
      note: txt('.chart-note'),
      // The footnote's first sentence on the card (never inside a fold) and the whole note in the fold (G3.15).
      noteLead: txt('.chart-note-lead'),
      // Only a fold inside the card counts ("More detail" charts sit in a fold of their own by design).
      noteLeadFolded: !!q('.chart-note-lead')?.closest('figure.chart details'),
      noteFull: txt('.chart-note-full'),
      sources: txt('.chart-sources'),
      sourceLinks: [...fig.querySelectorAll('.chart-sources a')].map((a) => a.getAttribute('href')),
      takeaway: txt('.chart-takeaway'),
      takeawayAfterBody: !!(body && takeaway && body.compareDocumentPosition(takeaway) & Node.DOCUMENT_POSITION_FOLLOWING),
      mockBadge: !!q('.mock-badge'),
      error: txt('.chart-error'),
      errorRole: q('.chart-error')?.getAttribute('role') ?? null,
      hasPlot: !!plot,
      traces: plot
        ? plot.data.map((t) => ({
            type: t.type,
            name: t.name,
            mode: t.mode ?? null,
            color: t.line?.color ?? (typeof t.marker?.color === 'string' ? t.marker.color : null),
            orientation: t.orientation ?? null,
            branchvalues: t.branchvalues ?? null,
            colorbarOrientation: t.colorbar?.orientation ?? null,
          }))
        : [],
      barmode: full?.barmode ?? null,
      xtype: full?.xaxis?.type ?? null,
      ytype: full?.yaxis?.type ?? null,
      hasPolar: !!full?.polar,
      z: plot && plot.data[0]?.type === 'heatmap' ? JSON.stringify(plot.data[0].z) : null,
      zrange: plot && plot.data[0]?.type === 'heatmap' ? [plot.data[0].zmin, plot.data[0].zmax] : null,
      // The value at the diverging scale's neutral gray (#f0efec), or null.
      zneutral: (() => {
        const t = plot?.data?.[0]
        if (t?.type !== 'heatmap' || !Array.isArray(t.colorscale)) return null
        const stop = t.colorscale.find((s) => String(s[1]).toLowerCase() === '#f0efec')
        return stop ? t.zmin + stop[0] * (t.zmax - t.zmin) : null
      })(),
      tableViewRows: fig.querySelectorAll('.table-view tbody tr').length,
      tableRows: fig.querySelectorAll('.table-scroll tbody tr').length,
      tableText: txt('.table-scroll tbody'),
      switcher: !!q('.peer-switcher'),
      switcherOpen: q('.peer-switcher')?.open ?? null,
      switcherSummary: txt('.peer-switcher summary'),
      slider: !!q('.year-slider input[type=range]'),
      sliderValue: txt('.year-slider-value'),
      rank: txt('.chart-rank'),
      htmlLegend: [...fig.querySelectorAll('.chart-legend li')].map((li) => li.textContent.trim()),
      plotLegend: !!full?.showlegend,
      svgText: plot ? [...plot.querySelectorAll('text')].map((t) => t.textContent).join('|') : '',
      plotWidth: plot ? plot.getBoundingClientRect().width : 0,
    }
  }, id)
}

const names = (info) => info.traces.map((t) => t.name)
const colorOf = (info, name) => info.traces.find((t) => t.name === name)?.color

/** The country picker starts folded. Open it (once) before clicking inside. */
async function openSwitcher(page, chartId) {
  const det = page.locator(`#chart-${chartId} details.peer-switcher`)
  if (!(await det.evaluate((d) => d.open))) {
    await det.locator('summary').click()
    await page.waitForTimeout(120)
  }
}

async function clickChip(page, chartId, iso3) {
  await openSwitcher(page, chartId)
  await page.locator(`#chart-${chartId} label.chip`, { has: page.locator(`input[data-iso3="${iso3}"]`) }).click()
  await page.waitForTimeout(250)
}

async function clickSwitcherButton(page, chartId, text) {
  await openSwitcher(page, chartId)
  await page.locator(`#chart-${chartId} .peer-actions button`, { hasText: text }).click()
  await page.waitForTimeout(250)
}

function checkCommon(info, label, { x, y, mock = true } = {}) {
  check(`${label}: renders`, info && info.state === 'ready', info?.state)
  if (!info) return
  check(`${label}: title shown`, !!info.title)
  if (x !== undefined) check(`${label}: x axis label "${x}"`, info.xTitle?.includes(x), info.xTitle)
  if (y !== undefined) check(`${label}: y axis label "${y}"`, info.yTitle?.includes(y), info.yTitle)
  check(`${label}: units line`, info.units?.startsWith('Units:') && info.units.length > 8, info.units)
  check(`${label}: footnote`, info.note?.startsWith('Note:') && info.note.length > 8, info.note)
  check(
    `${label}: source with link and retrieved date`,
    /^Sources?:/.test(info.sources ?? '') && info.sources.includes('retrieved November 7, 2026') && info.sourceLinks.every((h) => /^https:\/\//.test(h)) && info.sourceLinks.length > 0,
    info.sources,
  )
  check(`${label}: takeaway under the chart`, info.takeaway?.startsWith('Takeaway.') && info.takeawayAfterBody, info.takeaway)
  if (mock) check(`${label}: MOCK badge visible`, info.mockBadge)
}

async function desktop(browser) {
  const { context, page, errors } = await openPage(browser)

  // Section 3: mock line chart, stacked bar fixture, gravity scatter fixture.
  await page.goto(`${BASE}/trade`)
  await waitCharts(page, ['mock-line', 'fixture-stacked-bar', 'fixture-scatter'])
  let line = await inspect(page, 'mock-line')
  checkCommon(line, 'line (mock-line)', { x: 'Year', y: 'Mock index, points (invented)' })
  check('line: default peers shown', JSON.stringify(names(line)) === JSON.stringify(['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Sub-Saharan Africa']), names(line).join(', '))
  check('line: fixed country colors', colorOf(line, 'Senegal') === COLORS.SEN && colorOf(line, "Côte d'Ivoire") === COLORS.CIV && colorOf(line, 'Ghana') === COLORS.GHA && colorOf(line, 'Mali') === COLORS.MLI && colorOf(line, 'Sub-Saharan Africa') === COLORS.AGG, JSON.stringify(line.traces.map((t) => t.color)))
  check('line: direct end labels on desktop', line.traces.every((t) => t.mode === 'lines+markers+text') && line.svgText.includes('Senegal'), line.traces.map((t) => t.mode).join(','))
  check(
    'line: peer switcher shown, folded, and its summary names the default view',
    line.switcher && line.switcherOpen === false && line.switcherSummary?.includes("Compare Senegal with: Côte d'Ivoire, Ghana, Mali and Sub-Saharan Africa") && line.switcherSummary.includes('Add or remove countries'),
    `${line.switcherOpen} ${line.switcherSummary}`,
  )
  check('line: Plotly draws the legend on desktop', line.plotLegend && line.htmlLegend.length === 0)
  check('line: table view has one row per year', line.tableViewRows === 10, line.tableViewRows)
  check('line: year ticks have no thousands comma', line.svgText.includes('2002') && !line.svgText.includes('2,00'), line.svgText.slice(0, 200))
  await shot(page,{ path: path.join(SHOTS, 'desktop-trade.png'), fullPage: true })

  await clickChip(page, 'mock-line', 'BEN')
  line = await inspect(page, 'mock-line')
  check('switcher: adding Benin draws it', names(line).includes('Benin'), names(line).join(', '))
  const beninColor = colorOf(line, 'Benin')
  check('switcher: Senegal keeps its color', colorOf(line, 'Senegal') === COLORS.SEN)
  for (const iso of ['TGO', 'NGA', 'BFA']) await clickChip(page, 'mock-line', iso)
  line = await inspect(page, 'mock-line')
  check('switcher: four extra countries drawn', ['Benin', 'Togo', 'Nigeria', 'Burkina Faso'].every((n) => names(line).includes(n)), names(line).join(', '))
  const nerDisabled = await page.locator('#chart-mock-line input[data-iso3="NER"]').isDisabled()
  check('switcher: a fifth extra country is blocked (8 color limit)', nerDisabled)
  check('switcher: limit message shown', (await page.locator('#chart-mock-line .peer-hint.is-limit').count()) === 1)
  await clickChip(page, 'mock-line', 'CIV')
  line = await inspect(page, 'mock-line')
  check('switcher: removing a peer removes its line', !names(line).includes("Côte d'Ivoire"), names(line).join(', '))
  check('switcher: survivors keep their colors', colorOf(line, 'Benin') === beninColor && colorOf(line, 'Senegal') === COLORS.SEN && colorOf(line, 'Ghana') === COLORS.GHA)
  await clickSwitcherButton(page, 'mock-line', 'Default view')
  line = await inspect(page, 'mock-line')
  check('switcher: "Default view" restores the default view', names(line).length === 5 && names(line).includes("Côte d'Ivoire"), names(line).join(', '))
  await clickSwitcherButton(page, 'mock-line', 'Senegal only')
  line = await inspect(page, 'mock-line')
  check('switcher: "Senegal only" leaves one line', JSON.stringify(names(line)) === JSON.stringify(['Senegal']), names(line).join(', '))

  const stacked = await inspect(page, 'fixture-stacked-bar')
  checkCommon(stacked, 'stacked_bar (fixture)', { x: 'Year', y: 'Invented total (test units)' })
  check('stacked_bar: bars are stacked', stacked.barmode === 'stack' && stacked.traces.length === 3, stacked.barmode)

  const scatter = await inspect(page, 'fixture-scatter')
  checkCommon(scatter, 'scatter (fixture)', { x: 'Invented distance', y: 'Invented flow' })
  check('scatter: log axes from x_scale and y_scale', scatter.xtype === 'log' && scatter.ytype === 'log', `${scatter.xtype} ${scatter.ytype}`)
  check('scatter: point labels drawn', scatter.svgText.includes('Test A'))

  const fromClass = await page.locator('.from-class').count()
  check('From class: one box per block on page 3 (real class_links.json)', fromClass === 2, fromClass)
  const leaked = await page.locator('.from-class', { hasText: 'notes/' }).count()
  check('From class: private note paths are not shown', leaked === 0)

  // Section 2: radar.
  await page.goto(`${BASE}/macro`)
  await waitCharts(page, ['mock-radar'])
  const radar = await inspect(page, 'mock-radar')
  checkCommon(radar, 'radar (mock-radar)')
  check('radar: polar chart drawn', radar.hasPolar && radar.traces.every((t) => t.type === 'scatterpolar'))
  check('radar: default peers shown', names(radar).length === 5 && !names(radar).includes('Togo'), names(radar).join(', '))
  check('radar: rank line', radar.rank?.includes('1st of 3 worldwide') && radar.rank.includes('2nd of 2 in Sub-Saharan Africa'), radar.rank)
  await shot(page,{ path: path.join(SHOTS, 'desktop-macro.png'), fullPage: true })

  // Section 4: heatmap with year slider.
  await page.goto(`${BASE}/comparative-advantage`)
  await waitCharts(page, ['mock-heatmap'])
  let heat = await inspect(page, 'mock-heatmap')
  checkCommon(heat, 'heatmap (mock-heatmap)', { x: 'Country', y: 'Product group' })
  check('heatmap: year slider starts at the last year', heat.slider && heat.sliderValue === '2010', heat.sliderValue)
  const z2010 = heat.z
  const range2010 = JSON.stringify(heat.zrange)
  check(
    'heatmap: neutral gray at zmid (1), range from the data (0 to 3), so no impossible negative ticks',
    range2010 === JSON.stringify([0, 3]) && Math.abs(heat.zneutral - 1) < 1e-9,
    `${range2010} neutral at ${heat.zneutral}`,
  )
  await shot(page,{ path: path.join(SHOTS, 'desktop-heatmap.png'), fullPage: true })
  await page.locator('#chart-mock-heatmap input[type=range]').focus()
  await page.keyboard.press('Home')
  await page.waitForTimeout(300)
  heat = await inspect(page, 'mock-heatmap')
  check('heatmap: slider moves to the first year', heat.sliderValue === '2000', heat.sliderValue)
  check('heatmap: the cells change with the year', heat.z !== z2010)
  check('heatmap: the color range stays fixed across years', JSON.stringify(heat.zrange) === range2010, JSON.stringify(heat.zrange))
  check('heatmap: table view follows the year', (await page.locator('#chart-mock-heatmap .table-view caption').textContent()).includes('2000'))
  await page.locator('#chart-mock-heatmap button.year-play').click()
  await page.waitForTimeout(1500)
  heat = await inspect(page, 'mock-heatmap')
  check('heatmap: Play moves through the years', heat.sliderValue === '2005' || heat.sliderValue === '2010', heat.sliderValue)

  // Section 5: treemap.
  await page.goto(`${BASE}/value-chains`)
  await waitCharts(page, ['fixture-treemap'])
  const tree = await inspect(page, 'fixture-treemap')
  checkCommon(tree, 'treemap (fixture)')
  check('treemap: drawn with parent totals', tree.traces[0]?.type === 'treemap' && tree.traces[0]?.branchvalues === 'total', JSON.stringify(tree.traces[0]))

  // Section 6: grouped and horizontal bars.
  await page.goto(`${BASE}/fdi`)
  await waitCharts(page, ['fixture-bar', 'fixture-hbar'])
  const bar = await inspect(page, 'fixture-bar')
  checkCommon(bar, 'bar (fixture)', { x: 'Invented category', y: 'Invented value' })
  check('bar: grouped with country colors', bar.barmode === 'group' && colorOf(bar, 'Senegal') === COLORS.SEN && colorOf(bar, "Côte d'Ivoire") === COLORS.CIV, JSON.stringify(bar.traces))
  const hbar = await inspect(page, 'fixture-hbar')
  checkCommon(hbar, 'horizontal bar (fixture)', { x: 'Invented value', y: 'Invented category' })
  check('bar: long category names turn the bars horizontal', hbar.traces[0]?.orientation === 'h')

  // Section 7: table.
  await page.goto(`${BASE}/trade-policy`)
  await waitCharts(page, ['fixture-table'])
  const table = await inspect(page, 'fixture-table')
  checkCommon(table, 'table (fixture)')
  check('table: rows rendered as an HTML table', table.tableRows === 3, table.tableRows)
  check('table: years stay plain and blanks read n/a', table.tableText.includes('2001') && !table.tableText.includes('2,001') && table.tableText.includes('n/a'), table.tableText)

  // Case study: the three broken files must show the error box, never a chart.
  await page.goto(`${BASE}/case-study`)
  await waitCharts(page, ['fixture-broken-missing', 'fixture-broken-data', 'fixture-broken-type'])
  const b1 = await inspect(page, 'fixture-broken-missing')
  check('error box: missing fields', b1.errorRole === 'alert' && !b1.hasPlot && b1.error.includes("missing or empty 'takeaway'") && b1.error.includes("missing 'y_label'") && b1.error.includes("sources[0] missing 'retrieved'"), b1.error)
  const b2 = await inspect(page, 'fixture-broken-data')
  check('error box: bad data, unsafe link, bad date', b2.errorRole === 'alert' && !b2.hasPlot && b2.error.includes('data.z[1] has 1 values') && b2.error.includes('data.frames["2001"] has 1 rows') && b2.error.includes('must start with http') && b2.error.includes('YYYY-MM-DD'), b2.error)
  const b3 = await inspect(page, 'fixture-broken-type')
  check('error box: unknown chart type', b3.errorRole === 'alert' && b3.error.includes("unknown type 'pie'"), b3.error)
  await shot(page,{ path: path.join(SHOTS, 'desktop-case-study-errors.png'), fullPage: true })

  // Other pages.
  await page.goto(`${BASE}/`)
  await page.waitForSelector('.card-grid')
  check('home: title and 8 section cards', (await page.locator('h1').textContent()).includes('Senegal') && (await page.locator('.card-grid .card').count()) === 8)
  check('home: mock preview banner in the test build', (await page.locator('.mock-banner').count()) === 1)
  await shot(page,{ path: path.join(SHOTS, 'desktop-home.png'), fullPage: true })

  await page.goto(`${BASE}/methods`)
  await page.waitForSelector('#sources-heading')
  check('methods: data sources section', (await page.locator('#sources-heading').textContent()) === 'Data sources')

  await page.goto(`${BASE}/prompt-log`)
  await page.waitForSelector('#prompts .doc-body')
  await page.waitForSelector('#ai-checks .doc-body')
  check('prompt log: PROMPTS.md rendered', (await page.locator('#prompts .doc-body h3').first().textContent()).includes('Prompt Log'))
  check('prompt log: AI-CHECKS.md rendered', (await page.locator('#ai-checks .doc-body h3').first().textContent()).includes('AI Checks'))
  // G6 and DECISIONS.md G3.14: every entry under "## Entries" in AI-CHECKS.md shows, and "No entries yet" only when there are none.
  const aiEntries = ((fs.readFileSync(path.join(ROOT, 'AI-CHECKS.md'), 'utf8').split(/^## Entries[ \t]*$/m)[1] ?? '').split(/^## /m)[0].match(/^### /gm) ?? []).length
  const aiShown = await page.locator('#ai-checks .record-entry').count()
  const aiEmpty = await page.locator('#ai-checks .record-empty').count()
  check(
    `prompt log: all ${aiEntries} AI check entries of AI-CHECKS.md shown${aiEntries ? ', no "No entries yet"' : ''}`,
    aiShown === aiEntries && (aiEntries === 0 ? aiEmpty === 1 : aiEmpty === 0),
    `${aiShown} shown, empty note ${aiEmpty}`,
  )
  check('prompt log: download link for the Markdown file', (await page.locator('#prompts a[download]').getAttribute('href')).endsWith('/data/docs/PROMPTS.md'))
  await shot(page,{ path: path.join(SHOTS, 'desktop-prompt-log.png') })

  await page.goto(`${BASE}/charts`)
  await page.waitForSelector('.all-charts-group')
  const listed = await page.locator('.all-charts-group tbody tr').count()
  check('all charts: every mock and fixture chart listed', listed >= 12, listed)

  await page.goto(`${BASE}/no-such-page`)
  await page.waitForSelector('h1')
  check('unknown address shows "Page not found"', (await page.locator('h1').textContent()) === 'Page not found')

  await page.goto(`${BASE}/comparative-advantage#chart-mock-heatmap`)
  await waitCharts(page, ['mock-heatmap'])
  await page.waitForTimeout(400)
  const top = await page.evaluate(() => document.getElementById('chart-mock-heatmap').getBoundingClientRect().top)
  check('link to #chart-<id> scrolls to the chart', top >= 0 && top < 200, top)

  await page.goto(`${BASE}/trade`)
  // Page links only: the active page also lists its parts in the navigation (design track, item 4).
  await page.locator('.site-nav a.nav-page', { hasText: 'FDI' }).click()
  await page.waitForURL(`${BASE}/fdi`)
  await waitCharts(page, ['fixture-bar'])
  check('side navigation works without a reload', (await page.locator('h1').textContent()) === 'Foreign direct investment')

  check('desktop: no console errors', errors.length === 0, errors.join(' || '))
  await context.close()
}

async function withIndex(page, edit) {
  await page.route('**/data/index.json', async (route) => {
    const res = await route.fetch()
    const json = await res.json()
    edit(json)
    await route.fulfill({ response: res, json })
  })
}

async function intercepted(browser) {
  // Page text with a placed chart, a table, links, and a bad chart id.
  {
    const { context, page, errors } = await openPage(browser)
    await withIndex(page, (j) => {
      j.content = [...new Set([...j.content, 's3', 'gravity'])]
    })
    for (const name of ['s3', 'gravity']) {
      await page.route(`**/data/content/${name}.md`, (route) =>
        route.fulfill({ status: 200, contentType: 'text/markdown', body: fs.readFileSync(path.join(FIX, 'content', `${name}.md`), 'utf8') }),
      )
    }
    await page.goto(`${BASE}/trade`)
    await waitCharts(page, ['mock-line', 'fixture-stacked-bar', 'does-not-exist'])
    const order = await page.evaluate(() => {
      const block = document.getElementById('trade')
      const kids = [...block.querySelectorAll(':scope > .prose, :scope > figure, :scope > .chart-list')]
      return kids.map((k) => (k.matches('figure') ? `chart:${k.id}` : k.className))
    })
    check(
      'page text: the "# heading" becomes the page title (one h1, not repeated in the text)',
      (await page.locator('h1').textContent()) === 'Test heading from a content file' &&
        (await page.locator('#trade .prose', { hasText: 'Test heading from a content file' }).count()) === 0,
    )
    check('page text: [[chart:id]] places the chart between paragraphs', JSON.stringify(order.slice(0, 3)) === JSON.stringify(['prose', 'chart:chart-mock-line', 'prose']), order.join(' > '))
    check('page text: charts not placed in the text follow it', order[order.length - 1] === 'chart-list', order.join(' > '))
    check('page text: Markdown tables render', (await page.locator('#trade .prose table.data-table').count()) === 1)
    check('page text: internal links stay in the site', (await page.locator('#trade .prose a', { hasText: 'link to the methods page' }).getAttribute('href')) === '/methods')
    check('page text: outside links open in a new tab', (await page.locator('#trade .prose a', { hasText: 'outside link' }).getAttribute('target')) === '_blank')
    const missing = await inspect(page, 'does-not-exist')
    check('page text: an unknown chart id shows the error box', missing?.errorRole === 'alert' && missing.error.includes("No chart with the id 'does-not-exist'"), missing?.error)
    await shot(page,{ path: path.join(SHOTS, 'desktop-trade-with-text.png'), fullPage: true })
    check('page text: no console errors', errors.length === 0, errors.join(' || '))
    await context.close()
  }

  // From class with a known file, then with the file missing, then malformed.
  {
    const { context, page, errors } = await openPage(browser)
    await withIndex(page, (j) => {
      j.mode = 'production'
      if (!j.config.includes('class_links')) j.config.push('class_links')
    })
    await page.route('**/data/config/class_links.json', (route) =>
      route.fulfill({ status: 200, contentType: 'application/json', body: fs.readFileSync(path.join(FIX, 'class_links.json'), 'utf8') }),
    )
    await page.goto(`${BASE}/trade`)
    await page.waitForSelector('.from-class')
    const boxes = await page.locator('.from-class').allTextContents()
    check('From class: section 3 box shows its entry', boxes[0]?.includes('TEST concept for section 3') && boxes[0].includes('Lecture: October 1, 2026') && boxes[0].includes('Reading: TEST reading'), boxes[0])
    check('From class: gravity box shows its entry only', boxes[1]?.includes('TEST concept for gravity') && !boxes[1].includes('section 4'), boxes[1])
    check('From class: source_file is never shown', !boxes.join(' ').includes('test-secret-path'))
    check('From class (fixture): no console errors', errors.length === 0, errors.join(' || '))
    await context.close()
  }
  {
    const { context, page, errors } = await openPage(browser)
    await withIndex(page, (j) => {
      j.mode = 'production'
      j.config = j.config.filter((c) => c !== 'class_links')
    })
    await page.goto(`${BASE}/trade`)
    await waitCharts(page, ['mock-line'])
    check('From class: missing class_links.json shows no box and no error', (await page.locator('.from-class').count()) === 0 && errors.length === 0, errors.join(' || '))
    await context.close()
  }
  {
    const { context, page, errors } = await openPage(browser)
    await withIndex(page, (j) => {
      j.mode = 'production'
      if (!j.config.includes('class_links')) j.config.push('class_links')
    })
    await page.route('**/data/config/class_links.json', (route) =>
      route.fulfill({ status: 200, contentType: 'application/json', body: '{"unexpected": 42}' }),
    )
    await page.goto(`${BASE}/trade`)
    await waitCharts(page, ['mock-line'])
    check('From class: malformed file is ignored safely', (await page.locator('.from-class').count()) === 0 && errors.length === 0, errors.join(' || '))
    await context.close()
  }

  // peers.json missing: charts still draw, no switcher, extra series fold to gray.
  {
    const { context, page, errors } = await openPage(browser)
    await withIndex(page, (j) => {
      j.config = j.config.filter((c) => c !== 'peers')
    })
    await page.goto(`${BASE}/trade`)
    await waitCharts(page, ['mock-line'])
    const info = await inspect(page, 'mock-line')
    check('no peers.json: chart still renders every series without a switcher', info.state === 'ready' && !info.switcher && info.traces.length === 11, `${info.state} ${info.switcher} ${info.traces.length}`)
    check('no peers.json: no console errors', errors.length === 0, errors.join(' || '))
    await context.close()
  }

  // Methods: the data file list from MANIFEST.csv, grouped by source.
  {
    const { context, page, errors } = await openPage(browser)
    await withIndex(page, (j) => {
      j.docs.manifest = 'docs/MANIFEST.csv'
    })
    await page.route('**/data/docs/MANIFEST.csv', (route) =>
      route.fulfill({ status: 200, contentType: 'text/csv', body: fs.readFileSync(path.join(FIX, 'MANIFEST.csv'), 'utf8') }),
    )
    await page.goto(`${BASE}/methods`)
    await page.waitForSelector('.manifest-group')
    check('methods: file list counts files and websites', (await page.locator('.manifest-summary').textContent()).startsWith('3 files from 1 website'))
    const groups = page.locator('.manifest-group')
    check('methods: one group per website plus one for files our code made', (await groups.count()) === 2)
    check(
      'methods: a group shows its date range',
      (await groups.nth(0).locator('summary').textContent()).includes('November 7, 2026 to November 8, 2026'),
    )
    await groups.nth(0).locator('summary').click()
    await groups.nth(1).locator('summary').click()
    const firstRows = groups.nth(0).locator('tbody tr')
    check('methods: quoted commas and quotes in notes survive', (await firstRows.nth(0).textContent()).includes('A note, with a comma and "quotes"'))
    check('methods: source links point to the URL', (await groups.nth(0).locator('a').first().getAttribute('href')) === 'https://example.org/a')
    check(
      'methods: an unsafe URL stays plain text',
      (await page.locator('a[href^="javascript"]').count()) === 0 && (await groups.nth(1).textContent()).includes('javascript:alert(1)'),
    )
    await shot(page,{ path: path.join(SHOTS, 'desktop-methods-manifest.png'), fullPage: true })
    check('methods: no console errors', errors.length === 0, errors.join(' || '))
    await context.close()
  }

  // Methods: a publisher we did not get cleared reads "used only for labeled facts" only when index.json
  // "official_texts" lists one of its files on an official-text host (DECISIONS.md R3), and GovInfo's public laws
  // and Federal Register notices go to different publishers. Without the list, none reads as used.
  {
    const AU = 'https://au.int/sites/default/files/treaties/status-list.pdf'
    const PLAW = 'https://www.govinfo.gov/content/pkg/PLAW-119publ103/pdf/PLAW-119publ103.pdf'
    const ECOWAS = 'https://www.ecowas.int/press-statement/'
    const csv = [
      'file,source,url,retrieved,rows,notes',
      `raw/au.pdf,African Union,${AU},2026-11-07,,`,
      'raw/tracker.html,AfCFTA Secretariat,https://au-afcfta.org/tracker/,2026-11-07,,',
      `raw/plaw.pdf,US Congress via GovInfo,${PLAW},2026-12-08,,`,
      'raw/bill.html,US Congress,https://www.congress.gov/bill/119th-congress/house-bill/1,2026-12-08,,',
      'raw/fr.pdf,Federal Register via GovInfo,https://www.govinfo.gov/content/pkg/FR-2026-05-22/pdf/2026-10398.pdf,2026-11-07,,',
      'raw/ustr.html,USTR,https://ustr.gov/agoa,2026-11-07,,',
      `raw/ecowas.html,ECOWAS,${ECOWAS},2026-11-07,,`,
      'raw/law.pdf,FAOLEX,https://faolex.fao.org/docs/pdf/sen165641.pdf,2026-11-07,,',
      'raw/wdi.csv,World Bank,https://api.worldbank.org/v2/country/SEN,2026-11-07,10,',
      'clean/x.csv,analysis/s7/x.py,analysis/s7/x.py,2026-11-07,5,',
    ].join('\n')
    const USED = 'Not cleared, used only for labeled facts'
    const UNUSED = 'Not cleared, not used'
    const cases = [
      {
        name: 'with the African Union list and the public law cited (and an ECOWAS address, which no chart may cite)',
        texts: [AU, PLAW, ECOWAS],
        want: [
          ['World Bank', 'Approved'],
          ['African Union and AfCFTA Secretariat', USED],
          ['US Congress', USED],
          ['ECOWAS Commission', UNUSED],
          ["FAOLEX (Senegal's Journal officiel)", UNUSED],
          ['US Trade Representative and Federal Register', UNUSED],
          ['Made by our code', null],
        ],
      },
      {
        name: 'without the list in index.json',
        texts: null,
        want: [
          ['World Bank', 'Approved'],
          ['African Union and AfCFTA Secretariat', UNUSED],
          ['ECOWAS Commission', UNUSED],
          ["FAOLEX (Senegal's Journal officiel)", UNUSED],
          ['US Congress', UNUSED],
          ['US Trade Representative and Federal Register', UNUSED],
          ['Made by our code', null],
        ],
      },
    ]
    for (const c of cases) {
      const { context, page, errors } = await openPage(browser)
      await withIndex(page, (j) => {
        j.docs.manifest = 'docs/MANIFEST.csv'
        if (c.texts) j.official_texts = c.texts
        else delete j.official_texts
      })
      await page.route('**/data/docs/MANIFEST.csv', (route) => route.fulfill({ status: 200, contentType: 'text/csv', body: csv }))
      await page.goto(`${BASE}/methods`)
      await page.waitForSelector('.manifest-group')
      const groups = await page.evaluate(() =>
        [...document.querySelectorAll('.manifest-group')].map((g) => [
          g.querySelector('.manifest-source')?.textContent ?? null,
          g.querySelector('.status-badge')?.textContent ?? null,
        ]),
      )
      check(`methods: official-text publishers ${c.name}`, JSON.stringify(groups) === JSON.stringify(c.want), JSON.stringify(groups))
      check(`methods: official-text publishers ${c.name}: no console errors`, errors.length === 0, errors.join(' || '))
      await context.close()
    }
  }

  // index.json missing: the site says so instead of showing a blank page.
  {
    const { context, page } = await openPage(browser)
    await page.route('**/data/index.json', (route) => route.fulfill({ status: 404, body: 'not found' }))
    await page.goto(`${BASE}/trade`)
    await page.waitForSelector('.site-error')
    check('missing index.json shows a visible site error', (await page.locator('.site-error').textContent()).includes('did not load'))
    await context.close()
  }
}

async function mobile(browser) {
  const { context, page, errors } = await openPage(browser, { mobile: true })
  await page.goto(`${BASE}/trade`)
  await waitCharts(page, ['mock-line', 'fixture-stacked-bar', 'fixture-scatter'])
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth)
  check('phone: no sideways scrolling on page 3', overflow <= 1, overflow)
  const line = await inspect(page, 'mock-line')
  checkCommon(line, 'phone line (mock-line)', { x: 'Year', y: 'Mock index' })
  check('phone: chart fits the screen', line.plotWidth > 300 && line.plotWidth <= 390, line.plotWidth)
  check('phone: no end labels (legend instead)', line.traces.every((t) => t.mode === 'lines+markers'))
  check('phone: peer switcher starts folded', line.switcher && line.switcherOpen === false)
  check(
    'phone: HTML legend lists every line (wraps like text)',
    !line.plotLegend && JSON.stringify(line.htmlLegend) === JSON.stringify(['Senegal', "Côte d'Ivoire", 'Ghana', 'Mali', 'Sub-Saharan Africa']),
    JSON.stringify(line.htmlLegend),
  )
  await shot(page,{ path: path.join(SHOTS, 'phone-trade.png'), fullPage: true })

  // The bar under the header names the part on screen and lists every part of the page (design track, item 4).
  const tocCount = await page.locator('.page-toc a').count()
  const barToggle = page.locator('.section-bar-toggle')
  check('phone: the parts bar shows under the header on a section page', await barToggle.isVisible())
  check('phone: the parts list starts closed', !(await page.locator('#section-bar-list').isVisible()))
  await barToggle.click()
  const barLinks = await page.locator('#section-bar-list a').count()
  check('phone: the parts bar opens a list of every part of the page', (await page.locator('#section-bar-list').isVisible()) && barLinks === tocCount && barLinks > 1, `${barLinks} of ${tocCount}`)
  await page.keyboard.press('Escape')
  check('phone: Escape closes the parts list', !(await page.locator('#section-bar-list').isVisible()))
  const nav = page.locator('#site-nav')
  check('phone: menu is hidden until opened', !(await nav.isVisible()))
  await page.locator('.menu-toggle').click()
  check('phone: menu opens', await nav.isVisible())
  check('phone: menu button reports its state', (await page.locator('.menu-toggle').getAttribute('aria-expanded')) === 'true')
  await shot(page,{ path: path.join(SHOTS, 'phone-menu-open.png') })
  await nav.locator('a.nav-page', { hasText: 'Comparative advantage' }).click()
  await page.waitForURL(`${BASE}/comparative-advantage`)
  await waitCharts(page, ['mock-heatmap'])
  check('phone: menu closes after choosing a page', !(await nav.isVisible()))
  const heat = await inspect(page, 'mock-heatmap')
  checkCommon(heat, 'phone heatmap (mock-heatmap)', { x: 'Country', y: 'Product group' })
  check('phone: heatmap color bar sits flat above the chart', heat.traces[0]?.colorbarOrientation === 'h')
  const overflow4 = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth)
  check('phone: no sideways scrolling on page 4', overflow4 <= 1, overflow4)
  // The chart itself, not the whole page: with every real chart on page 4 a
  // full-page phone image is huge and slow to capture.
  await shot(page.locator('#chart-mock-heatmap'), { path: path.join(SHOTS, 'phone-heatmap.png') })

  await page.goto(`${BASE}/macro`)
  await waitCharts(page, ['mock-radar'])
  const overflow2 = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth)
  check('phone: no sideways scrolling on page 2 (radar)', overflow2 <= 1, overflow2)
  await shot(page.locator('#chart-mock-radar'), { path: path.join(SHOTS, 'phone-radar.png') })

  await page.goto(`${BASE}/`)
  await page.waitForSelector('.card-grid')
  await shot(page,{ path: path.join(SHOTS, 'phone-home.png'), fullPage: true })
  check('phone: no console errors', errors.length === 0, errors.join(' || '))
  await context.close()
}

// ---------- Optional chart fields (T4.1a) ----------

/** Plot details the field checks need: traces, shapes, annotations, keys and notes. */
async function inspectFields(page, id) {
  return page.evaluate(({ cid, pendingUi }) => {
    const fig = document.getElementById(`chart-${cid}`)
    if (!fig) return null
    const plot = fig.querySelector('.js-plotly-plot')
    const txt = (s) => fig.querySelector(s)?.textContent?.replace(/\s+/g, ' ').trim() ?? null
    const tables = [...fig.querySelectorAll('.table-view .table-scroll')]
    return {
      state: fig.dataset.state,
      traces: plot
        ? plot.data.map((t) => ({
            name: t.name ?? null,
            type: t.type,
            mode: t.mode ?? null,
            orientation: t.orientation ?? null,
            showlegend: t.showlegend !== false,
            hoverinfo: t.hoverinfo ?? null,
            dash: t.line?.dash ?? null,
            lineColor: t.line?.color ?? null,
            markerColor: t.marker?.color ?? null,
            symbol: t.marker?.symbol ?? null,
            pattern: t.marker?.pattern ?? null,
            x: t.x ?? null,
            y: t.y ?? null,
            customdata: t.customdata ?? null,
          }))
        : [],
      shapes: (plot?.layout?.shapes ?? []).map((s) => ({ xref: s.xref, yref: s.yref, x0: s.x0, y0: s.y0, dash: s.line?.dash ?? null })),
      annotations: (plot?.layout?.annotations ?? []).map((a) => ({ text: a.text, textangle: a.textangle ?? 0 })),
      xtype: plot?._fullLayout?.xaxis?.type ?? null,
      xticktext: plot?.layout?.xaxis?.ticktext ?? null,
      prelimNote: txt('.chart-key-prelim'),
      keyItems: [...fig.querySelectorAll('.chart-events li')].map((li) => ({
        text: li.textContent.replace(/\s+/g, ' ').trim(),
        optional: li.classList.contains('is-optional'),
      })),
      rank: txt('.chart-rank'),
      // The retired pending-clearance field draws nothing on a card (F-20261129-13).
      pendingUi: fig.querySelectorAll(pendingUi).length,
      cardText: fig.textContent?.replace(/\s+/g, ' ').trim() ?? '',
      meta: txt('.chart-meta'),
      // "Answers question 9.2" sits above the chart title (design track, item 1).
      questions: txt('.chart-questions'),
      eventsTableRows: tables[1] ? tables[1].querySelectorAll('tbody tr').length : 0,
    }
  }, { cid: id, pendingUi: PENDING_UI })
}

const byName = (info, name) => info.traces.filter((t) => t.name === name)
const INTERNAL_ID = /\b(G\d+(\.\d+)?|X\d+|T\d+\.\d+[a-z]?|D\d{1,2})\b/

/**
 * The fallbacks are final (DECISIONS.md C1 to C4, F-20261129-13): no page
 * shows a pending-clearance banner, badge or card line, or the old "waiting
 * for the professor" wording, even next to a chart that still has the retired
 * field (two fixtures keep it on purpose).
 */
const PENDING_UI = '.pending-banner, .pending-badge, .pending-mark, .chart-pending, .status-pending'
const PENDING_WORDS = /pending clearance|waiting for (?:our |the )?(?:professor|clearance)|until (?:the|our) professor|professor(?:'s)? (?:approval|guidance|clearance|clears|says)/i
const pendingWordsIn = (text) => (text ?? '').replace(/\s+/g, ' ').match(PENDING_WORDS)?.[0] ?? null

async function fieldFixtures(browser) {
  const { context, page, errors } = await openPage(browser)
  const ids = ['fixture-forecast', 'fixture-preliminary', 'fixture-prelim-bar', 'fixture-monthly', 'fixture-points', 'fixture-mixed-x']
  await page.goto(`${BASE}/case-study`)
  await waitCharts(page, ids)

  // Forecast series with preliminary_x: only the forecast series is marked.
  const f = await inspectFields(page, 'fixture-forecast')
  check('fields: forecast fixture renders', f?.state === 'ready', f?.state)
  const outlook = byName(f, 'Senegal outlook (test)')
  const main = outlook.find((t) => t.showlegend)
  check('fields: forecast series is dotted', main?.dash === 'dot', main?.dash)
  check('fields: estimate and forecast years leave the solid part of the forecast line', JSON.stringify(main?.y) === JSON.stringify([10, 11, null, null, null, null]), JSON.stringify(main?.y))
  const segment = f.traces.find((t) => t.hoverinfo === 'skip' && String(t.name).includes('(estimate or forecast)'))
  check('fields: lighter dotted segment for the forecast years', !!segment && /^rgba\(.*0\.55\)$/.test(segment.lineColor) && segment.dash === 'dot', JSON.stringify(segment))
  const open = outlook.find((t) => !t.showlegend && t.mode?.startsWith('markers'))
  check('fields: open markers with "estimate or forecast" in the tooltip', !!open && String(open.symbol).endsWith('-open') && JSON.stringify(open.x) === '[2025,2026,2027,2028]' && open.customdata.every((c) => c.endsWith('(estimate or forecast)')), JSON.stringify(open))
  check('fields: series that are not forecasts keep their 2025 point', byName(f, 'Senegal').length === 1 && byName(f, 'Senegal')[0].y.at(-1) === 12 && byName(f, "Côte d'Ivoire").length === 1)
  check('fields: key line explains the lighter marks', f.prelimNote === 'Lighter dotted lines with open markers are estimates and forecasts (2025 to 2028).', f.prelimNote)
  check('fields: one event without a y is a dotted vertical line with a rotated label', f.shapes.some((s) => s.xref === 'x' && s.x0 === 2021 && s.dash === 'dot') && f.annotations.some((a) => a.text === 'Test line event' && a.textangle === -90) && f.keyItems.length === 0, JSON.stringify([f.shapes, f.annotations]))
  check('fields: events table in the table view', f.eventsTableRows === 1, f.eventsTableRows)
  check('fields: rank with no worldwide rank says so', f.rank?.includes('3rd of 9 in Sub-Saharan Africa') && f.rank.includes('No worldwide rank is available') && !f.rank.includes('worldwide and'), f.rank)
  check(
    'fields: a chart that still has the retired pending-clearance field shows no badge, card line or pending wording',
    f.pendingUi === 0 && !pendingWordsIn(f.cardText),
    `${f.pendingUi} pending elements, words: ${pendingWordsIn(f.cardText)}`,
  )
  check(
    'fields: question numbers only, no checklist ids (above the title)',
    f.questions === 'Answers question 9.2' && !INTERNAL_ID.test(f.questions) && !INTERNAL_ID.test(f.meta ?? ''),
    `${f.questions} / ${f.meta}`,
  )

  // preliminary_x without forecast series: every series is marked, and the
  // "preliminary" continuation series keeps Senegal's color.
  const p = await inspectFields(page, 'fixture-preliminary')
  const contin = byName(p, 'Senegal, 2025 preliminary').find((t) => t.showlegend)
  check('fields: preliminary series keeps the color of the series it continues', contin?.lineColor === COLORS.SEN && contin?.dash === 'dot', JSON.stringify(contin))
  const civOpen = byName(p, "Côte d'Ivoire").find((t) => !t.showlegend && t.mode?.startsWith('markers'))
  check('fields: every series is marked when there is no forecast series', JSON.stringify(civOpen?.x) === '[2025]' && civOpen.customdata[0].endsWith('(preliminary)'), JSON.stringify(civOpen))
  check('fields: key line for preliminary values', p.prelimNote === 'Lighter dotted lines with open markers are preliminary values (2025).', p.prelimNote)
  check(
    'fields: an unknown id in the retired field shows nothing either, never the id',
    p.pendingUi === 0 && !pendingWordsIn(p.cardText) && !p.cardText.includes('T9.9'),
    `${p.pendingUi} pending elements, words: ${pendingWordsIn(p.cardText)}, id shown: ${p.cardText.includes('T9.9')}`,
  )
  const caseStudy = await page.evaluate((sel) => ({ ui: document.querySelectorAll(sel).length, text: document.getElementById('main')?.textContent ?? '' }), PENDING_UI)
  check(
    'fields: no pending banner or wording on a page whose charts still have the retired field (/case-study)',
    caseStudy.ui === 0 && !pendingWordsIn(caseStudy.text),
    `${caseStudy.ui} pending elements, words: ${pendingWordsIn(caseStudy.text)}`,
  )

  const b = await inspectFields(page, 'fixture-prelim-bar')
  const bar = byName(b, 'Senegal, 2025 preliminary')[0]
  check('fields: preliminary bar is lighter and hatched in Senegal blue', Array.isArray(bar?.markerColor) && /^rgba/.test(bar.markerColor[0]) && JSON.stringify(bar.pattern?.shape) === '["/"]' && bar.pattern?.fgcolor === COLORS.SEN, JSON.stringify(bar))
  check('fields: key line for hatched bars', b.prelimNote === 'Lighter, hatched bars are preliminary (2025).', b.prelimNote)

  const m = await inspectFields(page, 'fixture-monthly')
  check('fields: "YYYY-MM" months get a date axis', m.xtype === 'date', m.xtype)
  check('fields: a dashed series in a bar chart is a line over the bars', byName(m, 'Test line over the bars').some((t) => t.type === 'scatter' && t.dash === 'dot') && m.traces.filter((t) => t.type === 'bar').length === 2, JSON.stringify(m.traces.map((t) => [t.name, t.type])))
  check('fields: three month events, each a line with a rotated label', m.shapes.length === 3 && m.annotations.filter((a) => a.textangle === -90).length === 3, JSON.stringify([m.shapes, m.annotations]))

  const pt = await inspectFields(page, 'fixture-points')
  const evTrace = pt.traces.find((t) => t.name === 'Events')
  check('fields: events with a y are markers on the line', evTrace?.x?.length === 4 && !evTrace.showlegend, JSON.stringify(evTrace))
  check('fields: events are numbered in date order on the chart', ['<b>1</b>', '<b>2</b>', '<b>3</b>', '<b>4</b>'].every((t) => pt.annotations.some((a) => a.text === t)))
  check('fields: event key lists every event with its date', pt.keyItems.length === 4 && pt.keyItems[0].text.startsWith('1') && pt.keyItems[1].text.includes('3 Mar 2002') && pt.keyItems[3].optional, JSON.stringify(pt.keyItems))
  check('fields: reference line with its label', pt.shapes.some((s) => s.yref === 'y' && s.y0 === 10) && pt.annotations.some((a) => a.text === 'Test 2000 level'), JSON.stringify(pt.shapes))

  const x = await inspectFields(page, 'fixture-mixed-x')
  check('fields: a long text x label wraps onto two lines', Array.isArray(x.xticktext) && String(x.xticktext.at(-1)).includes('<br>') && x.xticktext[0] === '2021', JSON.stringify(x.xticktext))

  await page.locator('#chart-fixture-points').scrollIntoViewIfNeeded()
  await shot(page.locator('#chart-fixture-points'), { path: path.join(SHOTS, 'desktop-fixture-points.png') })
  await shot(page.locator('#chart-fixture-forecast'), { path: path.join(SHOTS, 'desktop-fixture-forecast.png') })
  check('fields: no console errors', errors.length === 0, errors.join(' || '))
  await context.close()
}

// ---------- Values of exactly 0 next to missing values (F-20261125-16) ----------

const fixtureFile = (id) => JSON.parse(fs.readFileSync(path.join(FIX, 'charts', `${id}.json`), 'utf8'))

/**
 * A bar chart as drawn: per bar trace and per point, the bar's box and its
 * label (null when it has none), where the value 0 sits on the page, the key
 * under the chart and the rows of the table view.
 */
async function zeroBars(page, id) {
  return page.evaluate((cid) => {
    const fig = document.getElementById(`chart-${cid}`)
    const plot = fig?.querySelector('.js-plotly-plot')
    if (!plot) return null
    const rect = (e) => {
      const r = e.getBoundingClientRect()
      return { l: r.left, r: r.right, t: r.top, b: r.bottom, cx: r.left + r.width / 2, cy: r.top + r.height / 2 }
    }
    const bars = plot.data.filter((t) => t.type === 'bar')
    const horizontal = bars[0]?.orientation === 'h'
    const fl = plot._fullLayout
    const area = plot.querySelector('.nsewdrag').getBoundingClientRect()
    return {
      horizontal,
      // The value 0 on the page: an x for horizontal bars, a y for vertical ones.
      zeroAt: horizontal ? area.left + fl.xaxis.d2p(0) : area.top + fl.yaxis.d2p(0),
      traces: bars.map((t) => ({ name: t.name, text: t.text ?? null, textposition: t.textposition ?? null })),
      // Plotly keeps one point per value (a null included), so point i is value i.
      points: [...plot.querySelectorAll('.barlayer .trace')].map((tr) =>
        [...tr.querySelectorAll('.point')].map((p) => {
          const label = p.querySelector('text.bartext')
          return {
            bar: rect(p.querySelector('path')),
            label: label ? { text: label.textContent, ...rect(label), size: getComputedStyle(label).fontSize } : null,
          }
        }),
      ),
      key: fig.querySelector('.chart-key')?.textContent?.replace(/\s+/g, ' ').trim() ?? null,
      rows: [...fig.querySelectorAll('.table-view tbody tr')].map((tr) => [...tr.children].map((c) => c.textContent.trim())),
    }
  }, id)
}

/** A line chart as drawn: the traces' values, the markers drawn with a visible size (x value, y pixel), and the table rows. */
async function zeroLine(page, id) {
  return page.evaluate((cid) => {
    const fig = document.getElementById(`chart-${cid}`)
    const plot = fig?.querySelector('.js-plotly-plot')
    if (!plot) return null
    const fl = plot._fullLayout
    const area = plot.querySelector('.nsewdrag').getBoundingClientRect()
    const seen = (p) => {
      const r = p.getBoundingClientRect()
      return r.width > 0.5 && r.height > 0.5
    }
    return {
      traces: plot.data.map((t) => ({ name: t.name, y: t.y, connectgaps: t.connectgaps ?? null })),
      markers: [...plot.querySelectorAll('.scatterlayer .trace')].map((tr) =>
        [...tr.querySelectorAll('path.point')].filter(seen).map((p) => {
          const r = p.getBoundingClientRect()
          return { x: Math.round(fl.xaxis.p2d(r.left + r.width / 2 - area.left)), y: r.top + r.height / 2 }
        }),
      ),
      zeroY: area.top + fl.yaxis.d2p(0),
      rows: [...fig.querySelectorAll('.table-view tbody tr')].map((tr) => [...tr.children].map((c) => c.textContent.trim())),
    }
  }, id)
}

/** Hover over a category (bars) or an x value (lines) and return the tooltip's lines. */
async function hoverLines(page, id, at) {
  await page.locator(`#chart-${id} .js-plotly-plot`).evaluate((e) => e.scrollIntoView({ block: 'center' }))
  await page.waitForTimeout(200)
  const pos = await page.evaluate(
    ({ cid, at }) => {
      const plot = document.querySelector(`#chart-${cid} .js-plotly-plot`)
      const fl = plot._fullLayout
      const area = plot.querySelector('.nsewdrag').getBoundingClientRect()
      return plot.data[0]?.orientation === 'h'
        ? { x: area.left + area.width / 2, y: area.top + fl.yaxis.d2p(at) }
        : { x: area.left + fl.xaxis.d2p(at), y: area.top + area.height / 2 }
    },
    { cid: id, at },
  )
  await page.mouse.move(pos.x, pos.y)
  await page.waitForTimeout(350)
  const lines = await page.evaluate((cid) => [...document.querySelectorAll(`#chart-${cid} .hoverlayer text`)].map((t) => t.textContent), id)
  await page.mouse.move(2, 2)
  await page.waitForTimeout(150)
  return lines
}

/**
 * Every bar of the file that is exactly 0 carries a "0" label at the axis,
 * where the bar starts, and no other bar has one (a null, a tiny 0.01 or any
 * other value). Returns a list of problems.
 */
function zeroLabelProblems(file, drawn) {
  const problems = []
  const series = file.data.series
  if (drawn.points.length !== series.length) return [`${drawn.points.length} bar traces drawn for ${series.length} series`]
  series.forEach((s, k) => {
    const pts = drawn.points[k]
    if (pts.length !== s.y.length) problems.push(`${s.name}: ${pts.length} points for ${s.y.length} values`)
    s.y.forEach((v, i) => {
      const p = pts[i]
      if (!p) return
      if (v !== 0) {
        if (p.label) problems.push(`${s.name} ${s.x[i]} (${v}) has a label "${p.label.text}"`)
        return
      }
      if (!p.label || p.label.text !== '0') {
        problems.push(`${s.name} ${s.x[i]} is 0 but has no "0" label`)
        return
      }
      const l = p.label
      // Vertical bars: centered on the bar, sitting on the zero line. Horizontal
      // bars: just right of the zero line, centered on the bar's row.
      const placed = drawn.horizontal
        ? l.l >= drawn.zeroAt - 1 && l.l - drawn.zeroAt <= 8 && Math.abs(l.cy - p.bar.cy) <= 2
        : Math.abs(l.cx - p.bar.cx) <= 1.5 && l.b <= drawn.zeroAt + 1 && drawn.zeroAt - l.b <= 6
      if (!placed) problems.push(`${s.name} ${s.x[i]}: "0" label at ${JSON.stringify(l)}, bar ${JSON.stringify(p.bar)}, zero at ${drawn.zeroAt}`)
    })
  })
  return problems
}

async function zeroFixtures(browser) {
  const ids = ['fixture-zero-bar', 'fixture-zero-hbar', 'fixture-zero-stacked', 'fixture-zero-line', 'fixture-bar', 'fixture-stacked-bar']
  for (const size of ['desktop', 'phone']) {
    const { context, page, errors } = await openPage(browser, { mobile: size === 'phone' })
    const tag = `zero (${size})`
    // fixture-stacked-bar is on page 3, the rest on the FDI page.
    await page.goto(`${BASE}/fdi`)
    await waitCharts(page, ids.filter((id) => id !== 'fixture-stacked-bar'))
    const fontSize = size === 'phone' ? '11px' : '12px'

    // Grouped bars, vertical (a negative and a tiny 0.01 nearby) and horizontal.
    for (const id of ['fixture-zero-bar', 'fixture-zero-hbar']) {
      const file = fixtureFile(id)
      const d = await zeroBars(page, id)
      check(`${tag}: ${id} is drawn ${id.endsWith('hbar') ? 'horizontal' : 'vertical'}`, d && d.horizontal === id.endsWith('hbar'), JSON.stringify(d?.horizontal))
      if (!d) continue
      const problems = zeroLabelProblems(file, d)
      check(`${tag}: ${id}: every bar of exactly 0 has a "0" at the axis, no null or other bar has one`, problems.length === 0, problems.join(' | '))
      const sizes = d.points.flat().filter((p) => p.label).map((p) => p.label.size)
      check(`${tag}: ${id}: the "0" labels use the tick label size (${fontSize})`, sizes.length > 0 && sizes.every((s) => s === fontSize), sizes.join(','))
      check(`${tag}: ${id}: grouped bars get no key line for zeros`, d.key === null, d.key)
      // Table view: a 0 reads "0", a null reads "n/a".
      const want = file.data.series[0].x.map((x, i) => [String(x), ...file.data.series.map((s) => (s.y[i] === null ? 'n/a' : s.y[i] === 0 ? '0' : null))])
      const tableOk = want.every((w, r) => w.every((c, j) => c === null || d.rows[r]?.[j] === c))
      check(`${tag}: ${id}: the table shows 0 as "0" and a missing value as "n/a"`, tableOk && d.rows.length === want.length, JSON.stringify(d.rows))
    }

    // Stacked bars: no label inside the stack, the key names the zeros.
    const st = await zeroBars(page, 'fixture-zero-stacked')
    check(`${tag}: stacked bars draw no label inside the stack`, st && st.points.flat().every((p) => !p.label) && st.traces.every((t) => t.text === null), JSON.stringify(st?.traces))
    check(`${tag}: stacked bars name their zeros in the key (not the missing value)`, st?.key === 'Invented part two is 0, not missing, in 2002 and 2004.', st?.key)
    check(`${tag}: stacked table shows 0 as "0" and a missing value as "n/a"`, JSON.stringify(st?.rows.slice(0, 2)) === JSON.stringify([['2001', '1', 'n/a', '2'], ['2002', '1', '0', '2']]), JSON.stringify(st?.rows))

    // Lines: a 0 stays a point at zero, a null stays a gap, a lone value gets a dot.
    const ln = await zeroLine(page, 'fixture-zero-line')
    const lf = fixtureFile('fixture-zero-line')
    check(
      `${tag}: line keeps every 0 as 0 and every null as a gap (no connected gaps)`,
      ln && lf.data.series.every((s, k) => JSON.stringify(ln.traces[k]?.y) === JSON.stringify(s.y) && ln.traces[k]?.connectgaps === false),
      JSON.stringify(ln?.traces),
    )
    check(
      `${tag}: line draws a dot at a lone value (Senegal 2005) and at a lone 0 (Côte d'Ivoire 2004), plus the end points`,
      ln && JSON.stringify(ln.markers[0]?.map((m) => m.x)) === '[2005,2015]' && JSON.stringify(ln.markers[1]?.map((m) => m.x)) === '[2004,2015]',
      JSON.stringify(ln?.markers.map((t) => t.map((m) => m.x))),
    )
    const lone0 = ln?.markers[1]?.find((m) => m.x === 2004)
    check(`${tag}: the lone 0 is drawn at zero`, !!lone0 && Math.abs(lone0.y - ln.zeroY) <= 1.5, `${lone0?.y} vs ${ln?.zeroY}`)
    check(`${tag}: line table shows 0 as "0" and a missing value as "n/a"`, JSON.stringify(ln?.rows[3]) === JSON.stringify(['2004', 'n/a', '0']), JSON.stringify(ln?.rows[3]))

    // Charts without a 0 draw as before: no label settings, no labels, no key.
    const plain = await zeroBars(page, 'fixture-bar')
    check(`${tag}: a bar chart without a 0 gets no labels or label settings`, plain && plain.traces.every((t) => t.text === null && t.textposition === null) && plain.points.flat().every((p) => !p.label) && plain.key === null, JSON.stringify(plain?.traces))

    if (size === 'desktop') {
      // Tooltips: a 0 is listed as "0", a null is left out.
      const b = await hoverLines(page, 'fixture-zero-bar', 'Cat B')
      check('zero (desktop): tooltip lists a 0 bar as "0" and leaves the null bar out', b.includes('0  Senegal') && !b.some((t) => t.endsWith("Côte d'Ivoire")), b.join(' | '))
      const c = await hoverLines(page, 'fixture-zero-bar', 'Cat C')
      check('zero (desktop): tooltip, the other way round', c.includes("0  Côte d'Ivoire") && !c.some((t) => t.endsWith('Senegal')), c.join(' | '))
      const h = await hoverLines(page, 'fixture-zero-hbar', 'Invented economy with a long name three')
      check('zero (desktop): horizontal bars, tooltip lists the 0 and leaves the null out', h.includes('0  Invented report two') && !h.some((t) => t.endsWith('Invented report one')), h.join(' | '))
      const s2 = await hoverLines(page, 'fixture-zero-stacked', 2002)
      const s1 = await hoverLines(page, 'fixture-zero-stacked', 2001)
      check('zero (desktop): stacked bars, tooltip lists the 0 part and leaves the null part out', s2.includes('0  Invented part two') && !s1.some((t) => t.endsWith('Invented part two')), `${s2.join(' | ')} || ${s1.join(' | ')}`)
      const l4 = await hoverLines(page, 'fixture-zero-line', 2004)
      check('zero (desktop): line tooltip lists a 0 and leaves the gap out', l4.includes("0  Côte d'Ivoire") && !l4.some((t) => t.endsWith('Senegal')), l4.join(' | '))
    } else {
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth)
      check('zero (phone): no sideways scrolling on the FDI page with the zero fixtures', overflow <= 1, overflow)
    }
    for (const id of ['fixture-zero-bar', 'fixture-zero-hbar', 'fixture-zero-stacked', 'fixture-zero-line']) {
      await page.locator(`#chart-${id}`).evaluate((e) => e.scrollIntoView({ block: 'start' }))
      await shot(page.locator(`#chart-${id}`), { path: path.join(SHOTS, `${size}-${id}.png`) })
    }

    // A stacked chart without a 0 gets no key line (page 3).
    await page.goto(`${BASE}/trade`)
    await waitCharts(page, ['fixture-stacked-bar'])
    const plainStack = await zeroBars(page, 'fixture-stacked-bar')
    check(`${tag}: a stacked chart without a 0 gets no key line and no labels`, plainStack && plainStack.key === null && plainStack.points.flat().every((p) => !p.label), plainStack?.key)
    check(`${tag}: no console errors`, errors.length === 0, errors.join(' || '))
    await context.close()
  }
}

// ---------- Peer switcher, colors and year slider (T4.2) ----------

/** Same as darken() in src/lib/colors.ts: mix a #rrggbb color with black. */
function darkenHex(hex, t) {
  const m = /^#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})$/i.exec(hex)
  const ch = (v) => Math.round(parseInt(v, 16) * (1 - t)).toString(16).padStart(2, '0')
  return `#${ch(m[1])}${ch(m[2])}${ch(m[3])}`
}
/** A color and its darker shades (lib/colors.ts SHADE_STEPS). */
const family = (hex) => [hex, darkenHex(hex, 0.3), darkenHex(hex, 0.5)]
const POOL1 = '#e87ba4'

/** Series drawn right now: one legend entry per series (split-off preliminary marks and events left out). */
const drawnNames = (info) => info.traces.filter((t) => t.showlegend && t.name !== 'Events').map((t) => t.name)
const traceOf = (info, name) => info.traces.find((t) => t.showlegend && t.name === name)
const colorOfTrace = (t) => t?.lineColor ?? (typeof t?.markerColor === 'string' ? t.markerColor : null)
const sameSet = (a, b) => JSON.stringify([...a].sort()) === JSON.stringify([...b].sort())

async function sliderState(page, id) {
  return page.evaluate((cid) => {
    const fig = document.getElementById(`chart-${cid}`)
    const plot = fig?.querySelector('.js-plotly-plot')
    const t = plot?.data?.[0]
    return {
      value: fig?.querySelector('.year-slider-value')?.textContent ?? null,
      z: t ? JSON.stringify(t.z) : null,
      zrange: t ? [t.zmin, t.zmax] : null,
      scaleTitle: t?.colorbar?.title?.text ?? null,
      caption: fig?.querySelector('.table-view caption')?.textContent ?? '',
      anchor: fig?.querySelector('.year-slider-anchor')?.textContent?.replace(/\s+/g, ' ').trim() ?? null,
      ticktext: plot?.layout?.yaxis?.ticktext ?? null,
      texttemplate: t?.texttemplate ?? null,
      cellFont: t?.textfont?.size ?? null,
      // What the cells, tooltips and table print, and the color bar labels Plotly drew (with "inside the svg").
      text: t?.text ?? null,
      tableCells: [...(fig?.querySelectorAll('.table-view tbody tr') ?? [])].map((tr) => [...tr.querySelectorAll('th, td')].map((c) => c.textContent.trim())),
      barLabels: (() => {
        const svg = plot?.querySelector('.main-svg')?.getBoundingClientRect()
        if (!svg) return []
        return [...plot.querySelectorAll('.colorbar .cbaxis text')]
          .filter((n) => n.textContent)
          .map((n) => {
            const b = n.getBoundingClientRect()
            // Plotly tilts crowded labels with a rotate() in their transform.
            const turn = /rotate\(\s*(-?[\d.]+)/.exec(n.getAttribute('transform') ?? '')
            return {
              text: n.textContent,
              inside: b.left >= svg.left - 0.5 && b.right <= svg.right + 0.5 && b.top >= svg.top - 0.5 && b.bottom <= svg.bottom + 0.5,
              level: !turn || Math.abs(Number(turn[1])) < 0.5,
            }
          })
      })(),
    }
  }, id)
}

/**
 * A printed heatmap number ("109.3", "0.0000345", "1,234") is the file's
 * value rounded for display: 1 decimal from 100, 2 from 1, 3 significant
 * digits below 1. Checked by reading the number back, not by the app's rule.
 */
function printsValue(printed, value) {
  if (value === null || value === undefined) return printed === 'n/a'
  const p = Number(String(printed).replace(/,/g, ''))
  if (!Number.isFinite(p)) return false
  const a = Math.abs(value)
  const tol = a >= 1000 ? 0.5 : a >= 100 ? 0.05 : a >= 1 ? 0.005 : a * 0.005
  return Math.abs(p - value) <= tol + 1e-12
}

/** The first cell where a printed matrix does not show the file's values, or null. */
function printedMismatch(printed, values) {
  if (!Array.isArray(printed) || printed.length !== values.length) return `has ${Array.isArray(printed) ? printed.length : 0} rows, the file ${values.length}`
  for (let i = 0; i < values.length; i++) {
    for (let j = 0; j < values[i].length; j++) {
      if (!printsValue(printed[i]?.[j], values[i][j])) return `row ${i + 1}, column ${j + 1} prints ${printed[i]?.[j]}, the file has ${values[i][j]}`
    }
  }
  return null
}

async function controlFixtures(browser) {
  const { context, page, errors } = await openPage(browser)
  const ids = ['fixture-variants', 'fixture-measures', 'fixture-band', 'fixture-fixed-set', 'fixture-one-peer', 'fixture-world', 'fixture-switcher-prelim']
  await page.goto(`${BASE}/fdi`)
  await waitCharts(page, ids)

  // Several series of one country: same color, the same variant gets the same line style in every country.
  let v = await inspectFields(page, 'fixture-variants')
  const A = (c) => `${c}: test source A`
  const B = (c) => `${c}: test source B`
  check(
    'colors: default view draws Senegal, the default peers and the median, not Benin',
    sameSet(drawnNames(v), [A('Senegal'), A("Côte d'Ivoire"), B('Senegal'), B("Côte d'Ivoire"), B('Ghana'), 'Median of test economies']),
    drawnNames(v).join(' | '),
  )
  check(
    "colors: both of Senegal's series are Senegal blue, both of Côte d'Ivoire's orange",
    [A('Senegal'), B('Senegal')].every((n) => traceOf(v, n)?.lineColor === COLORS.SEN) &&
      [A("Côte d'Ivoire"), B("Côte d'Ivoire")].every((n) => traceOf(v, n)?.lineColor === COLORS.CIV) &&
      traceOf(v, B('Ghana'))?.lineColor === COLORS.GHA,
    JSON.stringify(v.traces.map((t) => [t.name, t.lineColor])),
  )
  check(
    'colors: source A is solid and source B dashed in every country',
    [A('Senegal'), A("Côte d'Ivoire")].every((n) => traceOf(v, n)?.dash === 'solid') &&
      [B('Senegal'), B("Côte d'Ivoire"), B('Ghana')].every((n) => traceOf(v, n)?.dash === 'dash'),
    JSON.stringify(v.traces.map((t) => [t.name, t.dash])),
  )
  check('colors: a median without an iso3 is a gray reference', traceOf(v, 'Median of test economies')?.lineColor === COLORS.AGG)
  let info = await inspect(page, 'fixture-variants')
  check('switcher: folded summary names the peers and offers more', info.switcherOpen === false && info.switcherSummary?.includes("Côte d'Ivoire and Ghana") && info.switcherSummary.includes('Add or remove countries'), info.switcherSummary)
  await openSwitcher(page, 'fixture-variants')
  const chips = await page.locator('#chart-fixture-variants input[data-iso3]').evaluateAll((els) => els.map((e) => e.dataset.iso3))
  check('switcher: one chip per country, not per series', sameSet(chips, ['CIV', 'GHA', 'BEN']), chips.join(','))
  await clickChip(page, 'fixture-variants', 'CIV')
  v = await inspectFields(page, 'fixture-variants')
  check("switcher: one chip hides both of a country's series", !drawnNames(v).some((n) => n.startsWith("Côte d'Ivoire")), drawnNames(v).join(' | '))
  check('switcher: the other lines keep their colors and styles', traceOf(v, B('Senegal'))?.lineColor === COLORS.SEN && traceOf(v, B('Senegal'))?.dash === 'dash' && traceOf(v, B('Ghana'))?.lineColor === COLORS.GHA)
  await clickChip(page, 'fixture-variants', 'BEN')
  v = await inspectFields(page, 'fixture-variants')
  const ben = traceOf(v, B('Benin'))
  check('switcher: an added country takes a switcher color (never Senegal blue) and its variant style', ben?.lineColor === POOL1 && ben.dash === 'dash', JSON.stringify(ben))
  await clickSwitcherButton(page, 'fixture-variants', 'Senegal only')
  v = await inspectFields(page, 'fixture-variants')
  check('switcher: "Senegal only" keeps all of Senegal\'s series and the median', sameSet(drawnNames(v), [A('Senegal'), B('Senegal'), 'Median of test economies']), drawnNames(v).join(' | '))
  await clickSwitcherButton(page, 'fixture-variants', 'Default view')
  v = await inspectFields(page, 'fixture-variants')
  check('switcher: "Default view" brings the default lines back', drawnNames(v).length === 6 && !drawnNames(v).includes(B('Benin')), drawnNames(v).join(' | '))

  // One country only: the color names the measure group, the line style the variant.
  const m = await inspectFields(page, 'fixture-measures')
  const mc = (n) => [traceOf(m, n)?.lineColor, traceOf(m, n)?.dash]
  check(
    'colors: one-country chart groups "Imports: ..." and "Exports: ..." by color, sources by line style',
    JSON.stringify([mc('Imports: test source A'), mc('Imports: test source B'), mc('Exports: test source A'), mc('Exports: test source B')]) ===
      JSON.stringify([[COLORS.SEN, 'solid'], [COLORS.SEN, 'dash'], [COLORS.CIV, 'solid'], [COLORS.CIV, 'dash']]),
    JSON.stringify(m.traces.map((t) => [t.name, t.lineColor, t.dash])),
  )
  check(
    'colors: "Name (qualifier)" series share a color, and "style": "dashed" draws a dashed line',
    JSON.stringify([mc('Test total (first source)'), mc('Test total (second source)')]) === JSON.stringify([[COLORS.GHA, 'solid'], [COLORS.GHA, 'dash']]),
    JSON.stringify([mc('Test total (first source)'), mc('Test total (second source)')]),
  )
  check('switcher: none on a chart without the flag', !(await inspect(page, 'fixture-measures')).switcher)

  // Band edges take the color of the line they bound. Look-alike references get a darker gray.
  const b = await inspectFields(page, 'fixture-band')
  const bc = (n) => [traceOf(b, n)?.lineColor, traceOf(b, n)?.dash]
  check(
    'colors: both band edges match the estimate they bound, the second estimate has its own color',
    JSON.stringify([bc('Test estimate'), bc('95% band, lower'), bc('95% band, upper'), bc('Test second estimate')]) ===
      JSON.stringify([[COLORS.SEN, 'solid'], [COLORS.SEN, 'dot'], [COLORS.SEN, 'dot'], [COLORS.CIV, 'solid']]),
    JSON.stringify(b.traces.map((t) => [t.name, t.lineColor, t.dash])),
  )
  check(
    'colors: two dashed gray benchmarks are told apart by shade',
    bc('Class benchmark (test)')[0] === COLORS.AGG && bc('Second benchmark (test)')[0] === darkenHex(COLORS.AGG, 0.3) && bc('Second benchmark (test)')[1] === 'dash',
    JSON.stringify([bc('Class benchmark (test)'), bc('Second benchmark (test)')]),
  )

  // A fixed set with countries outside peers.json keeps every economy and gets no switcher.
  const f = await inspectFields(page, 'fixture-fixed-set')
  info = await inspect(page, 'fixture-fixed-set')
  check('switcher: none on a fixed set with countries outside the peer list, and every economy is drawn', !info.switcher && drawnNames(f).length === 5, `${info.switcher} ${drawnNames(f).join(' | ')}`)
  check(
    "colors: no other country takes Senegal's blue, and the median bar is gray",
    colorOfTrace(traceOf(f, 'Senegal')) === COLORS.SEN && ['Nigeria', 'South Africa', "Côte d'Ivoire"].every((n) => colorOfTrace(traceOf(f, n)) !== COLORS.SEN) && colorOfTrace(traceOf(f, 'Median of the test set')) === COLORS.AGG,
    JSON.stringify(f.traces.map((t) => [t.name, colorOfTrace(t)])),
  )
  info = await inspect(page, 'fixture-one-peer')
  check('switcher: none when only one country can be chosen', !info.switcher && info.traces.length === 2, `${info.switcher} ${info.traces.length}`)

  // Region and world aggregates, and a country named in the takeaway.
  let w = await inspectFields(page, 'fixture-world')
  check(
    'switcher: a country named in the takeaway starts on the chart (Niger), a similar name does not (Nigeria)',
    drawnNames(w).includes('Niger') && !drawnNames(w).includes('Nigeria') && !drawnNames(w).includes('Benin'),
    drawnNames(w).join(' | '),
  )
  check('switcher: the named country gets a switcher color', traceOf(w, 'Niger')?.lineColor === POOL1, traceOf(w, 'Niger')?.lineColor)
  check(
    'colors: region dashed gray, world dotted gray',
    traceOf(w, 'Sub-Saharan Africa (test aggregate)')?.lineColor === COLORS.AGG && traceOf(w, 'Sub-Saharan Africa (test aggregate)')?.dash === 'dash' && traceOf(w, 'World (test aggregate)')?.lineColor === COLORS.AGG && traceOf(w, 'World (test aggregate)')?.dash === 'dot',
  )
  await openSwitcher(page, 'fixture-world')
  const groups = await page.locator('#chart-fixture-world .peer-group').evaluateAll((els) =>
    els.map((g) => ({ label: g.querySelector('.peer-group-label')?.textContent, chips: [...g.querySelectorAll('label.chip')].map((c) => c.textContent.trim()) })),
  )
  const region = groups.find((g) => g.label === 'Region and world')
  check('switcher: World is named World, under "Region and world", next to Sub-Saharan Africa', JSON.stringify(region?.chips) === JSON.stringify(['Sub-Saharan Africa', 'World']), JSON.stringify(groups))
  info = await inspect(page, 'fixture-world')
  check('switcher: summary lists Niger and World and no aggregate twice', info.switcherSummary?.includes('Niger') && info.switcherSummary.includes('World') && (info.switcherSummary.match(/Sub-Saharan Africa/g) ?? []).length === 1, info.switcherSummary)
  check('switcher: no internal ids in the picker', !INTERNAL_ID.test((await page.locator('#chart-fixture-world .peer-switcher').textContent()) ?? ''))

  // G1.4: preliminary points stay lighter for every country the switcher adds.
  await clickChip(page, 'fixture-switcher-prelim', 'BEN')
  let p = await inspectFields(page, 'fixture-switcher-prelim')
  const benOpen = p.traces.find((t) => t.name === 'Benin' && !t.showlegend && String(t.mode).startsWith('markers'))
  check('switcher: an added country\'s 2025 point is drawn as preliminary (open marker, "(preliminary)" tooltip)', JSON.stringify(benOpen?.x) === '[2025]' && String(benOpen.symbol).endsWith('-open') && benOpen.customdata[0].endsWith('(preliminary)'), JSON.stringify(benOpen))
  const senPre = traceOf(p, 'Senegal, 2025 preliminary')
  check('switcher: Senegal\'s preliminary series stays Senegal blue and dotted', senPre?.lineColor === COLORS.SEN && senPre.dash === 'dot', JSON.stringify(senPre))
  check('switcher: the key line for preliminary values stays', p.prelimNote === 'Lighter dotted lines with open markers are preliminary values (2025).', p.prelimNote)
  await clickSwitcherButton(page, 'fixture-switcher-prelim', 'Senegal only')
  p = await inspectFields(page, 'fixture-switcher-prelim')
  check('switcher: "Senegal only" keeps the preliminary series and its key line', sameSet(drawnNames(p), ['Senegal', 'Senegal, 2025 preliminary']) && !!p.prelimNote, `${drawnNames(p).join(' | ')} / ${p.prelimNote}`)
  await page.locator('#chart-fixture-variants').scrollIntoViewIfNeeded()
  await shot(page.locator('#chart-fixture-variants'), { path: path.join(SHOTS, 'desktop-fixture-variants.png') })

  // Year slider: opens on the year the takeaway names, and offers the way back.
  await page.goto(`${BASE}/comparative-advantage`)
  await waitCharts(page, ['fixture-slider', 'mock-heatmap'])
  let s = await sliderState(page, 'fixture-slider')
  check('slider: opens on the year the takeaway names (2005), not the last year', s.value === '2005' && s.caption.includes('Showing 2005'), `${s.value} / ${s.caption}`)
  check('slider: the year is in the figure itself (color bar title)', String(s.scaleTitle).endsWith(', 2005'), s.scaleTitle)
  check('slider: no "takeaway describes" line on the takeaway\'s own year', s.anchor === null, s.anchor)
  await page.locator('#chart-fixture-slider input[type=range]').focus()
  await page.keyboard.press('End')
  await page.waitForTimeout(300)
  s = await sliderState(page, 'fixture-slider')
  check('slider: on another year, a line says which year the takeaway describes', s.value === '2009' && s.anchor?.startsWith('The takeaway describes 2005.') && s.anchor.includes('Show 2005'), `${s.value} / ${s.anchor}`)
  await page.locator('#chart-fixture-slider .year-slider-anchor button').click()
  await page.waitForTimeout(300)
  s = await sliderState(page, 'fixture-slider')
  check('slider: "Show 2005" goes back', s.value === '2005' && s.anchor === null, `${s.value} / ${s.anchor}`)
  check('switcher and slider: no console errors', errors.length === 0, errors.join(' || '))
  await context.close()
}

/** The page each section's charts are on (src/lib/pages.ts). */
const SECTION_PATH = {
  1: '/profile',
  2: '/macro',
  3: '/trade',
  gravity: '/trade',
  4: '/comparative-advantage',
  5: '/value-chains',
  6: '/fdi',
  7: '/trade-policy',
  9: '/case-study',
  home: '/',
}

const plainWords = (s) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[‘’`]/g, "'").toLowerCase()
const escapeRe = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')

/**
 * The switcher a real chart should get, worked out here from the chart file and
 * config/peers.json (not from the app code): null when it should have none.
 */
function expectedSwitcher(c, peers) {
  const focus = peers.focus
  const aggs = new Set(['WLD', 'SSF', 'SSA', peers.regional_aggregate?.code, ...Object.keys(peers.bloc_facts ?? {})].filter(Boolean).map((x) => x.toUpperCase()))
  const keys = [...new Set(c.data.series.filter((s) => s.iso3).map((s) => s.iso3.toUpperCase()))]
  if (!keys.includes(focus)) return null
  const others = keys.filter((k) => k !== focus)
  const outside = others.filter((k) => !aggs.has(k) && !peers.countries[k] && /^[A-Z]{3}$/.test(k))
  const options = others.filter((k) => aggs.has(k) || peers.countries[k])
  if (outside.length || options.length < 2) return null
  const base = options.filter((k) => aggs.has(k) || peers.default_peers.includes(k))
  let text = plainWords([c.title, c.subtitle ?? '', c.takeaway].join(' '))
  const named = []
  const candidates = options.filter((k) => !base.includes(k)).map((k) => [k, plainWords(peers.countries[k].name)]).sort((a, b) => b[1].length - a[1].length)
  for (const [k, n] of candidates) {
    const re = new RegExp(`(^|[^a-z])${escapeRe(n)}(?![a-z])`, 'g')
    if (re.test(text)) {
      named.push(k)
      text = text.replace(re, (all, lead) => lead + ' '.repeat(all.length - lead.length))
    }
  }
  return { options, defaults: new Set([...base, ...named]), aggs }
}

/** Which year the slider should open on: a frame the takeaway names (z's frame first), else z's frame, else the last. */
function expectedStart(c) {
  const keys = Object.keys(c.data.frames).sort((a, b) => Number(a) - Number(b))
  const zFrame = keys.find((k) => JSON.stringify(c.data.frames[k]) === JSON.stringify(c.data.z))
  const named = keys.filter((k) => new RegExp(`(^|[^0-9A-Za-z])${escapeRe(k)}($|[^0-9A-Za-z])`).test(c.takeaway))
  if (named.length) return { keys, start: named.includes(zFrame) ? zFrame : named[named.length - 1], fromTakeaway: true }
  return { keys, start: zFrame ?? keys[keys.length - 1], fromTakeaway: false }
}

/** Everything a reader needs still shows: axis titles, units, note, sources, takeaway and rank. */
async function contextShows(page, c) {
  const i = await inspect(page, c.id)
  const axes = c.type === 'radar' || ((i.xTitle ?? '').trim() !== '' && (i.yTitle ?? '').trim() !== '')
  return axes && i.units?.startsWith('Units:') && i.note?.startsWith('Note:') && /^Sources?:/.test(i.sources ?? '') && i.takeaway?.startsWith('Takeaway.') && (!c.rank || !!i.rank)
}

/** Every flagged real chart on every page that shows it, read from charts/ (so T4.1's pages are covered too). */
async function realControls(browser) {
  const peers = JSON.parse(fs.readFileSync(path.join(ROOT, 'config', 'peers.json'), 'utf8'))
  const focus = peers.focus
  const charts = fs
    .readdirSync(path.join(ROOT, 'charts'))
    .filter((f) => f.endsWith('.json'))
    .map((f) => JSON.parse(fs.readFileSync(path.join(ROOT, 'charts', f), 'utf8')))
    .filter((c) => (c.peer_switcher === true && Array.isArray(c.data?.series)) || (c.type === 'heatmap' && c.year_slider === true && c.data?.frames))
  const byPage = new Map()
  for (const c of charts) {
    const p = SECTION_PATH[String(c.section)]
    if (!p) continue
    if (!byPage.has(p)) byPage.set(p, [])
    byPage.get(p).push(c)
  }

  for (const [pagePath, list] of byPage) {
    const { context, page, errors } = await openPage(browser)
    await page.goto(`${BASE}${pagePath}`)
    await waitAllCharts(page)
    await openFolds(page)
    const problems = []
    let switchers = 0
    let without = 0
    let sliders = 0
    for (const c of list) {
      const onPage = await page.locator(`#chart-${c.id}`).count()
      if (!onPage) {
        problems.push(`${c.id}: not on ${pagePath}`)
        continue
      }
      await page.locator(`#chart-${c.id}`).scrollIntoViewIfNeeded()

      if (c.type === 'heatmap') {
        sliders++
        const { keys, start, fromTakeaway } = expectedStart(c)
        let st = await sliderState(page, c.id)
        if (st.value !== start) problems.push(`${c.id}: slider opens on ${st.value}, expected ${start}`)
        const range0 = JSON.stringify(st.zrange)
        await page.locator(`#chart-${c.id} input[type=range]`).focus()
        await page.keyboard.press('Home')
        for (let k = 0; k < keys.length; k++) {
          if (k > 0) await page.keyboard.press('ArrowRight')
          await page.waitForTimeout(150)
          st = await sliderState(page, c.id)
          const y = keys[k]
          if (st.value !== y) problems.push(`${c.id}: step ${k} shows ${st.value}, expected ${y}`)
          if (st.z !== JSON.stringify(c.data.frames[y])) problems.push(`${c.id}: cells for ${y} are not the ${y} frame`)
          // A capped color scale (charts/SCHEMA.md): the cells and the table print the true values, never the cap (G3.15).
          const truth = c.data.text_frames?.[y]
          if (truth) {
            const cells = printedMismatch(st.text, truth)
            if (cells) problems.push(`${c.id}: ${y} cell ${cells}`)
            const table = printedMismatch(st.tableCells.map((r) => r.slice(1)), truth)
            if (table) problems.push(`${c.id}: ${y} table ${table}`)
          }
          if (typeof c.data.z_cap === 'number') {
            const labels = st.barLabels.map((l) => l.text)
            if (labels[labels.length - 1] !== `${c.data.z_cap} or more` || !st.barLabels.every((l) => l.inside && l.level)) {
              problems.push(`${c.id}: color bar labels in ${y} are ${JSON.stringify(st.barLabels)}, the top should read "${c.data.z_cap} or more", level and inside the chart`)
            }
          }
          if (JSON.stringify(st.zrange) !== range0) problems.push(`${c.id}: color range changed in ${y}`)
          if (!st.caption.includes(`Showing ${y}`)) problems.push(`${c.id}: table caption does not say ${y}`)
          if (!String(st.scaleTitle).includes(y)) problems.push(`${c.id}: color bar title does not say ${y}`)
          if (fromTakeaway && y !== start && !st.anchor?.startsWith(`The takeaway describes ${start}.`)) problems.push(`${c.id}: no "takeaway describes ${start}" line on ${y}`)
        }
        if (!(await contextShows(page, c))) problems.push(`${c.id}: axis titles, units, note, sources, takeaway or rank missing after the slider moved`)
        continue
      }

      const exp = expectedSwitcher(c, peers)
      const info = await inspect(page, c.id)
      if (!exp) {
        without++
        if (info.switcher) problems.push(`${c.id}: has a switcher, expected none`)
        const f = await inspectFields(page, c.id)
        const want = c.data.series.map((s) => s.name)
        if (!sameSet(drawnNames(f), want)) problems.push(`${c.id}: without a switcher every series must be drawn (${drawnNames(f).length} of ${want.length})`)
        continue
      }
      switchers++
      if (!info.switcher) {
        problems.push(`${c.id}: no switcher, expected one`)
        continue
      }
      const keyOf = (s) => (s.iso3 ? s.iso3.toUpperCase() : null)
      const optionSet = new Set(exp.options)
      const expectDrawn = (selected) =>
        c.data.series.filter((s) => !keyOf(s) || keyOf(s) === focus || !optionSet.has(keyOf(s)) || selected.has(keyOf(s))).map((s) => s.name)
      let f = await inspectFields(page, c.id)
      if (!sameSet(drawnNames(f), expectDrawn(exp.defaults))) problems.push(`${c.id}: default view ${drawnNames(f).join('|')} is not ${expectDrawn(exp.defaults).join('|')}`)
      if (info.switcherOpen !== false) problems.push(`${c.id}: switcher does not start folded`)

      // Colors in the default view: Senegal's series are Senegal blue (or its shades), nobody else is, peers keep theirs.
      const fixed = { [focus]: COLORS.SEN, CIV: COLORS.CIV, GHA: COLORS.GHA, MLI: COLORS.MLI }
      for (const s of c.data.series) {
        const t = traceOf(f, s.name)
        if (!t) continue
        const col = colorOfTrace(t)
        const k = keyOf(s)
        if (k && fixed[k] && !family(fixed[k]).includes(col)) problems.push(`${c.id}: ${s.name} is ${col}, not its country's color`)
        if (k !== focus && col === COLORS.SEN) problems.push(`${c.id}: ${s.name} takes Senegal blue`)
        if (k && exp.aggs.has(k) && !family(COLORS.AGG).includes(col)) problems.push(`${c.id}: aggregate ${s.name} is not gray`)
        // The drawn values are this chart's own (the switcher never brings in another file, G1.6).
        const values = t.orientation === 'h' ? t.x : t.y
        if (Array.isArray(values) && !values.every((yv, i) => yv === null || yv === s.y[i])) problems.push(`${c.id}: ${s.name} draws values that are not in its file`)
      }

      await openSwitcher(page, c.id)
      const chips = await page.locator(`#chart-${c.id} input[data-iso3]`).count()
      if (chips !== exp.options.length) problems.push(`${c.id}: ${chips} chips, expected ${exp.options.length}`)
      const pickerText = (await page.locator(`#chart-${c.id} .peer-switcher`).textContent()) ?? ''
      if (INTERNAL_ID.test(pickerText)) problems.push(`${c.id}: picker shows an internal id`)
      const extra = exp.options.find((k) => !exp.defaults.has(k))
      if (extra) {
        await clickChip(page, c.id, extra)
        f = await inspectFields(page, c.id)
        const sel = new Set([...exp.defaults, extra])
        if (!sameSet(drawnNames(f), expectDrawn(sel))) problems.push(`${c.id}: adding ${extra} did not draw it`)
        const added = c.data.series.filter((s) => keyOf(s) === extra)
        for (const s of added) {
          const t = traceOf(f, s.name)
          if (colorOfTrace(t) === COLORS.SEN) problems.push(`${c.id}: added ${s.name} takes Senegal blue`)
          const pre = (c.preliminary_x ?? []).map(String)
          // Radar series have "values", not x and y, and no preliminary points.
          const preIdx = Array.isArray(s.x) ? s.x.map((x, i) => i).filter((i) => pre.includes(String(s.x[i])) && typeof s.y[i] === 'number') : []
          if (pre.length && !c.data.series.some((q) => q.forecast === true) && preIdx.length) {
            const open = f.traces.find((q) => q.name === s.name && !q.showlegend && String(q.mode).startsWith('markers'))
            if (!open || !open.customdata.every((cd) => /\((preliminary|estimate or forecast)\)$/.test(cd))) problems.push(`${c.id}: added ${s.name} lost the lighter preliminary style`)
          }
        }
        await clickChip(page, c.id, extra)
      }
      await clickSwitcherButton(page, c.id, 'Senegal only')
      f = await inspectFields(page, c.id)
      if (!sameSet(drawnNames(f), expectDrawn(new Set()))) problems.push(`${c.id}: "Senegal only" draws ${drawnNames(f).join('|')}`)
      if (!(await contextShows(page, c))) problems.push(`${c.id}: axis titles, units, note, sources, takeaway or rank missing after "Senegal only"`)
      if (Array.isArray(c.preliminary_x) && c.preliminary_x.length && !f.prelimNote) problems.push(`${c.id}: preliminary key line missing after "Senegal only"`)
      await clickSwitcherButton(page, c.id, 'Default view')
      f = await inspectFields(page, c.id)
      if (!sameSet(drawnNames(f), expectDrawn(exp.defaults))) problems.push(`${c.id}: "Default view" did not restore the default lines`)
    }
    check(
      `controls ${pagePath}: ${switchers} switchers, ${without} flagged charts without one, ${sliders} sliders work and keep every label`,
      problems.length === 0,
      problems.join(' || '),
    )
    check(`controls ${pagePath}: no console errors`, errors.length === 0, errors.join(' || '))
    await context.close()
  }
}

/**
 * Laptop widths (1280 and 1440px): every radar axis name sits inside its
 * chart. On a laptop the circle fills its box's height, and "Regulatory
 * Quality" at the bottom of the WGI radar was cut (DECISIONS.md G3.15).
 */
async function radarFit(browser) {
  const byPage = new Map()
  for (const c of readCharts().filter((x) => x.type === 'radar')) {
    const p = SECTION_PATH[String(c.section)]
    if (p) byPage.set(p, [...(byPage.get(p) ?? []), c.id])
  }
  for (const desktopWidth of [1280, 1440]) {
    for (const [pagePath, ids] of byPage) {
      const { context, page, errors } = await openPage(browser, { desktopWidth })
      await page.goto(`${BASE}${pagePath}`)
      await waitAllCharts(page)
      await openFolds(page)
      const drawn = await page.evaluate(
        (list) =>
          list.map((id) => {
            const plot = document.querySelector(`#chart-${id} .js-plotly-plot`)
            const svg = plot?.querySelector('.main-svg')?.getBoundingClientRect()
            const names = [...(plot?.querySelectorAll('g.angularaxistick text') ?? [])].map((t) => {
              const b = t.getBoundingClientRect()
              return { text: t.textContent, past: svg ? Math.max(svg.left - b.left, b.right - svg.right, svg.top - b.top, b.bottom - svg.bottom) : null }
            })
            return { id, names }
          }),
        ids,
      )
      const problems = drawn.flatMap((c) =>
        c.names.length
          ? c.names.filter((n) => n.past === null || n.past > 0.5).map((n) => `${c.id}: "${n.text}" runs ${n.past?.toFixed(1)}px past the chart's edge`)
          : [`${c.id}: no axis names drawn`],
      )
      check(
        `${desktopWidth}px ${pagePath}: every radar axis name sits inside its chart (${drawn.map((c) => `${c.id} ${c.names.length}`).join(', ')})`,
        problems.length === 0,
        problems.join(' | '),
      )
      check(`${desktopWidth}px ${pagePath} radars: no console errors`, errors.length === 0, errors.join(' || '))
      await context.close()
    }
  }
}

/** Phone: the folded picker opens without sideways scrolling, and the heatmap fits its numbers. */
async function realControlsPhone(browser) {
  {
    const { context, page, errors } = await openPage(browser, { mobile: true })
    await page.goto(`${BASE}/macro`)
    await waitAllCharts(page)
    const first = await page.locator('details.peer-switcher').first()
    const id = await first.evaluate((d) => d.closest('figure').id.replace(/^chart-/, ''))
    await openSwitcher(page, id)
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth)
    check('phone /macro: an open country picker causes no sideways scrolling', overflow <= 1, overflow)
    await shot(page.locator(`#chart-${id}`), { path: path.join(SHOTS, 'phone-switcher-open.png') })
    check('phone /macro controls: no console errors', errors.length === 0, errors.join(' || '))
    await context.close()
  }
  {
    const { context, page, errors } = await openPage(browser, { mobile: true })
    await page.goto(`${BASE}/comparative-advantage`)
    await waitAllCharts(page)
    const st = await sliderState(page, 's4-rca-heatmap')
    check(
      'phone heatmap: long row names wrap, the color bar title wraps instead of being cut, cell numbers are sized to fit (8px or more)',
      Array.isArray(st.ticktext) && st.ticktext.some((t) => t.includes('<br>')) && String(st.scaleTitle).includes('<br>') && (st.texttemplate === null || st.cellFont >= 8),
      JSON.stringify({ tick: st.ticktext?.[0], title: st.scaleTitle, font: st.cellFont, tt: st.texttemplate }),
    )
    // The flat color bar labels its cap "5+": "5 or more" ran past the chart's edge, or crowded the labels until Plotly tilted them.
    const heat = readCharts().find((c) => c.id === 's4-rca-heatmap')
    if (typeof heat?.data?.z_cap === 'number') {
      check(
        `phone heatmap: the color bar draws its top label "${heat.data.z_cap}+", level, and every label fits inside the chart`,
        st.barLabels.length > 1 && st.barLabels[st.barLabels.length - 1].text === `${heat.data.z_cap}+` && st.barLabels.every((l) => l.inside && l.level),
        JSON.stringify(st.barLabels),
      )
    }
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth)
    check('phone /comparative-advantage: no sideways scrolling', overflow <= 1, overflow)
    await shot(page.locator('#chart-s4-rca-heatmap'), { path: path.join(SHOTS, 'phone-rca-heatmap.png') })
    check('phone /comparative-advantage: no console errors', errors.length === 0, errors.join(' || '))
    await context.close()
  }
}

// ---------- The real pages (T4.1a wired sections 1, 2, 7 and 9, T4.1 the rest and home) ----------

/**
 * Every section page with real text, block by block (src/lib/pages.ts).
 * `lift`: a later block whose text's first "## " heading becomes the block
 * heading (gravity on /trade). `boxes`: sub-headings shown as a box.
 */
const REAL_PAGES = [
  { path: '/profile', blocks: [{ id: 'profile', content: 's1', section: '1' }] },
  { path: '/macro', blocks: [{ id: 'macro', content: 's2', section: '2' }] },
  {
    path: '/trade',
    blocks: [
      { id: 'trade', content: 's3', section: '3' },
      { id: 'gravity', content: 'gravity', section: 'gravity', lift: true },
    ],
  },
  { path: '/comparative-advantage', blocks: [{ id: 'comparative-advantage', content: 's4', section: '4' }] },
  { path: '/value-chains', blocks: [{ id: 'value-chains', content: 's5', section: '5', boxes: ['The sources disagree'] }] },
  { path: '/fdi', blocks: [{ id: 'fdi', content: 's6', section: '6' }] },
  { path: '/trade-policy', blocks: [{ id: 'trade-policy', content: 's7', section: '7' }] },
  { path: '/case-study', blocks: [{ id: 'case-study', content: 's9', section: '9' }] },
]

/** Home: its title is the site title (not from the text), no "On this page", no From class box (not a section). */
const HOME = { path: '/', content: 'home' }

/** "## " sections shown folded under their heading, the same rule as FOLDED_SECTION in src/lib/pages.ts (G3.17). */
const FOLDED_SECTION = /^A note on\b/i

const readText = (name) => fs.readFileSync(path.join(ROOT, 'content', `${name}.md`), 'utf8')
const readCharts = () =>
  fs
    .readdirSync(path.join(ROOT, 'charts'))
    .filter((f) => f.endsWith('.json'))
    .map((f) => JSON.parse(fs.readFileSync(path.join(ROOT, 'charts', f), 'utf8')))
const placedIn = (text) => [...text.matchAll(/^[ \t]*\[\[chart:([A-Za-z0-9._-]+)\]\][ \t]*$/gm)].map((m) => m[1])
/** A heading as the reader sees it: Markdown marks gone, and a leading checklist id ("X1 ") dropped (Gate 2, D11). */
const ID_PREFIX = /^(?:[GX]\d{1,2}(?:\.\d+)?|T\d+\.\d+[a-z]?|D\d{1,2})\s+(?=\S)/
const readerHeading = (md) =>
  md
    .replace(/!?\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/[*_`]+/g, '')
    .replace(/\s+/g, ' ')
    .trim()
    .replace(ID_PREFIX, '')
const headingsOf = (text, hashes) =>
  text
    .split(/\r?\n/)
    .filter((l) => new RegExp(`^${hashes}\\s+`).test(l))
    .map((l) => readerHeading(l.replace(/^#+\s+/, '').replace(/\s+#+\s*$/, '')))

/** What a page should show, read from the repo: title, "On this page", placed charts, class links and chart files per block. */
function expected(p) {
  const links = JSON.parse(fs.readFileSync(path.join(ROOT, 'config', 'class_links.json'), 'utf8'))
  const all = readCharts()
  const blocks = p.blocks.map((b) => {
    const text = readText(b.content)
    const h2 = headingsOf(text, '##')
    return {
      ...b,
      text,
      h2,
      lifted: b.lift ? (h2[0] ?? null) : null,
      placed: placedIn(text),
      classLinks: links.filter((l) => String(l.section) === b.section).length,
      charts: all.filter((c) => String(c.section) === b.section),
    }
  })
  const first = blocks[0].text.split(/\r?\n/).find((l) => l.trim() !== '') ?? ''
  const title = /^#\s+/.test(first) ? first.replace(/^#\s+/, '').trim().replace(/^\d+\.?\s+(?=\S)/, '') : null
  // The first block's "## " headings, then each later block's heading.
  const toc = [...blocks[0].h2, ...blocks.slice(1).map((b) => b.lifted).filter(Boolean)]
  const placed = blocks.flatMap((b) => b.placed)
  const charts = blocks.flatMap((b) => b.charts)
  const byId = new Map(all.map((c) => [c.id, c]))
  // Every chart drawn on the page: the blocks' own and any placed from another section.
  const shown = [...new Map([...charts, ...placed.map((id) => byId.get(id)).filter(Boolean)].map((c) => [c.id, c])).values()]
  return { title, toc, blocks, placed, charts, shown, byId, citesClass: blocks.some((b) => b.text.includes('(class, ')) }
}

const flat = (s) => String(s ?? '').replace(/\s+/g, ' ').trim()

/**
 * G5 and DECISIONS.md G3.15: the footnote's first sentence shows on the card
 * without a click, in the file's own words (it starts the note and ends a
 * sentence), and the fold holds the whole note. Worked out from the chart
 * file, not from the app's sentence rule.
 */
function noteLeadProblem(i, c) {
  const note = flat(c.note)
  if (!i.noteLead?.startsWith('Note: ')) return 'no footnote line on the card'
  if (i.noteLeadFolded) return 'the footnote line is inside a fold'
  const lead = i.noteLead.slice('Note: '.length)
  if (!note.startsWith(lead)) return `the footnote line "${lead.slice(0, 60)}" is not the start of the note`
  if (!/[.!?…]["'”’)\]]*$/.test(lead)) return `the footnote line "...${lead.slice(-40)}" does not end a sentence`
  if (lead !== note && i.noteFull !== `Full note: ${note}`) return 'the fold does not hold the whole note'
  return null
}

/** G5 and G2: every chart shows its axis titles (if it has axes), units, note, linked and dated sources, takeaway, and rank line. */
async function labelProblems(page, charts) {
  const problems = []
  for (const c of charts) {
    const i = await inspect(page, c.id)
    if (!i || i.state !== 'ready') {
      problems.push(`${c.id} not ready`)
      continue
    }
    const axes = ['table', 'radar', 'treemap'].includes(c.type) || ((i.xTitle ?? '').trim() !== '' && (i.yTitle ?? '').trim() !== '')
    if (!axes) problems.push(`${c.id}: axis title missing`)
    if (!i.units?.startsWith('Units:')) problems.push(`${c.id}: no units line`)
    if (!i.note?.startsWith('Note:')) problems.push(`${c.id}: no note`)
    const lead = noteLeadProblem(i, c)
    if (lead) problems.push(`${c.id}: ${lead}`)
    const dated = /^Sources?:/.test(i.sources ?? '') && (i.sources.match(/retrieved /g) ?? []).length === c.sources.length
    if (!dated || i.sourceLinks.length !== c.sources.length || !i.sourceLinks.every((h) => /^https?:\/\//.test(h))) problems.push(`${c.id}: sources not all linked and dated`)
    if (!i.takeaway?.startsWith('Takeaway.')) problems.push(`${c.id}: no takeaway`)
    if (c.rank && !i.rank) problems.push(`${c.id}: rank not shown`)
  }
  return problems
}

/** Chart id links in the text that do not point to the page that shows the chart. */
function wrongRefs(refs, byId) {
  return refs.filter(([id, href]) => {
    const c = byId.get(id)
    return !c || href !== `${SECTION_PATH[String(c.section)]}#chart-${id}`
  })
}

async function waitAllCharts(page) {
  try {
    await page.waitForSelector('figure.chart', { timeout: 90000 })
    await page.waitForFunction(
      () => [...document.querySelectorAll('figure.chart')].every((f) => f.dataset.state === 'ready' || f.dataset.state === 'error'),
      null,
      { timeout: 180000 },
    )
  } catch (e) {
    throw new Error(`${String(e).split('\n')[0]} on ${page.url()}. Not drawn yet: ${(await chartsNotDone(page)).join(', ') || 'none'}`)
  }
}

/**
 * The cross-check charts the grader named start folded to one "More detail"
 * line and are drawn only when opened (design track, item 6). Every check of
 * a page first opens them, so they are drawn and checked like every other chart.
 */
const MORE_DETAIL = [
  's3-baci-vs-wdi',
  's3-structure-2025-comtrade',
  's3-fuel-exports-comtrade',
  's3-services-balance-peers',
  'gravity-distance-elasticity-by-year',
  'gravity-peer-distance-elasticity',
  's6-stock-source-mirror',
  's6-rank-exclusions',
  's5-eora-gap-check',
  's5-export-coverage',
]

async function openFolds(page) {
  const { n, sections } = await page.evaluate(() => {
    // Folded page sections ("A note on the data") first, so a chart fold inside one gets a visible box.
    const textFolds = [...document.querySelectorAll('details.text-fold')]
    textFolds.forEach((d) => {
      d.open = true
    })
    const folds = [...document.querySelectorAll('details.chart-fold')]
    folds.forEach((d) => {
      d.open = true
    })
    return { n: folds.length, sections: textFolds.length }
  })
  if (!n && !sections) return 0
  // A chart placed in a folded section is drawn once the section opens.
  if (sections) await page.waitForTimeout(150)
  await page.waitForFunction(() => [...document.querySelectorAll('details.chart-fold')].every((d) => d.querySelector('figure.chart')), null, { timeout: 90000 })
  await waitAllCharts(page)
  return n
}

async function realPages(browser) {
  const peers = JSON.parse(fs.readFileSync(path.join(ROOT, 'config', 'peers.json'), 'utf8'))
  for (const p of REAL_PAGES) {
    const { context, page, errors } = await openPage(browser)
    const want = expected(p)
    await page.goto(`${BASE}${p.path}`)
    await waitAllCharts(page)
    // Cross-check charts start folded and undrawn, one line each, then open for the checks below.
    const folded = want.shown.map((c) => c.id).filter((id) => MORE_DETAIL.includes(id))
    const foldState = await page.evaluate(() =>
      [...document.querySelectorAll('details.chart-fold')].map((d) => ({ id: d.id.replace(/^fold-/, ''), open: d.open, drawn: !!d.querySelector('figure.chart') })),
    )
    check(
      `${p.path}: the cross-check charts start folded and undrawn (${folded.length})`,
      JSON.stringify(foldState.map((f) => f.id).sort()) === JSON.stringify([...folded].sort()) && foldState.every((f) => !f.open && !f.drawn),
      JSON.stringify(foldState),
    )
    // "A note on ..." sections start folded to their heading line (DECISIONS.md G3.17), read from the text.
    const wantSections = want.blocks.flatMap((b) => b.h2.filter((h) => FOLDED_SECTION.test(h)))
    const sectionState = await page.evaluate(() =>
      [...document.querySelectorAll('details.text-fold')].map((d) => {
        const h = d.querySelector(':scope > summary > .text-fold-title')
        return {
          title: h?.textContent ?? null,
          id: h?.id ?? null,
          tag: h?.tagName ?? null,
          open: d.open,
          height: Math.round(d.getBoundingClientRect().height),
          summary: Math.round(d.querySelector(':scope > summary').getBoundingClientRect().height),
        }
      }),
    )
    check(
      `${p.path}: every "A note on ..." section starts folded to its heading line, with its anchor id (${wantSections.length})`,
      JSON.stringify(sectionState.map((s) => s.title)) === JSON.stringify(wantSections) &&
        sectionState.every((s) => !s.open && s.tag === 'H2' && s.id === slugify(s.title ?? '') && s.height <= s.summary + 2),
      JSON.stringify(sectionState),
    )
    await openFolds(page)
    const got = await page.evaluate(({ blockIds, pendingUi }) => {
      const follows = (a, b) => !!(a && b && a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING)
      const txt = (e) => e?.textContent?.replace(/\s+/g, ' ').trim() ?? null
      const sameRefs = [...document.querySelectorAll('.prose a.chart-ref')].filter((a) => a.getAttribute('href').startsWith(location.pathname + '#'))
      return {
        h1: txt(document.querySelector('h1')),
        h1Count: document.querySelectorAll('h1').length,
        toc: [...document.querySelectorAll('.page-toc a')].map(txt),
        tocTargetsExist: [...document.querySelectorAll('.page-toc a')].every((a) => !!document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)))),
        boxes: document.querySelectorAll('.from-class').length,
        blocks: blockIds.map((id) => {
          const block = document.getElementById(id)
          const box = block?.querySelector(':scope > .from-class')
          const firstProse = block?.querySelector(':scope > .prose')
          const firstH2 = block?.querySelector(':scope > .prose h2')
          return {
            heading: txt(block?.querySelector(':scope > .block-heading')),
            boxItems: box ? box.querySelectorAll('li').length : 0,
            boxTitleTag: box?.querySelector('.from-class-title')?.tagName ?? null,
            // After the opening text, before the first question (or, under a lifted heading, before the answer).
            boxAfterIntro: follows(firstProse, box) && (firstH2 ? follows(box, firstH2) : !!box?.nextElementSibling?.matches('.prose')),
          }
        }),
        headings: [...document.querySelectorAll('.prose h2, .prose h3, .prose h4, .block-heading, .text-box-title, .text-fold-title')].map(txt),
        proseText: [...document.querySelectorAll('.prose')].map((e) => e.textContent).join(' '),
        textBoxes: [...document.querySelectorAll('.text-box')].map((b) => ({ title: txt(b.querySelector('.text-box-title')), body: txt(b.querySelector('.prose')) })),
        figures: Object.fromEntries([...document.querySelectorAll('figure.chart')].map((f) => [f.id.replace(/^chart-/, ''), f.dataset.state])),
        errorBoxes: [...document.querySelectorAll('.chart-error')].map((e) => e.closest('figure')?.id ?? '?').filter((id) => !id.startsWith('chart-fixture-')),
        appText: [...document.querySelectorAll('.chart-meta, .chart-rank, .chart-key, .chart-questions, .chart-more > summary')].map((e) => e.textContent).join(' | '),
        refs: [...document.querySelectorAll('.prose a.chart-ref')].map((a) => [a.textContent, a.getAttribute('href')]),
        sameRefsResolve: sameRefs.every((a) => !!document.getElementById(a.getAttribute('href').split('#')[1])),
        sameRefs: sameRefs.length,
        pendingUi: document.querySelectorAll(pendingUi).length,
        mainText: document.getElementById('main')?.textContent ?? '',
      }
    }, { blockIds: p.blocks.map((b) => b.id), pendingUi: PENDING_UI })
    const label = `${p.path}`
    check(`${label}: the page title is the page text's title`, want.title === null || (got.h1 === want.title && got.h1Count === 1), `${got.h1} vs ${want.title}`)
    check(
      `${label}: "On this page" lists every section in order (${want.toc.length}) and each link has a target`,
      JSON.stringify(got.toc) === JSON.stringify(want.toc) && got.tocTargetsExist,
      `${got.toc.join(' | ')} vs ${want.toc.join(' | ')}`,
    )
    const withLinks = want.blocks.filter((b) => b.classLinks > 0)
    check(`${label}: one From class box per block with class links (${withLinks.length})`, got.boxes === withLinks.length, got.boxes)
    want.blocks.forEach((b, i) => {
      if (!b.classLinks) return
      const g = got.blocks[i]
      check(
        `${label} #${b.id}: From class box with all ${b.classLinks} class links, after the opening text, titled at the right level`,
        g.boxItems === b.classLinks && g.boxAfterIntro && g.boxTitleTag === (i === 0 ? 'H2' : 'H3'),
        `${g.boxItems} links, after intro: ${g.boxAfterIntro}, title ${g.boxTitleTag}`,
      )
    })
    for (const [i, b] of want.blocks.entries()) {
      if (!b.lift) continue
      const times = got.headings.filter((h) => h === b.lifted).length
      check(
        `${label} #${b.id}: the text's first heading "${b.lifted}" is the block heading, shown once`,
        b.lifted !== null && got.blocks[i].heading === b.lifted && times === 1,
        `block heading "${got.blocks[i].heading}", shown ${times} times`,
      )
    }
    for (const b of want.blocks) {
      for (const t of b.boxes ?? []) {
        const box = got.textBoxes.find((x) => x.title === t)
        check(`${label}: "${t}" shows as a box with its paragraph`, !!box && (box.body ?? '').length > 40, JSON.stringify(got.textBoxes))
      }
    }
    const idHeadings = [...got.headings, ...got.toc].filter((h) => INTERNAL_ID.test(h ?? ''))
    check(`${label}: no heading or "On this page" entry shows an internal id`, idHeadings.length === 0, idHeadings.join(' | '))
    check(
      `${label}: class citations read "(class, date)" without the file path`,
      !got.proseText.includes('config/class_links.json') && (!want.citesClass || got.proseText.includes('(class, ')),
      got.proseText.match(/.{40}config\/class_links\.json.{5}/)?.[0] ?? 'no "(class, " citation shown',
    )
    const notDrawn = want.placed.filter((id) => got.figures[id] !== 'ready')
    check(`${label}: every chart placed in the text is drawn (${want.placed.length})`, want.placed.length > 0 && notDrawn.length === 0, notDrawn.join(', '))
    const missing = want.charts.map((c) => c.id).filter((id) => !(id in got.figures))
    check(`${label}: every chart of the section is on the page (${want.charts.length})`, missing.length === 0, missing.join(', '))
    check(`${label}: no error boxes on real charts`, got.errorBoxes.length === 0, got.errorBoxes.join(', '))
    check(`${label}: the app prints no internal ids`, !INTERNAL_ID.test(got.appText), (got.appText.match(INTERNAL_ID) ?? []).join(', '))
    check(
      `${label}: no pending-clearance banner, badge or "waiting for the professor" wording`,
      got.pendingUi === 0 && !pendingWordsIn(got.mainText),
      `${got.pendingUi} pending elements, words: ${pendingWordsIn(got.mainText)}`,
    )
    check(`${label}: chart ids in the text link to their charts`, got.refs.length > 0 && got.sameRefsResolve, `${got.refs.length} links, ${got.sameRefs} on this page`)
    const wrong = wrongRefs(got.refs, want.byId)
    check(`${label}: every chart id link points to the page that shows the chart`, wrong.length === 0, wrong.map((r) => r.join(' -> ')).join(', '))
    const unlabeled = await labelProblems(page, want.shown)
    check(`${label}: every chart shows axis titles, units, note, linked and dated sources, takeaway and rank (${want.shown.length})`, unlabeled.length === 0, unlabeled.join(' | '))

    // Every optional field of every real chart on the page is drawn.
    const problems = []
    for (const c of want.shown) {
      const info = await inspectFields(page, c.id)
      if (!info || info.state !== 'ready') {
        problems.push(`${c.id} not ready`)
        continue
      }
      const events = Array.isArray(c.events) ? c.events : []
      if (events.length && info.eventsTableRows !== events.length) problems.push(`${c.id}: ${info.eventsTableRows} of ${events.length} events listed`)
      if (events.length && events.every((e) => typeof e.y !== 'number') && info.shapes.filter((s) => s.yref === 'paper').length < events.length) problems.push(`${c.id}: event lines missing`)
      if (Array.isArray(c.preliminary_x) && c.preliminary_x.length && !info.prelimNote) problems.push(`${c.id}: no key line for preliminary_x`)
      if (c.rank && c.rank.global === null && !info.rank?.includes('No worldwide rank')) problems.push(`${c.id}: rank without worldwide rank not explained`)
      const xs = (c.data?.series ?? []).flatMap((s) => s.x ?? [])
      if (xs.length && xs.every((v) => typeof v === 'string' && /^\d{4}-\d{2}$/.test(v)) && info.xtype !== 'date') problems.push(`${c.id}: months not on a date axis`)
      if (Array.isArray(c.reference_lines) && c.reference_lines.length && !info.shapes.some((s) => s.yref === 'y' || s.xref === 'x')) problems.push(`${c.id}: reference line missing`)
      // Only series the default view draws can show their dash here. The peer
      // switcher hides the other countries (worked out from the file and
      // peers.json, not the app code), and realControls checks them after a click.
      const sw = c.peer_switcher === true ? expectedSwitcher(c, peers) : null
      const drawnByDefault = (s) => !sw || !s.iso3 || s.iso3.toUpperCase() === peers.focus || sw.defaults.has(s.iso3.toUpperCase())
      for (const s of c.data?.series ?? []) {
        if (s.dash && c.type === 'line' && drawnByDefault(s) && !byName(info, s.name).some((t) => t.dash === s.dash)) problems.push(`${c.id}: ${s.name} not ${s.dash}`)
      }
    }
    check(`${label}: events, preliminary marks, ranks, months, guide lines and dashes all drawn`, problems.length === 0, problems.join(' | '))
    await shot(page,{ path: path.join(SHOTS, `desktop-real${p.path.replace(/\//g, '-')}-top.png`) })
    check(`${label}: no console errors`, errors.length === 0, errors.join(' || '))
    await context.close()
  }

  // A direct link to a section near the bottom lands on it once the charts above have loaded.
  {
    const { context, page, errors } = await openPage(browser)
    await page.goto(`${BASE}/case-study#limits`)
    await waitAllCharts(page)
    await page.waitForTimeout(1500)
    const top = await page.evaluate(() => document.getElementById('limits')?.getBoundingClientRect().top ?? null)
    check('direct link to a section (/case-study#limits) scrolls to its heading', top !== null && top >= 0 && top < 200, top)
    const current = await page.evaluate(() => document.querySelector('.nav-sections a[aria-current="location"]')?.textContent ?? null)
    check('section navigation marks the part the page jumped to ("Limits")', current === 'Limits', current)
    check('direct link to a section: no console errors', errors.length === 0, errors.join(' || '))
    await context.close()
  }
  // The gravity part of page 3 sits below 26 section 3 charts. Its "On this page" link lands on its heading.
  {
    const { context, page, errors } = await openPage(browser)
    await page.goto(`${BASE}/trade#gravity`)
    await waitAllCharts(page)
    await page.waitForTimeout(1500)
    const top = await page.evaluate(() => document.getElementById('gravity-heading')?.getBoundingClientRect().top ?? null)
    check('direct link to the gravity part (/trade#gravity) scrolls to its heading', top !== null && top >= 0 && top < 200, top)
    check('direct link to the gravity part: no console errors', errors.length === 0, errors.join(' || '))
    await context.close()
  }
  // A link to a folded cross-check chart opens its fold, draws the chart and lands on it.
  {
    const { context, page, errors } = await openPage(browser)
    await page.goto(`${BASE}/trade#chart-s3-baci-vs-wdi`)
    await waitAllCharts(page)
    await page.waitForFunction(() => document.getElementById('chart-s3-baci-vs-wdi')?.dataset.state === 'ready', null, { timeout: 90000 })
    await page.waitForTimeout(1500)
    const r = await page.evaluate(() => ({
      open: document.getElementById('fold-s3-baci-vs-wdi')?.open ?? null,
      top: document.getElementById('chart-s3-baci-vs-wdi')?.getBoundingClientRect().top ?? null,
    }))
    check('a link to a folded chart (/trade#chart-s3-baci-vs-wdi) opens its fold, draws it and scrolls to it', r.open === true && r.top !== null && r.top >= 0 && r.top < 200, JSON.stringify(r))
    const inNote = await page.evaluate(() => document.getElementById('chart-s3-baci-vs-wdi')?.closest('details.text-fold')?.open ?? null)
    check('the chart sits in the folded "A note on the data" section, and the link opened that fold too', inNote === true, String(inNote))
    check('link to a folded chart: no console errors', errors.length === 0, errors.join(' || '))
    await context.close()
  }
  // A link to a folded section's heading opens it and lands on it. Its line works with the keyboard.
  {
    const { context, page, errors } = await openPage(browser)
    await page.goto(`${BASE}/comparative-advantage#a-note-on-the-data`)
    await waitAllCharts(page)
    await page.waitForTimeout(1500)
    const r = await page.evaluate(() => ({
      open: document.getElementById('a-note-on-the-data')?.closest('details.text-fold')?.open ?? null,
      top: document.getElementById('a-note-on-the-data')?.getBoundingClientRect().top ?? null,
    }))
    check('a link to a folded section (/comparative-advantage#a-note-on-the-data) opens it and lands on its heading', r.open === true && r.top !== null && r.top >= 0 && r.top < 200, JSON.stringify(r))
    await page.goto(`${BASE}/trade-policy`)
    await waitAllCharts(page)
    const summary = page.locator('details.text-fold > summary').first()
    await summary.focus()
    const focused = await page.evaluate(() => document.activeElement?.matches('details.text-fold > summary') ?? false)
    const isOpen = () => page.evaluate(() => document.querySelector('details.text-fold').open)
    const closedAtFirst = (await isOpen()) === false
    await page.keyboard.press('Enter')
    await page.waitForTimeout(150)
    const opened = await isOpen()
    const hint = await page.evaluate(() => document.querySelector('details.text-fold .text-fold-hint')?.textContent ?? null)
    await page.keyboard.press('Space')
    await page.waitForTimeout(150)
    const closed = (await isOpen()) === false
    check(
      'a folded section takes keyboard focus, Enter opens it ("Hide") and Space closes it',
      focused && closedAtFirst && opened && hint === 'Hide' && closed,
      JSON.stringify({ focused, closedAtFirst, opened, hint, closed }),
    )
    check('folded section links and keys: no console errors', errors.length === 0, errors.join(' || '))
    await context.close()
  }
}

/** Home: content/home.md with its five placed charts, read without title-from-text. */
async function realHome(browser) {
  const { context, page, errors } = await openPage(browser)
  const text = readText(HOME.content)
  const byId = new Map(readCharts().map((c) => [c.id, c]))
  const blockTitles = headingsOf(text, '#')
  const subheads = headingsOf(text, '##')
  const tables = (text.match(/^\|(\s*:?-+:?\s*\|)+\s*$/gm) ?? []).length
  const placed = placedIn(text)
  await page.goto(`${BASE}${HOME.path}`)
  await waitAllCharts(page)
  const got = await page.evaluate((pendingUi) => {
    const txt = (e) => e?.textContent?.replace(/\s+/g, ' ').trim() ?? null
    const block = document.querySelector('.page-block')
    return {
      pendingUi: document.querySelectorAll(pendingUi).length,
      mainText: document.getElementById('main')?.textContent ?? '',
      h1: txt(document.querySelector('h1')),
      h1Count: document.querySelectorAll('h1').length,
      h2: [...(block?.querySelectorAll('.prose h2') ?? [])].map(txt),
      h3: [...(block?.querySelectorAll('.prose h3') ?? [])].map(txt),
      tables: block?.querySelectorAll('.prose table').length ?? 0,
      boxes: document.querySelectorAll('.from-class').length,
      toc: document.querySelectorAll('.page-toc').length,
      cards: document.querySelectorAll('.card-grid .card').length,
      proseText: [...document.querySelectorAll('.prose')].map((e) => e.textContent).join(' '),
      figures: Object.fromEntries([...document.querySelectorAll('figure.chart')].map((f) => [f.id.replace(/^chart-/, ''), f.dataset.state])),
      errorBoxes: [...document.querySelectorAll('.chart-error')].map((e) => e.closest('figure')?.id ?? '?'),
      refs: [...document.querySelectorAll('.prose a.chart-ref')].map((a) => [a.textContent, a.getAttribute('href')]),
    }
  }, PENDING_UI)
  check('home: the site title is the one h1 (the text\'s "# " headings are not the page title)', got.h1Count === 1 && !blockTitles.includes(got.h1), got.h1)
  check(`home: the text's "# " headings are its sections (${blockTitles.join(', ')})`, JSON.stringify(got.h2) === JSON.stringify(blockTitles), got.h2.join(' | '))
  check(`home: the text's "## " headings sit under them (${subheads.length})`, JSON.stringify(got.h3) === JSON.stringify(subheads), got.h3.join(' | '))
  check(`home: the text's tables render (${tables})`, got.tables === tables, got.tables)
  check('home: no From class box and no "On this page" list (not a section page)', got.boxes === 0 && got.toc === 0, `${got.boxes} boxes, ${got.toc} lists`)
  check('home: the section cards follow the text', got.cards === SECTION_CARDS, got.cards)
  const notDrawn = placed.filter((id) => got.figures[id] !== 'ready')
  check(`home: every chart placed in the text is drawn (${placed.length})`, placed.length > 0 && notDrawn.length === 0, notDrawn.join(', '))
  check('home: no error boxes', got.errorBoxes.length === 0, got.errorBoxes.join(', '))
  const wrong = wrongRefs(got.refs, byId)
  check(`home: every chart id link (${got.refs.length}) points to the page that shows the chart`, got.refs.length > 0 && wrong.length === 0, wrong.map((r) => r.join(' -> ')).join(', '))
  const idHeadings = [...got.h2, ...got.h3].filter((h) => INTERNAL_ID.test(h ?? ''))
  check('home: no heading shows an internal id', idHeadings.length === 0, idHeadings.join(' | '))
  check('home: no file paths in the text', !got.proseText.includes('config/'), got.proseText.match(/.{30}config\/.{20}/)?.[0])
  check(
    'home: no pending-clearance banner, badge or "waiting for the professor" wording',
    got.pendingUi === 0 && !pendingWordsIn(got.mainText),
    `${got.pendingUi} pending elements, words: ${pendingWordsIn(got.mainText)}`,
  )
  const unlabeled = await labelProblems(page, placed.map((id) => byId.get(id)).filter(Boolean))
  check(`home: every chart shows axis titles, units, note, linked and dated sources, takeaway and rank (${placed.length})`, unlabeled.length === 0, unlabeled.join(' | '))
  await shot(page, { path: path.join(SHOTS, 'desktop-real-home-top.png') })
  check('home: no console errors', errors.length === 0, errors.join(' || '))
  await context.close()
}

/**
 * Methods on the real site (F-20261129-13 and F-20261208-2, DECISIONS.md C4
 * and R1 to R3). The "About our sources" note in Data sources opens with the
 * three section 7 facts taken from official texts outside the approved list
 * (R3), then lists the six items we did not get cleared, each with what the
 * site does instead (reviews/fix/F-20261129-12.md and F-20261208-1.md). The
 * data dictionary marks a publisher we did not get cleared "used only for
 * labeled facts" when a chart file cites one of its files as outside the
 * approved list (worked out here from the chart files), and "not used"
 * otherwise. The app's host lists match the chart validator's.
 */
const OFFICIAL_LABEL = "(official text, outside the course's approved source list)"
/** R3's sentences, word for word where the decision fixes the words. They open the note. */
const ABOUT_R3 = [
  'Three facts in section 7 are dates and legal terms taken from official texts that are not on the approved list',
  "Senegal's AfCFTA status, AGOA's end date and the zone tax",
  `Each is labeled “${OFFICIAL_LABEL}” wherever it appears`,
  'no number or chart value depends on them',
]
const ABOUT_ITEMS = [
  // Words each item must hold, in order: what was not cleared, then what the site does instead.
  ['poverty line', '$3.00', '$2.15'],
  ['CEPII Gravity dataset', 'World Bank coordinates', 'two World Bank reports', 'no French-language dummy'],
  ['ECOWAS Commission', 'BCEAO'],
  // The IMF paper did not cover Senegal's AfCFTA status (F-20261208-1), so it rests on two official texts.
  ['AfCFTA Secretariat', "WTO's agreements database", "IMF's 2025 paper", "African Union's status list", "Secretariat's September 2026 tracker", 'labeled'],
  ['Federal Register', "WTO's preference database", 'cites no text from either', 'Public Law 119-103', 'US Congress', 'labeled'],
  ['FAOLEX', "WTO's 2017 trade policy review", 'zone tax', 'Law 2017-07', 'labeled'],
]
const ABOUT_CHARTS = ['s2-poverty-300', 's2-poverty-215', 'gravity-coefficients', 's7-agreements', 's7-integration-stages', 's7-bloc-members', 's7-sez-regime']
/** What the note said before the restore, now untrue. */
const ABOUT_STALE = /does not rely on any of those five sources|does not say whether Senegal already trades|Nothing on the site comes from them/i
/** The note names the restored facts but never gives their values, so no sentence there needs the label. */
const FACT_VALUE = /\b\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \d{4}\b|\d%/
const USED_BADGE = 'Not cleared, used only for labeled facts'
const UNUSED_BADGE = 'Not cleared, not used'
/** Publishers of the official texts behind the labeled facts (sorted), then those the site does not cite (SOURCES.md). */
const OFFICIAL_TEXT_GROUPS = ['African Union and AfCFTA Secretariat', "FAOLEX (Senegal's Journal officiel)", 'US Congress']
const NOT_CLEARED_GROUPS = ['ECOWAS Commission', 'US Trade Representative and Federal Register']

/** A list of quoted hosts in a source file ("NAME = [...]"), comments dropped, sorted. Null if not found. */
function hostListIn(src, name, comment, quote) {
  const m = new RegExp(`^(?:const )?${name} = \\[([\\s\\S]*?)\\]`, 'm').exec(src)
  if (!m) return null
  const body = m[1]
    .split('\n')
    .map((l) => l.replace(comment, ''))
    .join('\n')
  return [...body.matchAll(new RegExp(`${quote}([^${quote}\\n]+)${quote}`, 'g'))].map((x) => x[1]).sort()
}

/** The app's host lists (src/pages/methods/manifest.ts) mirror scripts/validate_charts.py and SOURCES.md (G3.12, R3). */
function hostListChecks() {
  const py = fs.readFileSync(path.join(ROOT, 'scripts', 'validate_charts.py'), 'utf8')
  const ts = fs.readFileSync(path.join(APP, 'src', 'pages', 'methods', 'manifest.ts'), 'utf8')
  const sources = fs.readFileSync(path.join(ROOT, 'SOURCES.md'), 'utf8')
  const v = { approved: hostListIn(py, 'APPROVED_DOMAINS', /#.*$/, '"'), official: hostListIn(py, 'OFFICIAL_TEXT_DOMAINS', /#.*$/, '"') }
  const a = {
    approved: hostListIn(ts, 'APPROVED', /\/\/.*$/, "'"),
    official: hostListIn(ts, 'OFFICIAL_TEXT', /\/\/.*$/, "'"),
    notCleared: hostListIn(ts, 'NOT_CLEARED', /\/\/.*$/, "'"),
  }
  const same = (x, y) => !!x?.length && JSON.stringify(x) === JSON.stringify(y)
  check(
    `methods: the app's approved hosts are exactly the validator's APPROVED_DOMAINS (${v.approved?.length ?? 0})`,
    same(a.approved, v.approved),
    `app: ${a.approved} | validator: ${v.approved}`,
  )
  check(
    `methods: the app's official-text hosts are exactly the validator's OFFICIAL_TEXT_DOMAINS, congress.gov included (${v.official?.length ?? 0})`,
    same(a.official, v.official) && a.official.includes('congress.gov'),
    `app: ${a.official} | validator: ${v.official}`,
  )
  const both = [...(v.approved ?? []), ...(v.official ?? [])]
  const allowed = (a.notCleared ?? []).filter((h) => both.includes(h))
  check(
    'methods: the hosts the app marks "Not cleared, not used" are on neither validator list, so no chart can cite them',
    !!a.notCleared?.length && allowed.length === 0,
    `${a.notCleared} | on a validator list: ${allowed.join(', ')}`,
  )
  const unnamed = [...(a.official ?? []), ...(a.notCleared ?? [])].filter((h) => !sources.includes(h))
  check('methods: SOURCES.md names every official-text and not-cleared host of the app', unnamed.length === 0, unnamed.join(', '))
}

async function realMethods(browser) {
  hostListChecks()
  // Every web address a chart cites on a source marked outside the approved list, read from the chart files (once each).
  const marked = [...new Set(readCharts().flatMap((c) => (c.sources ?? []).filter((s) => s?.outside_approved_list === true).map((s) => s.url)))]
  for (const view of [{ mobile: false }, { mobile: true }, { mobile: true, width: 320 }]) {
    const { context, page, errors } = await openPage(browser, view)
    const label = view.width ? `phone ${view.width}px /methods` : view.mobile ? 'phone /methods' : '/methods'
    await page.goto(`${BASE}/methods`)
    await page.waitForSelector('.manifest-group')
    const got = await page.evaluate((pendingUi) => {
      const txt = (e) => e?.textContent?.replace(/\s+/g, ' ').trim() ?? ''
      const about = document.getElementById('about-our-sources')
      // The note runs from its heading to the next heading.
      const parts = []
      for (let el = about?.nextElementSibling; el && !/^H[1-6]$/.test(el.tagName); el = el.nextElementSibling) parts.push(el)
      const list = parts.find((el) => el.tagName === 'UL')
      const dict = document.getElementById('data-dictionary')
      return {
        heading: txt(about),
        tag: about?.tagName ?? null,
        inSources: !!about?.closest('#sources'),
        opening: txt(parts[0]),
        items: list ? [...list.children].map(txt) : [],
        noteText: parts.map(txt).join(' '),
        chartLinks: parts.flatMap((el) => [...el.querySelectorAll('a.chart-ref')].map((a) => a.textContent)),
        dictText: txt(dict?.nextElementSibling),
        oldBlock: !!document.getElementById('pending'),
        pendingUi: document.querySelectorAll(pendingUi).length,
        mainText: document.getElementById('main')?.textContent ?? '',
        groups: [...document.querySelectorAll('.manifest-group')].map((g) => ({
          name: txt(g.querySelector('.manifest-source')),
          badge: txt(g.querySelector('.status-badge')),
          used: !!g.querySelector('.status-badge.status-official-text'),
          notCleared: !!g.querySelector('.status-badge.status-not-cleared'),
          links: [...g.querySelectorAll('a[href]')].map((a) => a.getAttribute('href')),
        })),
        // A badge sits inside its group's line (the longest wraps on a small phone instead of running off).
        badgesOut: [...document.querySelectorAll('.manifest-group .status-badge')]
          .filter((b) => b.getBoundingClientRect().right > b.closest('.manifest-group').getBoundingClientRect().right + 1)
          .map((b) => b.textContent),
        aboutLinks: document.querySelectorAll('#main a[href="#about-our-sources"]').length,
        anchorsResolve: [...document.querySelectorAll('#main a[href^="#"]')].every((a) => !!document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)))),
        overflow: document.documentElement.scrollWidth - window.innerWidth,
      }
    }, PENDING_UI)
    check(`${label}: "About our sources" is a heading in Data sources`, got.heading === 'About our sources' && got.tag === 'H3' && got.inSources, `${got.heading} ${got.tag} ${got.inSources}`)
    check(
      `${label}: no "Waiting for the professor" block, no pending badge, no pending wording on the page`,
      !got.oldBlock && got.pendingUi === 0 && !pendingWordsIn(got.mainText),
      `old block: ${got.oldBlock}, ${got.pendingUi} pending elements, words: ${pendingWordsIn(got.mainText)}`,
    )
    if (view.mobile) {
      check(`${label}: no sideways scrolling, and every source badge fits its line`, got.overflow <= 1 && got.badgesOut.length === 0, `${got.overflow} px, badges out: ${got.badgesOut.join(' | ')}`)
    } else {
      const r3Missing = ABOUT_R3.filter((w) => !got.opening.includes(w))
      check(
        `${label}: the note opens by saying three section 7 facts come from official texts, labeled, with no number or chart value depending on them`,
        r3Missing.length === 0,
        `missing: ${r3Missing.join(' | ')}. Opening: ${got.opening}`,
      )
      const missing = ABOUT_ITEMS.map((words, i) => words.filter((w) => !(got.items[i] ?? '').includes(w))).map((m, i) => (m.length ? `item ${i + 1}: ${m.join(', ')}` : null)).filter(Boolean)
      check(`${label}: the note lists the six items we did not get cleared, each with what the site does instead`, got.items.length === 6 && missing.length === 0, `${got.items.length} items. Missing: ${missing.join(' | ')}`)
      const unlinked = ABOUT_CHARTS.filter((id) => !got.chartLinks.includes(id))
      check(`${label}: the note's chart ids link to their charts (${ABOUT_CHARTS.length})`, unlinked.length === 0, unlinked.join(', '))
      check(
        `${label}: the note is plain words (no em dash, no semicolon, no internal id)`,
        got.noteText.length > 0 && !/[—;]/.test(got.noteText) && !INTERNAL_ID.test(got.noteText),
        got.noteText.match(/.{20}[—;].{20}/)?.[0] ?? (got.noteText.match(INTERNAL_ID) ?? []).join(', '),
      )
      check(
        `${label}: the note keeps none of the sentences the restore made untrue, and gives no restored date or rate (those carry the label on the trade policy page)`,
        !ABOUT_STALE.test(got.mainText.replace(/\s+/g, ' ')) && !FACT_VALUE.test(got.noteText),
        got.mainText.replace(/\s+/g, ' ').match(ABOUT_STALE)?.[0] ?? got.noteText.match(FACT_VALUE)?.[0],
      )
      const used = got.groups.filter((g) => g.used)
      const unused = got.groups.filter((g) => g.notCleared)
      check(
        `${label}: the data dictionary marks the publishers behind the labeled facts "${USED_BADGE}" (${OFFICIAL_TEXT_GROUPS.length})`,
        JSON.stringify(used.map((g) => g.name)) === JSON.stringify(OFFICIAL_TEXT_GROUPS) && used.every((g) => g.badge === USED_BADGE),
        used.map((g) => `${g.name}: ${g.badge}`).join(' | '),
      )
      check(
        `${label}: the data dictionary marks the other publishers we did not get cleared "${UNUSED_BADGE}" (${NOT_CLEARED_GROUPS.length}), and no group waits for clearance`,
        JSON.stringify(unused.map((g) => g.name)) === JSON.stringify(NOT_CLEARED_GROUPS) &&
          unused.every((g) => g.badge === UNUSED_BADGE) &&
          !got.groups.some((g) => /waiting|clearance|pending/i.test(g.badge)),
        unused.map((g) => `${g.name}: ${g.badge}`).join(' | '),
      )
      const notListed = marked.filter((u) => !used.some((g) => g.links.includes(u)))
      const citedButUnused = unused.flatMap((g) => g.links.filter((u) => marked.includes(u)).map((u) => `${g.name}: ${u}`))
      check(
        `${label}: every official text a chart cites (${marked.length}) is listed under a publisher marked as used, and none under one marked "not used"`,
        marked.length > 0 && notListed.length === 0 && citedButUnused.length === 0,
        `not listed: ${notListed.join(', ')}. Under "not used": ${citedButUnused.join(', ')}`,
      )
      const groupOf = (re) => got.groups.filter((g) => g.links.some((u) => re.test(u))).map((g) => g.name)
      const laws = groupOf(/govinfo\.gov\/content\/pkg\/PLAW-/)
      const notices = groupOf(/govinfo\.gov\/content\/pkg\/FR-/)
      check(
        `${label}: GovInfo files go to their real publishers: the public law to US Congress, the Federal Register notices to the US Trade Representative and Federal Register`,
        JSON.stringify(laws) === JSON.stringify(['US Congress']) && JSON.stringify(notices) === JSON.stringify(['US Trade Representative and Federal Register']),
        `public law: ${laws.join(', ')}. Notices: ${notices.join(', ')}`,
      )
      check(
        `${label}: the data dictionary text names both badges`,
        got.dictText.includes(`“${USED_BADGE}”`) && got.dictText.includes(`“${UNUSED_BADGE}”`),
        got.dictText,
      )
      check(
        `${label}: every same-page link has a target, and the gravity choice and the validator step link to About our sources`,
        got.anchorsResolve && got.aboutLinks >= 2,
        `${got.anchorsResolve} ${got.aboutLinks}`,
      )
      await page.locator('#about-our-sources').scrollIntoViewIfNeeded()
      await shot(page, { path: path.join(SHOTS, 'desktop-real-methods-about-sources.png') })
    }
    check(`${label}: no console errors`, errors.length === 0, errors.join(' || '))
    await context.close()
  }
}

/** Sentences of page text, as the reader sees them, that end with the official-text label (one list item at a time). */
function labeledSentences(md) {
  const plain = md
    .replace(/!?\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/[*_`]+/g, '')
    .replace(/,\s*config\/class_links\.json/g, '')
  const items = []
  for (const block of plain.split(/\n[ \t]*\n/)) {
    for (const line of block.split('\n')) {
      const marker = /^[ \t]*(?:[-*+]|\d+\.)[ \t]+/
      if (marker.test(line) || !items.length) items.push(line.replace(marker, ''))
      else items[items.length - 1] += ` ${line}`
    }
    items.push('')
  }
  const out = []
  for (const item of items.map((s) => s.replace(/\s+/g, ' ').trim()).filter(Boolean)) {
    for (let at = item.indexOf(OFFICIAL_LABEL); at >= 0; at = item.indexOf(OFFICIAL_LABEL, at + 1)) {
      const start = item.lastIndexOf('. ', at)
      out.push(item.slice(start < 0 ? 0 : start + 2, at + OFFICIAL_LABEL.length))
    }
  }
  return out
}

/** Every string of a chart file outside its sources and note that carries the official-text label. */
function labeledStrings(obj, key = '') {
  if (key === 'sources' || key === 'note') return []
  if (typeof obj === 'string') return obj.includes(OFFICIAL_LABEL) ? [obj] : []
  if (Array.isArray(obj)) return obj.flatMap((v) => labeledStrings(v))
  if (obj && typeof obj === 'object') return Object.entries(obj).flatMap(([k, v]) => labeledStrings(v, k))
  return []
}

/**
 * Section 7's restored facts on the real page (F-20261208-1 and F-20261208-2,
 * DECISIONS.md R1 to R3), read from the repo: every sentence of the page text
 * that ends with the official-text label shows on /trade-policy word for word,
 * the page text shows the label as often as content/s7.md has it, and each
 * chart with a source marked "outside_approved_list" shows the label in its
 * note and after every restored fact in its table and takeaway, with the
 * official texts linked among its sources. No other chart shows the label.
 */
async function realOfficialLabels(browser) {
  const text = readText('s7')
  const sentences = labeledSentences(text)
  const inText = text.split(OFFICIAL_LABEL).length - 1
  const charts = readCharts().filter((c) => (c.sources ?? []).some((s) => s?.outside_approved_list === true))
  const { context, page, errors } = await openPage(browser)
  await page.goto(`${BASE}/trade-policy`)
  await waitAllCharts(page)
  await openFolds(page)
  const got = await page.evaluate((lbl) => {
    const flatText = (e) => (e?.textContent ?? '').replace(/\s+/g, ' ')
    // Page text only: each outermost text block, without any chart drawn inside it.
    const proseText = (e) => {
      let t = e.textContent ?? ''
      for (const f of e.querySelectorAll('figure.chart')) t = t.replace(f.textContent ?? '', ' ')
      return t.replace(/\s+/g, ' ')
    }
    const prose = [...document.querySelectorAll('#main .prose')].filter((e) => !e.parentElement?.closest('.prose'))
    return {
      prose: prose.map(proseText).join(' '),
      figures: [...document.querySelectorAll('figure.chart')].map((f) => ({ id: f.id.replace(/^chart-/, ''), text: flatText(f), labeled: flatText(f).includes(lbl) })),
    }
  }, OFFICIAL_LABEL)
  const missing = sentences.filter((s) => !got.prose.includes(s))
  check(
    `/trade-policy: every sentence of the page text that ends with the official-text label shows with it (${sentences.length})`,
    sentences.length > 0 && missing.length === 0,
    missing.join(' | '),
  )
  const onPage = got.prose.split(OFFICIAL_LABEL).length - 1
  check(`/trade-policy: the page text shows the label as often as the text file has it (${inText})`, inText > 0 && onPage === inText, `${onPage} on the page`)
  for (const c of charts) {
    const i = await inspect(page, c.id)
    const fig = got.figures.find((f) => f.id === c.id)
    const note = i?.noteFull ?? i?.noteLead ?? ''
    const facts = labeledStrings(c)
    const notShown = facts.filter((s) => !(fig?.text ?? '').includes(s.replace(/\s+/g, ' ')))
    const official = c.sources.filter((s) => s?.outside_approved_list === true).map((s) => s.url)
    const unlinked = official.filter((u) => !(i?.sourceLinks ?? []).includes(u))
    check(
      `/trade-policy ${c.id}: the note carries the label, each restored fact shows with it (${facts.length}), and the official texts are linked as sources (${official.length})`,
      i?.state === 'ready' && note.includes(OFFICIAL_LABEL) && facts.length > 0 && notShown.length === 0 && unlinked.length === 0,
      `state ${i?.state}, label in note: ${note.includes(OFFICIAL_LABEL)}, not shown: ${notShown.join(' | ')}, not linked: ${unlinked.join(', ')}`,
    )
  }
  const stray = got.figures.filter((f) => f.labeled && !charts.some((c) => c.id === f.id)).map((f) => f.id)
  check(`/trade-policy: only the charts with a source marked outside the approved list (${charts.length}) show the label`, charts.length > 0 && stray.length === 0, stray.join(', '))
  await shot(page, { path: path.join(SHOTS, 'desktop-real-trade-policy-labels.png') })
  check('/trade-policy labels: no console errors', errors.length === 0, errors.join(' || '))
  await context.close()
}

/** Section cards on home: one per page in lib/pages.ts SECTION_PAGES (sections 1 to 7 and the case study). */
const SECTION_CARDS = 8

/** Anchor id of a heading, the same rule as slugify() in src/lib/pageText.ts. */
function slugify(text) {
  const slug = text
    .toLowerCase()
    .normalize('NFKD')
    .replace(/[̀-ͯ]/g, '')
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
  if (slug.length <= 60) return slug || 'section'
  const cut = slug.slice(0, 60)
  return cut.slice(0, cut.lastIndexOf('-') > 20 ? cut.lastIndexOf('-') : 60)
}

/**
 * "Answers by question" (design track, item 2): every numbered question of
 * RUBRIC-CHECKLIST.md in order, each linked to its own heading on its page
 * (worked out here from the page text), chart links that point to the pages
 * that show the charts, takeaways that are a chart file's own words in full,
 * and the question with no chart saying where its answer is.
 */
async function realAnswers(browser) {
  const { context, page, errors } = await openPage(browser)
  const checklist = fs.readFileSync(path.join(ROOT, 'RUBRIC-CHECKLIST.md'), 'utf8')
  const questions = [...checklist.matchAll(/^\|\s*(\d+\.\d+)\s*\|/gm)].map((m) => m[1])
  const real = readCharts()
  const byId = new Map(real.map((c) => [c.id, c]))
  const want = new Map()
  const qOf = (h) => /^(\d+\.\d+)(?=\s|$)/.exec(h)?.[1] ?? null
  for (const p of REAL_PAGES) {
    p.blocks.forEach((b, i) => {
      const h2 = headingsOf(readText(b.content), '##')
      if (i === 0) {
        for (const h of h2) if (qOf(h)) want.set(qOf(h), { href: `${p.path}#${slugify(h)}`, text: h })
      } else if (b.lift && h2[0] && qOf(h2[0])) {
        want.set(qOf(h2[0]), { href: `${p.path}#${b.id}`, text: h2[0] })
      }
    })
  }
  await page.goto(`${BASE}/answers`)
  await page.waitForSelector('.answer-row')
  await page.waitForFunction(() => !document.querySelector('.page-answers .loading-text'))
  const got = await page.evaluate(() =>
    [...document.querySelectorAll('.answer-row')].map((r) => ({
      q: r.dataset.question,
      text: r.querySelector('.answer-q a')?.textContent ?? null,
      href: r.querySelector('.answer-q a')?.getAttribute('href') ?? null,
      takeaway: r.querySelector('.answer-takeaway')?.textContent?.replace(/\s+/g, ' ').trim() ?? null,
      charts: [...r.querySelectorAll('.answer-chart-list a')].map((a) => a.getAttribute('href')),
      none: !!r.querySelector('.answer-none a'),
    })),
  )
  check(`answers: every numbered question of the checklist, in order (${questions.length})`, questions.length > 0 && JSON.stringify(got.map((g) => g.q)) === JSON.stringify(questions), got.map((g) => g.q).join(' '))
  const bad = got.filter((g) => want.get(g.q)?.href !== g.href || want.get(g.q)?.text !== g.text)
  check('answers: each question links to its own heading on its page', bad.length === 0, bad.map((g) => `${g.q} ${g.href} "${g.text}"`).join(' | '))
  const wrong = got.flatMap((g) =>
    g.charts.filter((h) => {
      const id = String(h).split('#chart-')[1]
      const c = byId.get(id)
      return c && h !== `${SECTION_PATH[String(c.section)]}#chart-${id}`
    }),
  )
  check('answers: every chart link points to the page that shows the chart', wrong.length === 0, wrong.join(', '))
  const takeaways = new Set(real.map((c) => `Takeaway. ${c.takeaway}`.replace(/\s+/g, ' ').trim()))
  const notFull = got.filter((g) => g.takeaway && !takeaways.has(g.takeaway))
  check("answers: each takeaway is a chart file's own takeaway, in full", got.some((g) => g.takeaway) && notFull.length === 0, notFull.map((g) => g.q).join(', '))
  const noAnswer = got.filter((g) => !g.charts.length && !g.none)
  check('answers: a question with no chart links to the text that answers it', noAnswer.length === 0, noAnswer.map((g) => g.q).join(', '))
  const appText = await page.evaluate(() => [...document.querySelectorAll('.page-header, .answers-group-title, .answer-q, .answer-none, .answers-more, .toc')].map((e) => e.textContent).join(' | '))
  check('answers: the page prints no internal ids', !INTERNAL_ID.test(appText), (appText.match(INTERNAL_ID) ?? []).join(', '))
  check('answers: no console errors', errors.length === 0, errors.join(' || '))
  await context.close()
}

// ---------- Phones: axis titles and tick labels inside the chart (F-20261125-19) ----------

/** Every chart file the test build can show (real, mock and fixture), by id. Broken fixtures that are not JSON are left out. */
function chartFiles() {
  const dirs = [path.join(ROOT, 'charts'), path.join(APP, 'mock'), path.join(FIX, 'charts')]
  const byId = new Map()
  for (const dir of dirs) {
    for (const f of fs.readdirSync(dir).filter((n) => n.endsWith('.json'))) {
      try {
        const c = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'))
        if (c && typeof c.id === 'string') byId.set(c.id, c)
      } catch {
        // a broken fixture: it shows the error box, so it has no axes to check
      }
    }
  }
  return byId
}

/**
 * Every axis title of every drawn chart lies inside the chart's svg, and so
 * does every tick label. On phones Plotly centers the x-axis title on the
 * plot, which long category names push to the right, so a long title ran off
 * the right edge ("Inward FDI position, million current U") and long names ran
 * off the left one ("5% (goods ...)" for the 35% band). The titles must also
 * show the chart file's own x_label and y_label, word for word (only the line
 * breaks may differ), so nothing is cut or typed in, the unit included.
 * Plotly draws a chart, then makes room for its titles and draws it again, so
 * a chart caught in between is measured again (twice, a second apart) before
 * a problem counts.
 */
async function fitProblems(page, files) {
  let result = await measureFit(page, files)
  for (let again = 0; again < 2 && result.problems.length; again++) {
    await page.waitForTimeout(1000)
    result = await measureFit(page, files)
  }
  return result
}

async function measureFit(page, files) {
  const drawn = await page.evaluate(() =>
    [...document.querySelectorAll('figure.chart')].flatMap((f) => {
      const plot = f.querySelector('.js-plotly-plot')
      const svg = plot?.querySelector('.main-svg')
      if (!svg) return []
      const box = svg.getBoundingClientRect()
      const past = (e) => {
        const r = e.getBoundingClientRect()
        return Math.max(box.left - r.left, r.right - box.right, box.top - r.top, r.bottom - box.bottom)
      }
      const titles = [...plot.querySelectorAll('.infolayer g[class^="g-"][class$="title"]:not(.g-gtitle) text')]
        .filter((t) => t.textContent)
        .map((t) => ({ text: t.textContent, past: past(t) }))
      // Radar axis names (g.angularaxistick) count as tick labels too.
      const ticks = [...plot.querySelectorAll('g.xtick text, g.ytick text, g.angularaxistick text')]
        .filter((t) => t.textContent && t.getBoundingClientRect().width > 0)
        .map((t) => ({ text: t.textContent, past: past(t) }))
      return [{ id: f.id.replace(/^chart-/, ''), titles, ticks }]
    }),
  )
  const squash = (s) => String(s ?? '').replace(/\s+/g, '')
  const problems = []
  for (const d of drawn) {
    for (const t of d.titles) if (t.past > 0.5) problems.push(`${d.id}: axis title "${t.text}" runs ${t.past.toFixed(1)}px past the chart's edge`)
    for (const t of d.ticks) if (t.past > 0.5) problems.push(`${d.id}: tick label "${t.text}" runs ${t.past.toFixed(1)}px past the chart's edge`)
    const c = files.get(d.id)
    if (!c || ['table', 'radar', 'treemap'].includes(c.type)) continue
    const want = [c.x_label, c.y_label].filter(Boolean).map(squash).sort()
    const got = d.titles.map((t) => squash(t.text)).sort()
    if (JSON.stringify(got) !== JSON.stringify(want)) {
      problems.push(`${d.id}: axis titles drawn ${JSON.stringify(d.titles.map((t) => t.text))}, the chart file has ${JSON.stringify([c.x_label, c.y_label])}`)
    }
  }
  return { problems, titles: drawn.reduce((n, d) => n + d.titles.length, 0) }
}

async function realPagesPhone(browser) {
  const files = chartFiles()
  for (const p of [...REAL_PAGES, HOME]) {
    const { context, page, errors } = await openPage(browser, { mobile: true })
    await page.goto(`${BASE}${p.path}`)
    await waitAllCharts(page)
    await openFolds(page)
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth)
    check(`phone ${p.path}: no sideways scrolling`, overflow <= 1, overflow)
    const fit = await fitProblems(page, files)
    check(
      `phone ${p.path}: every axis title (${fit.titles}) and tick label fits inside its chart, and the titles are the chart files' own axis text`,
      fit.titles > 0 && fit.problems.length === 0,
      fit.problems.join(' | '),
    )
    await shot(page, { path: path.join(SHOTS, `phone-real${p.path === '/' ? '-home' : p.path.replace(/\//g, '-')}-top.png`) })
    check(`phone ${p.path}: no console errors`, errors.length === 0, errors.join(' || '))
    await context.close()
  }
}

/** Screens under 360px wide give long titles less room (`small` in Chart.tsx): the same checks on a 320px phone. */
async function realPagesSmallPhone(browser) {
  const files = chartFiles()
  for (const p of [...REAL_PAGES, HOME]) {
    const { context, page, errors } = await openPage(browser, { mobile: true, width: 320 })
    await page.goto(`${BASE}${p.path}`)
    await waitAllCharts(page)
    await openFolds(page)
    const fit = await fitProblems(page, files)
    check(
      `phone 320px ${p.path}: every axis title (${fit.titles}) and tick label fits inside its chart, and the titles are the chart files' own axis text`,
      fit.titles > 0 && fit.problems.length === 0,
      fit.problems.join(' | '),
    )
    check(`phone 320px ${p.path}: no console errors`, errors.length === 0, errors.join(' || '))
    await context.close()
  }
}

async function main() {
  const chrome = findChrome()
  if (!chrome) {
    console.error('No Chrome or Chromium found. Set CHROME_PATH to the browser executable.')
    process.exit(2)
  }
  fs.mkdirSync(SHOTS, { recursive: true })
  prepare('--fixtures')
  let server
  let browser
  try {
    await build({ root: APP, logLevel: 'warn', build: { outDir: OUT_DIR, emptyOutDir: true } })
    server = await preview({
      root: APP,
      logLevel: 'warn',
      preview: { port: PORT, strictPort: true, host: '127.0.0.1' },
      build: { outDir: OUT_DIR },
    })
    browser = await chromium.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] })
    await desktop(browser)
    await fieldFixtures(browser)
    await zeroFixtures(browser)
    await controlFixtures(browser)
    await realPages(browser)
    await realHome(browser)
    await realMethods(browser)
    await realOfficialLabels(browser)
    await realAnswers(browser)
    await realControls(browser)
    await radarFit(browser)
    await intercepted(browser)
    await mobile(browser)
    await realPagesPhone(browser)
    await realPagesSmallPhone(browser)
    await realControlsPhone(browser)
  } catch (e) {
    check('test run finished without crashing', false, e?.stack ?? String(e))
  } finally {
    if (browser) await browser.close()
    if (server) await new Promise((r) => server.httpServer.close(r))
    prepare()
    fs.rmSync(path.join(APP, OUT_DIR), { recursive: true, force: true })
  }
  const failed = results.filter((r) => !r.ok)
  console.log(`\n${results.length - failed.length}/${results.length} checks passed. Screenshots: ${path.relative(APP, SHOTS)}/`)
  process.exit(failed.length ? 1 : 0)
}

await main()
