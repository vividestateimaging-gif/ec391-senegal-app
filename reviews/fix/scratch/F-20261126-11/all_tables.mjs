// F-20261126-11 scratch: every table on every page, at 1440x900 and 390x844.
// Adapted from reviews/fix/scratch/table_overflow_cue.mjs (F-20261125-5): opens every folded
// "Show the numbers as a table" view and data dictionary group first, then rates each table:
//   fits                  the table is not wider than its box
//   scrolls, cue visible  wider than its box, with the hint line and the right fade on screen
//   CUT, no visible cue   wider than its box (or past the main column) with no cue
// Also records the fit step TableScroll chose (data-fit on .table-frame) and the table height.
// Usage (from the repo root): node reviews/fix/scratch/F-20261126-11/all_tables.mjs <baseUrl> <label> [pageKey ...]
import { createRequire } from 'node:module'
import fs from 'node:fs'
import path from 'node:path'

const require = createRequire('/Users/caydenkhullar/Projects/ec391-senegal-app/app/package.json')
const { chromium } = require('playwright-core')

const OUT = '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/fix/scratch/F-20261126-11'
const baseUrl = (process.argv[2] || 'http://127.0.0.1:4311').replace(/\/$/, '')
const label = process.argv[3] || 'run'
const ALL = {
  home: '/', s1: '/profile', s2: '/macro', s3: '/trade', s4: '/comparative-advantage', s5: '/value-chains',
  s6: '/fdi', s7: '/trade-policy', s9: '/case-study', methods: '/methods', charts: '/charts',
}
const keys = process.argv.slice(4).length ? process.argv.slice(4) : Object.keys(ALL)
const VIEWPORTS = {
  laptop: { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 },
  phone: { viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true },
}

const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const browser = await chromium.launch({ executablePath: chrome, headless: true })
const report = { label, baseUrl, when: new Date().toISOString(), pages: [] }

async function settle(page) {
  const t0 = Date.now()
  while (Date.now() - t0 < 120000) {
    const left = await page.evaluate(() => document.querySelectorAll('figure.chart-loading').length)
    if (left === 0) break
    await page.waitForTimeout(300)
  }
  await page.waitForTimeout(300)
}

async function openAll(page) {
  await page.evaluate(() => {
    document.querySelectorAll('main details.table-view, main details.manifest-group').forEach((d) => { d.open = true })
  })
  await page.waitForTimeout(700)
  await page.evaluate(() => new Promise((res) => requestAnimationFrame(() => requestAnimationFrame(res))))
}

async function measure(page) {
  return page.evaluate(() => {
    const main = document.querySelector('main')
    const mr = main.getBoundingClientRect()
    const cs = getComputedStyle(main)
    const contentRight = mr.right - parseFloat(cs.paddingRight)
    const visible = (el) => !!el && el.getClientRects().length > 0 && getComputedStyle(el).visibility !== 'hidden'
    const out = []
    document.querySelectorAll('main table').forEach((t, i) => {
      const box = t.closest('.table-scroll') || t.parentElement
      const frame = box.closest('.table-frame')
      const fig = t.closest('figure.chart')
      const kind = t.closest('.manifest-group') ? 'data dictionary'
        : t.closest('.table-view') ? 'chart data view'
        : fig ? 'table chart'
        : t.closest('.prose') ? 'page text'
        : 'other'
      const r = t.getBoundingClientRect()
      const br = box.getBoundingClientRect()
      const fr = fig ? fig.getBoundingClientRect() : br
      const overflows = box.scrollWidth > box.clientWidth + 1
      // The table and its box must stay inside main's content box. The card may reach into
      // main's padding (phones use a -4px margin on purpose) but never past main itself.
      const pastMain = (Math.max(r.right, br.right) > contentRight + 1 || fr.right > mr.right + 1) && !overflows
      const hint = frame?.querySelector(':scope > .table-hint')
      const after = frame ? getComputedStyle(frame, '::after') : null
      const fade = !!after && after.content !== 'none' && Number(after.opacity) > 0.05
      const status = !overflows && !pastMain ? 'fits'
        : overflows && visible(hint) && fade ? 'scrolls, cue visible'
        : 'CUT, no visible cue'
      out.push({
        i, kind,
        id: fig ? fig.id.replace(/^chart-/, '') : null,
        firstHeader: (t.querySelector('th') || t.querySelector('td'))?.textContent.trim().slice(0, 40),
        cols: t.rows[0]?.cells.length ?? 0,
        tableW: Math.round(r.width), boxW: box.clientWidth, cardW: Math.round(fr.width),
        overflowBy: box.scrollWidth - box.clientWidth,
        height: Math.round(r.height),
        fit: frame?.dataset.fit ?? null,
        status,
      })
    })
    return { tables: out, pageOverflow: document.documentElement.scrollWidth - window.innerWidth }
  })
}

for (const [vpName, opts] of Object.entries(VIEWPORTS)) {
  const ctx = await browser.newContext(opts)
  ctx.setDefaultTimeout(90000)
  ctx.setDefaultNavigationTimeout(180000)
  const page = await ctx.newPage()
  for (const key of keys) {
    await page.goto(baseUrl + ALL[key], { waitUntil: 'networkidle' })
    await settle(page)
    if (key === 'methods') await page.waitForSelector('.manifest-group', { timeout: 30000 })
    await openAll(page)
    const m = await measure(page)
    const n = (s) => m.tables.filter((t) => t.status === s).length
    const fitSteps = m.tables.filter((t) => t.fit).map((t) => `${t.id ?? t.firstHeader}:${t.fit}`)
    console.log(`${vpName} ${key}: ${m.tables.length} tables, ${n('fits')} fit, ${n('scrolls, cue visible')} scroll with cue, ${n('CUT, no visible cue')} CUT | page overflow ${m.pageOverflow}px${fitSteps.length ? ` | fit steps: ${fitSteps.join(', ')}` : ''}`)
    for (const t of m.tables.filter((x) => x.status !== 'fits' && vpName === 'laptop')) {
      console.log(`   #${t.i} ${t.kind}${t.id ? ` ${t.id}` : ''} | "${t.firstHeader}" | ${t.cols} cols | table ${t.tableW} in box ${t.boxW} (+${t.overflowBy}) | ${t.status}`)
    }
    report.pages.push({ viewport: vpName, key, route: ALL[key], ...m })
  }
  await ctx.close()
}
await browser.close()
const jsonFile = path.join(OUT, `all-tables-${label}.json`)
fs.writeFileSync(jsonFile, `${JSON.stringify(report, null, 1)}\n`)
console.log(`wrote ${path.relative('/Users/caydenkhullar/Projects/ec391-senegal-app', jsonFile)}`)
