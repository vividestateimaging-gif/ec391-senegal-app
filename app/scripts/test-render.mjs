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

async function openPage(browser, { mobile = false } = {}) {
  const context = await browser.newContext(
    mobile
      ? { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }
      : { viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 },
  )
  const page = await context.newPage()
  const errors = []
  page.on('console', (m) => {
    if (m.type() === 'error') errors.push(m.text())
  })
  page.on('pageerror', (e) => errors.push(String(e)))
  return { context, page, errors }
}

async function waitCharts(page, ids) {
  await page.waitForFunction(
    (list) =>
      list.every((id) => {
        const f = document.getElementById(`chart-${id}`)
        return f && (f.dataset.state === 'ready' || f.dataset.state === 'error')
      }),
    ids,
    { timeout: 30000 },
  )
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
      tableViewRows: fig.querySelectorAll('.table-view tbody tr').length,
      tableRows: fig.querySelectorAll('.table-scroll tbody tr').length,
      tableText: txt('.table-scroll tbody'),
      switcher: !!q('.peer-switcher'),
      switcherOpen: q('.peer-switcher')?.open ?? null,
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

async function clickChip(page, chartId, iso3) {
  await page.locator(`#chart-${chartId} label.chip`, { has: page.locator(`input[data-iso3="${iso3}"]`) }).click()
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
  check('line: peer switcher shown and open on desktop', line.switcher && line.switcherOpen === true)
  check('line: Plotly draws the legend on desktop', line.plotLegend && line.htmlLegend.length === 0)
  check('line: table view has one row per year', line.tableViewRows === 10, line.tableViewRows)
  check('line: year ticks have no thousands comma', line.svgText.includes('2002') && !line.svgText.includes('2,00'), line.svgText.slice(0, 200))
  await page.screenshot({ path: path.join(SHOTS, 'desktop-trade.png'), fullPage: true })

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
  await page.locator('#chart-mock-line button', { hasText: 'Default peers' }).click()
  await page.waitForTimeout(250)
  line = await inspect(page, 'mock-line')
  check('switcher: "Default peers" restores the default view', names(line).length === 5 && names(line).includes("Côte d'Ivoire"), names(line).join(', '))
  await page.locator('#chart-mock-line button', { hasText: 'Senegal only' }).click()
  await page.waitForTimeout(250)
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
  await page.screenshot({ path: path.join(SHOTS, 'desktop-macro.png'), fullPage: true })

  // Section 4: heatmap with year slider.
  await page.goto(`${BASE}/comparative-advantage`)
  await waitCharts(page, ['mock-heatmap'])
  let heat = await inspect(page, 'mock-heatmap')
  checkCommon(heat, 'heatmap (mock-heatmap)', { x: 'Country', y: 'Product group' })
  check('heatmap: year slider starts at the last year', heat.slider && heat.sliderValue === '2010', heat.sliderValue)
  const z2010 = heat.z
  const range2010 = JSON.stringify(heat.zrange)
  check('heatmap: color range centered on zmid', range2010 === JSON.stringify([-1, 3]), range2010)
  await page.screenshot({ path: path.join(SHOTS, 'desktop-heatmap.png'), fullPage: true })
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
  await page.screenshot({ path: path.join(SHOTS, 'desktop-case-study-errors.png'), fullPage: true })

  // Other pages.
  await page.goto(`${BASE}/`)
  await page.waitForSelector('.card-grid')
  check('home: title and 8 section cards', (await page.locator('h1').textContent()).includes('Senegal') && (await page.locator('.card-grid .card').count()) === 8)
  check('home: mock preview banner in the test build', (await page.locator('.mock-banner').count()) === 1)
  await page.screenshot({ path: path.join(SHOTS, 'desktop-home.png'), fullPage: true })

  await page.goto(`${BASE}/methods`)
  await page.waitForSelector('#sources-heading')
  check('methods: data sources section', (await page.locator('#sources-heading').textContent()) === 'Data sources')

  await page.goto(`${BASE}/prompt-log`)
  await page.waitForSelector('#prompts .doc-body')
  await page.waitForSelector('#ai-checks .doc-body')
  check('prompt log: PROMPTS.md rendered', (await page.locator('#prompts .doc-body h3').first().textContent()).includes('Prompt Log'))
  check('prompt log: AI-CHECKS.md rendered', (await page.locator('#ai-checks .doc-body h3').first().textContent()).includes('AI Checks'))
  check('prompt log: download link for the Markdown file', (await page.locator('#prompts a[download]').getAttribute('href')).endsWith('/data/docs/PROMPTS.md'))
  await page.screenshot({ path: path.join(SHOTS, 'desktop-prompt-log.png') })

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
  await page.locator('.site-nav a', { hasText: 'FDI' }).click()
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
    await page.screenshot({ path: path.join(SHOTS, 'desktop-trade-with-text.png'), fullPage: true })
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
    await page.screenshot({ path: path.join(SHOTS, 'desktop-methods-manifest.png'), fullPage: true })
    check('methods: no console errors', errors.length === 0, errors.join(' || '))
    await context.close()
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
  await page.screenshot({ path: path.join(SHOTS, 'phone-trade.png'), fullPage: true })

  const nav = page.locator('#site-nav')
  check('phone: menu is hidden until opened', !(await nav.isVisible()))
  await page.locator('.menu-toggle').click()
  check('phone: menu opens', await nav.isVisible())
  check('phone: menu button reports its state', (await page.locator('.menu-toggle').getAttribute('aria-expanded')) === 'true')
  await page.screenshot({ path: path.join(SHOTS, 'phone-menu-open.png') })
  await nav.locator('a', { hasText: 'Comparative advantage' }).click()
  await page.waitForURL(`${BASE}/comparative-advantage`)
  await waitCharts(page, ['mock-heatmap'])
  check('phone: menu closes after choosing a page', !(await nav.isVisible()))
  const heat = await inspect(page, 'mock-heatmap')
  checkCommon(heat, 'phone heatmap (mock-heatmap)', { x: 'Country', y: 'Product group' })
  check('phone: heatmap color bar sits flat above the chart', heat.traces[0]?.colorbarOrientation === 'h')
  const overflow4 = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth)
  check('phone: no sideways scrolling on page 4', overflow4 <= 1, overflow4)
  await page.screenshot({ path: path.join(SHOTS, 'phone-heatmap.png'), fullPage: true })

  await page.goto(`${BASE}/macro`)
  await waitCharts(page, ['mock-radar'])
  const overflow2 = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth)
  check('phone: no sideways scrolling on page 2 (radar)', overflow2 <= 1, overflow2)
  await page.screenshot({ path: path.join(SHOTS, 'phone-radar.png'), fullPage: true })

  await page.goto(`${BASE}/`)
  await page.waitForSelector('.card-grid')
  await page.screenshot({ path: path.join(SHOTS, 'phone-home.png'), fullPage: true })
  check('phone: no console errors', errors.length === 0, errors.join(' || '))
  await context.close()
}

// ---------- Optional chart fields (T4.1a) ----------

/** Plot details the field checks need: traces, shapes, annotations, keys and notes. */
async function inspectFields(page, id) {
  return page.evaluate((cid) => {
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
      pending: txt('.chart-pending'),
      meta: txt('.chart-meta'),
      eventsTableRows: tables[1] ? tables[1].querySelectorAll('tbody tr').length : 0,
    }
  }, id)
}

const byName = (info, name) => info.traces.filter((t) => t.name === name)
const INTERNAL_ID = /\b(G\d+(\.\d+)?|X\d+|T\d+\.\d+[a-z]?|D\d{1,2})\b/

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
  check('fields: pending clearance in plain words, no id', f.pending?.includes('CEPII') && !INTERNAL_ID.test(f.pending), f.pending)
  check('fields: question numbers only, no checklist ids', f.meta?.includes('Answers question 9.2.') && !INTERNAL_ID.test(f.meta), f.meta)

  // preliminary_x without forecast series: every series is marked, and the
  // "preliminary" continuation series keeps Senegal's color.
  const p = await inspectFields(page, 'fixture-preliminary')
  const contin = byName(p, 'Senegal, 2025 preliminary').find((t) => t.showlegend)
  check('fields: preliminary series keeps the color of the series it continues', contin?.lineColor === COLORS.SEN && contin?.dash === 'dot', JSON.stringify(contin))
  const civOpen = byName(p, "Côte d'Ivoire").find((t) => !t.showlegend && t.mode?.startsWith('markers'))
  check('fields: every series is marked when there is no forecast series', JSON.stringify(civOpen?.x) === '[2025]' && civOpen.customdata[0].endsWith('(preliminary)'), JSON.stringify(civOpen))
  check('fields: key line for preliminary values', p.prelimNote === 'Lighter dotted lines with open markers are preliminary values (2025).', p.prelimNote)
  check('fields: an unknown pending id gets the general sentence, never the id', p.pending?.includes("waiting for our professor's approval") && !p.pending.includes('T9.9'), p.pending)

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
  await page.locator('#chart-fixture-points').screenshot({ path: path.join(SHOTS, 'desktop-fixture-points.png') })
  await page.locator('#chart-fixture-forecast').screenshot({ path: path.join(SHOTS, 'desktop-fixture-forecast.png') })
  check('fields: no console errors', errors.length === 0, errors.join(' || '))
  await context.close()
}

// ---------- The real pages wired in T4.1a (T4.1 adds the others to this list) ----------

const REAL_PAGES = [
  { path: '/profile', content: 's1', section: '1' },
  { path: '/macro', content: 's2', section: '2' },
  { path: '/trade-policy', content: 's7', section: '7' },
  { path: '/case-study', content: 's9', section: '9' },
]

/** What a page should show, read from the repo: title, "## " headings, placed charts, class links, chart files. */
function expected(p) {
  const text = fs.readFileSync(path.join(ROOT, 'content', `${p.content}.md`), 'utf8')
  const lines = text.split(/\r?\n/)
  const first = lines.find((l) => l.trim() !== '') ?? ''
  const title = /^#\s+/.test(first) ? first.replace(/^#\s+/, '').trim().replace(/^\d+\.?\s+(?=\S)/, '') : null
  const headings = lines.filter((l) => /^##\s+/.test(l)).length
  const placed = [...text.matchAll(/^[ \t]*\[\[chart:([A-Za-z0-9._-]+)\]\][ \t]*$/gm)].map((m) => m[1])
  const links = JSON.parse(fs.readFileSync(path.join(ROOT, 'config', 'class_links.json'), 'utf8'))
  const classLinks = links.filter((l) => String(l.section) === p.section).length
  const charts = fs
    .readdirSync(path.join(ROOT, 'charts'))
    .filter((f) => f.endsWith('.json'))
    .map((f) => JSON.parse(fs.readFileSync(path.join(ROOT, 'charts', f), 'utf8')))
    .filter((c) => String(c.section) === p.section)
  return { title, headings, placed, classLinks, charts }
}

async function waitAllCharts(page) {
  await page.waitForSelector('figure.chart', { timeout: 30000 })
  await page.waitForFunction(
    () => [...document.querySelectorAll('figure.chart')].every((f) => f.dataset.state === 'ready' || f.dataset.state === 'error'),
    null,
    { timeout: 90000 },
  )
}

async function realPages(browser) {
  for (const p of REAL_PAGES) {
    const { context, page, errors } = await openPage(browser)
    const want = expected(p)
    await page.goto(`${BASE}${p.path}`)
    await waitAllCharts(page)
    const got = await page.evaluate(() => {
      const block = document.querySelector('.page-block')
      const box = block?.querySelector(':scope > .from-class')
      const firstH2 = block?.querySelector(':scope > .prose h2')
      const firstProse = block?.querySelector(':scope > .prose')
      const follows = (a, b) => !!(a && b && a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING)
      const sameRefs = [...document.querySelectorAll('.prose a.chart-ref')].filter((a) => a.getAttribute('href').startsWith(location.pathname + '#'))
      return {
        h1: document.querySelector('h1')?.textContent ?? null,
        h1Count: document.querySelectorAll('h1').length,
        toc: document.querySelectorAll('.page-toc li').length,
        tocTargetsExist: [...document.querySelectorAll('.page-toc a')].every((a) => !!document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)))),
        boxes: document.querySelectorAll('.from-class').length,
        boxItems: box ? box.querySelectorAll('li').length : 0,
        boxAfterIntro: follows(firstProse, box) && follows(box, firstH2),
        figures: Object.fromEntries([...document.querySelectorAll('figure.chart')].map((f) => [f.id.replace(/^chart-/, ''), f.dataset.state])),
        errorBoxes: [...document.querySelectorAll('.chart-error')].map((e) => e.closest('figure')?.id ?? '?').filter((id) => !id.startsWith('chart-fixture-')),
        appText: [...document.querySelectorAll('.chart-pending, .chart-meta, .chart-rank, .chart-key')].map((e) => e.textContent).join(' | '),
        refs: document.querySelectorAll('.prose a.chart-ref').length,
        sameRefsResolve: sameRefs.every((a) => !!document.getElementById(a.getAttribute('href').split('#')[1])),
        sameRefs: sameRefs.length,
      }
    })
    const label = `${p.path}`
    check(`${label}: the page title is the page text's title`, want.title === null || (got.h1 === want.title && got.h1Count === 1), `${got.h1} vs ${want.title}`)
    check(`${label}: "On this page" lists every section and each link has a target`, got.toc === want.headings && got.tocTargetsExist, `${got.toc} of ${want.headings}`)
    check(`${label}: From class box with all ${want.classLinks} class links, after the opening text`, got.boxes === 1 && got.boxItems === want.classLinks && got.boxAfterIntro, `${got.boxes} boxes, ${got.boxItems} links, after intro: ${got.boxAfterIntro}`)
    const notDrawn = want.placed.filter((id) => got.figures[id] !== 'ready')
    check(`${label}: every chart placed in the text is drawn (${want.placed.length})`, want.placed.length > 0 && notDrawn.length === 0, notDrawn.join(', '))
    const missing = want.charts.map((c) => c.id).filter((id) => !(id in got.figures))
    check(`${label}: every chart of the section is on the page (${want.charts.length})`, missing.length === 0, missing.join(', '))
    check(`${label}: no error boxes on real charts`, got.errorBoxes.length === 0, got.errorBoxes.join(', '))
    check(`${label}: the app prints no internal ids`, !INTERNAL_ID.test(got.appText), (got.appText.match(INTERNAL_ID) ?? []).join(', '))
    check(`${label}: chart ids in the text link to their charts`, got.refs > 0 && got.sameRefsResolve, `${got.refs} links, ${got.sameRefs} on this page`)

    // Every optional field of every real chart on the page is drawn.
    const problems = []
    for (const c of want.charts) {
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
      if (Array.isArray(c.pending_clearance) && c.pending_clearance.length && (!info.pending || INTERNAL_ID.test(info.pending))) problems.push(`${c.id}: pending clearance missing or shows an id`)
      const xs = (c.data?.series ?? []).flatMap((s) => s.x ?? [])
      if (xs.length && xs.every((v) => typeof v === 'string' && /^\d{4}-\d{2}$/.test(v)) && info.xtype !== 'date') problems.push(`${c.id}: months not on a date axis`)
      if (Array.isArray(c.reference_lines) && c.reference_lines.length && !info.shapes.some((s) => s.yref === 'y' || s.xref === 'x')) problems.push(`${c.id}: reference line missing`)
      for (const s of c.data?.series ?? []) {
        if (s.dash && c.type === 'line' && !byName(info, s.name).some((t) => t.dash === s.dash)) problems.push(`${c.id}: ${s.name} not ${s.dash}`)
      }
    }
    check(`${label}: events, preliminary marks, ranks, pending notes, months, guide lines and dashes all drawn`, problems.length === 0, problems.join(' | '))
    await page.screenshot({ path: path.join(SHOTS, `desktop-real${p.path.replace(/\//g, '-')}-top.png`) })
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
    check('direct link to a section: no console errors', errors.length === 0, errors.join(' || '))
    await context.close()
  }
}

async function realPagesPhone(browser) {
  for (const p of REAL_PAGES) {
    const { context, page, errors } = await openPage(browser, { mobile: true })
    await page.goto(`${BASE}${p.path}`)
    await waitAllCharts(page)
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth)
    check(`phone ${p.path}: no sideways scrolling`, overflow <= 1, overflow)
    await page.screenshot({ path: path.join(SHOTS, `phone-real${p.path.replace(/\//g, '-')}-top.png`) })
    check(`phone ${p.path}: no console errors`, errors.length === 0, errors.join(' || '))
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
    await realPages(browser)
    await intercepted(browser)
    await mobile(browser)
    await realPagesPhone(browser)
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
