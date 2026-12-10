// Grader screenshots and render audit of the live EC391 Senegal site.
// Opens every page in Google Chrome (headless) at laptop and phone sizes,
// saves tiled screenshots to reviews/wave6/screens/r5_*, element screenshots
// of every chart card, and a JSON audit of what each page renders.
// Usage: node reviews/wave6/scratch/r5_shots.mjs [baseUrl]
import fs from 'node:fs'
import path from 'node:path'
import { createRequire } from 'node:module'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const require = createRequire(import.meta.url)
const { chromium } = require(path.join(ROOT, 'app/node_modules/playwright-core'))

const BASE = process.argv[2] || 'https://ec391-senegal-app.vercel.app'
const SCREENS = path.join(ROOT, 'reviews/wave6/screens')
const SCRATCH = path.join(ROOT, 'reviews/wave6/scratch')
fs.mkdirSync(SCREENS, { recursive: true })

const ROUTES = [
  ['home', '/'],
  ['answers', '/answers'],
  ['s1', '/profile'],
  ['s2', '/macro'],
  ['s3', '/trade'],
  ['s4', '/comparative-advantage'],
  ['s5', '/value-chains'],
  ['s6', '/fdi'],
  ['s7', '/trade-policy'],
  ['s9', '/case-study'],
  ['methods', '/methods'],
  ['promptlog', '/prompt-log'],
]
const ONLY = process.env.ONLY ? new Set(process.env.ONLY.split(',')) : null

const LAPTOP = { width: 1440, height: 900 }
const PHONE = { width: 390, height: 844 }
const TILE = 1800
const MAX_TILES = 40

const sleep = (ms) => new Promise((r) => setTimeout(r, ms))

async function waitForCharts(page, timeoutMs = 150000) {
  const t0 = Date.now()
  let last = -1
  let stable = 0
  while (Date.now() - t0 < timeoutMs) {
    const s = await page.evaluate(() => {
      const figs = [...document.querySelectorAll('figure.chart')]
      const loading = figs.filter((f) => f.getAttribute('data-state') === 'loading').length
      const textLoading = document.querySelectorAll('.loading-text, .chart-loading-text').length
      return { total: figs.length, loading, textLoading }
    })
    if (s.loading === 0 && s.textLoading === 0 && s.total === last) {
      stable++
      if (stable >= 2) return s
    } else stable = 0
    last = s.total
    await sleep(700)
  }
  return await page.evaluate(() => ({
    total: document.querySelectorAll('figure.chart').length,
    loading: document.querySelectorAll('figure.chart[data-state="loading"]').length,
    timedOut: true,
  }))
}

async function openFolds(page) {
  // Open "More detail" chart folds and "A note on ..." text folds so every chart draws.
  await page.evaluate(() => {
    for (const d of document.querySelectorAll('details.chart-fold, details.text-fold')) {
      if (!d.open) {
        d.open = true
        d.dispatchEvent(new Event('toggle'))
      }
    }
  })
  await sleep(500)
  await page.evaluate(() => {
    for (const d of document.querySelectorAll('details.chart-fold')) {
      if (!d.open) {
        d.open = true
        d.dispatchEvent(new Event('toggle'))
      }
    }
  })
}

async function audit(page) {
  return await page.evaluate(() => {
    const txt = (el) => (el ? el.textContent.replace(/\s+/g, ' ').trim() : '')
    const figs = [...document.querySelectorAll('figure.chart')].map((f) => {
      const plot = f.querySelector('.chart-plot')
      const svgX = f.querySelector('.g-xtitle text, .xtitle')
      const svgY = f.querySelector('.g-ytitle text, .ytitle')
      const svgY2 = f.querySelector('.g-y2title text, .y2title')
      const rect = f.getBoundingClientRect()
      const legendHtml = f.querySelectorAll('.chart-legend li, .chart-legend .legend-item').length
      const legendSvg = f.querySelectorAll('.legend .traces').length
      const inFold = !!f.closest('details.chart-fold')
      const inTextFold = !!f.closest('details.text-fold')
      const detailsOpen = f.closest('details') ? f.closest('details').open : null
      return {
        id: f.id.replace(/^chart-/, ''),
        state: f.getAttribute('data-state'),
        plotState: plot ? plot.getAttribute('data-plot-state') : null,
        type: [...f.classList].find((c) => c.startsWith('chart-type-'))?.replace('chart-type-', ''),
        questions: txt(f.querySelector('.chart-questions')),
        title: txt(f.querySelector('.chart-title')),
        xTitle: txt(svgX),
        yTitle: txt(svgY),
        y2Title: txt(svgY2),
        takeaway: txt(f.querySelector('.chart-takeaway')),
        rank: txt(f.querySelector('.chart-rank')),
        noteLead: txt(f.querySelector('.chart-note-lead')),
        brief: txt(f.querySelector('.chart-brief')),
        foldLabel: txt(f.querySelector('.chart-more summary')),
        legendItems: legendHtml + legendSvg,
        traces: f.querySelectorAll('.js-plotly-plot .trace, .js-plotly-plot .trace.bars, .js-plotly-plot g.trace').length,
        tableRows: f.querySelectorAll('table tbody tr').length,
        tableCols: f.querySelectorAll('table thead th').length,
        peerSwitcher: !!f.querySelector('.peer-switcher, details.peer-switcher, .peers'),
        yearSlider: !!f.querySelector('.year-slider, input[type=range]'),
        error: txt(f.querySelector('.chart-plot-status-error, .chart-error')),
        height: Math.round(rect.height),
        width: Math.round(rect.width),
        inFold,
        inTextFold,
        detailsOpen,
        mock: f.classList.contains('is-mock'),
      }
    })
    const fromClass = [...document.querySelectorAll('.from-class')].map((a) => ({
      title: txt(a.querySelector('.from-class-title')),
      items: a.querySelectorAll('li').length,
      shown: a.querySelectorAll(':scope > ul > li').length,
      more: txt(a.querySelector('.from-class-more summary')),
    }))
    const headings = [...document.querySelectorAll('main h2, .page-block h2, h2')].map((h) => txt(h))
    const h3s = [...document.querySelectorAll('main h3:not(.chart-title):not(.from-class-title)')].map((h) => txt(h))
    const toc = [...document.querySelectorAll('.page-toc li')].map((li) => txt(li))
    const body = document.body
    const over = Math.max(body.scrollWidth, document.documentElement.scrollWidth) - window.innerWidth
    const bad = []
    const re = /\b(undefined|NaN|\[object Object\]|null)\b|G1\.\d|T\d\.\d|F-2026|pending clearance|TODO/g
    const all = body.innerText
    let m
    while ((m = re.exec(all)) && bad.length < 20) bad.push(all.slice(Math.max(0, m.index - 60), m.index + 60).replace(/\s+/g, ' '))
    return {
      title: document.title,
      h1: txt(document.querySelector('h1')),
      lead: txt(document.querySelector('.page-lead')),
      headings,
      h3s,
      toc,
      fromClass,
      figures: figs,
      chartErrors: document.querySelectorAll('.chart-error').length,
      textFolds: document.querySelectorAll('details.text-fold').length,
      chartFolds: document.querySelectorAll('details.chart-fold').length,
      placeholders: [...document.querySelectorAll('.placeholder')].map(txt),
      horizontalOverflowPx: over,
      docHeight: Math.max(body.scrollHeight, document.documentElement.scrollHeight),
      suspiciousText: bad,
      innerText: all,
    }
  })
}

async function tiles(page, prefix, width, maxTiles, tileH) {
  const h = await page.evaluate(() => Math.max(document.body.scrollHeight, document.documentElement.scrollHeight))
  const files = []
  for (let i = 0, y = 0; y < h && i < maxTiles; i++, y += tileH) {
    const file = path.join(SCREENS, `${prefix}_${String(i + 1).padStart(2, '0')}.png`)
    await page.screenshot({ path: file, fullPage: true, clip: { x: 0, y, width, height: Math.min(tileH, h - y) } })
    files.push(path.basename(file))
  }
  return { docHeight: h, files }
}

async function run() {
  const browser = await chromium.launch({
    executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    headless: true,
  })
  const report = { base: BASE, when: new Date().toISOString(), pages: {} }
  for (const [key, route] of ROUTES) {
    if (ONLY && !ONLY.has(key)) continue
    const consoleErrors = []
    const failed = []
    const ctx = await browser.newContext({ viewport: LAPTOP, deviceScaleFactor: 1 })
    const page = await ctx.newPage()
    page.on('console', (msg) => {
      if (msg.type() === 'error' || msg.type() === 'warning') consoleErrors.push(`${msg.type()}: ${msg.text().slice(0, 300)}`)
    })
    page.on('pageerror', (e) => consoleErrors.push(`pageerror: ${String(e).slice(0, 300)}`))
    page.on('requestfailed', (r) => failed.push(`${r.url()} ${r.failure()?.errorText ?? ''}`))
    const t0 = Date.now()
    const entry = { route, laptop: {}, phone: {} }
    try {
      await page.goto(BASE + route, { waitUntil: 'networkidle', timeout: 120000 })
      const wait1 = await waitForCharts(page)
      // Screenshots as she sees it first: folds closed.
      entry.laptop.defaultTiles = await tiles(page, `r5_${key}_laptop`, LAPTOP.width, MAX_TILES, TILE)
      entry.laptop.auditClosed = await audit(page)
      // Then open folds so every chart draws, and audit again.
      await openFolds(page)
      const wait2 = await waitForCharts(page)
      await sleep(1500)
      entry.laptop.waits = { wait1, wait2 }
      const open = await audit(page)
      entry.laptop.auditOpen = open
      fs.writeFileSync(path.join(SCRATCH, `r5_text_${key}.txt`), open.innerText)
      delete open.innerText
      delete entry.laptop.auditClosed.innerText
      // Element screenshots of every chart card.
      entry.laptop.chartShots = []
      for (const f of open.figures) {
        const loc = page.locator(`#chart-${f.id}`)
        try {
          await loc.scrollIntoViewIfNeeded({ timeout: 5000 })
          await sleep(150)
          const file = path.join(SCREENS, `r5_chart_${f.id}.png`)
          await loc.screenshot({ path: file, timeout: 15000 })
          entry.laptop.chartShots.push(path.basename(file))
        } catch (e) {
          entry.laptop.chartShots.push(`FAILED ${f.id}: ${String(e).slice(0, 120)}`)
        }
      }
      entry.laptop.consoleErrors = consoleErrors.slice(0, 40)
      entry.laptop.failedRequests = failed.slice(0, 40)
      entry.laptop.ms = Date.now() - t0
    } catch (e) {
      entry.laptop.error = String(e).slice(0, 500)
    }
    await ctx.close()

    // Phone pass: default state only, first tiles, plus a few element shots.
    const ctx2 = await browser.newContext({ viewport: PHONE, deviceScaleFactor: 2, isMobile: true, hasTouch: true })
    const p2 = await ctx2.newPage()
    const t1 = Date.now()
    try {
      await p2.goto(BASE + route, { waitUntil: 'networkidle', timeout: 120000 })
      const w = await waitForCharts(p2)
      entry.phone.wait = w
      entry.phone.tiles = await tiles(p2, `r5_${key}_phone`, PHONE.width, 5, 1600)
      const a = await audit(p2)
      delete a.innerText
      entry.phone.audit = a
      // Element shots of the first two charts and any table at phone width.
      const ids = a.figures.filter((f) => !f.inFold && !f.inTextFold).slice(0, 2).map((f) => f.id)
      const firstTable = a.figures.find((f) => f.type === 'table' && !f.inFold && !f.inTextFold)
      if (firstTable && !ids.includes(firstTable.id)) ids.push(firstTable.id)
      entry.phone.chartShots = []
      for (const id of ids) {
        try {
          const loc = p2.locator(`#chart-${id}`)
          await loc.scrollIntoViewIfNeeded({ timeout: 5000 })
          await sleep(150)
          const file = path.join(SCREENS, `r5_phone_chart_${id}.png`)
          await loc.screenshot({ path: file, timeout: 15000 })
          entry.phone.chartShots.push(path.basename(file))
        } catch (e) {
          entry.phone.chartShots.push(`FAILED ${id}: ${String(e).slice(0, 120)}`)
        }
      }
      entry.phone.ms = Date.now() - t1
    } catch (e) {
      entry.phone.error = String(e).slice(0, 500)
    }
    await ctx2.close()
    report.pages[key] = entry
    fs.writeFileSync(path.join(SCRATCH, 'r5_render_audit.json'), JSON.stringify(report, null, 1))
    console.log(`${key} done: laptop ${entry.laptop.ms ?? 'ERR'} ms, phone ${entry.phone.ms ?? 'ERR'} ms, charts ${entry.laptop.auditOpen?.figures?.length ?? '?'}`)
  }
  await browser.close()
  console.log('ALL DONE')
}

run().catch((e) => {
  console.error(e)
  process.exit(1)
})
