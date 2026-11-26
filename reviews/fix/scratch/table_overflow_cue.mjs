// F-20261125-5 scratch: table overflow and scroll-cue check.
// Adapted from reviews/wave5/scratch/table_overflow.mjs (T5.3 grader). Differences:
//   - opens every folded "Show the numbers as a table" view and data dictionary group first,
//     so it measures what a reader sees after opening them
//   - measures each table against its scroll box (.table-scroll) and the main column
//   - a table wider than its box passes only if a visible cue is on screen: the hint line
//     (.table-hint) and the edge fade (::after of .table-frame) must both be visible
//   - counts semicolons and em dashes in the Methods page text (visible text, then all text
//     with every group open) and names the element each one sits in
//   - takes screenshots of chosen tables
// Usage: node table_overflow_cue.mjs <baseUrl> <label> [pageKey ...]
//   pageKey: home s1 s2 s3 s4 s5 s6 s7 s9 methods charts (default: home s9 methods)
import { createRequire } from 'node:module'
import fs from 'node:fs'
import path from 'node:path'

const require = createRequire('/Users/caydenkhullar/Projects/ec391-senegal-app/app/package.json')
const { chromium } = require('playwright-core')

const OUT = '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/fix/scratch/F-20261125-5'
const baseUrl = (process.argv[2] || 'http://localhost:4191').replace(/\/$/, '')
const label = process.argv[3] || 'run'
const ALL = {
  home: '/', s1: '/profile', s2: '/macro', s3: '/trade', s4: '/comparative-advantage', s5: '/value-chains',
  s6: '/fdi', s7: '/trade-policy', s9: '/case-study', methods: '/methods', charts: '/charts',
}
const keys = process.argv.slice(4).length ? process.argv.slice(4) : ['home', 's9', 'methods']
const VIEWPORTS = { laptop: { width: 1440, height: 900 }, phone: { width: 390, height: 844 } }
// Tables to photograph: [page key, matcher on the first header cell or chart id, file name]
const SHOTS = [
  ['home', { header: 'Index (year)' }, 'home-index-table'],
  ['home', { pageTextIndex: 1 }, 'home-glance-table'],
  ['s9', { pageTextHeader: true, last: true }, 's9-ranks-table'],
  ['s9', { chart: 's9-current-account' }, 's9-current-account-data'],
  ['methods', { manifestIndex: 0 }, 'methods-dictionary-first'],
  ['methods', { manifestCode: true }, 'methods-dictionary-code'],
]

const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const browser = await chromium.launch({ executablePath: chrome, headless: true })
const report = { label, baseUrl, when: new Date().toISOString(), pages: [] }

async function settle(page) {
  const h = await page.evaluate(() => document.documentElement.scrollHeight)
  for (let y = 0; y < h; y += 800) {
    await page.evaluate((yy) => window.scrollTo(0, yy), y)
    await page.waitForTimeout(30)
  }
  const t0 = Date.now()
  while (Date.now() - t0 < 90000) {
    const left = await page.evaluate(() => document.querySelectorAll('figure.chart[data-state="loading"]').length)
    if (left === 0) break
    await page.waitForTimeout(400)
  }
  await page.evaluate(() => window.scrollTo(0, 0))
}

/** Semicolons and em dashes in the text of <main>, with the element each one sits in. */
async function punctuation(page, visibleOnly) {
  return page.evaluate((vis) => {
    const main = document.querySelector('main')
    const hits = []
    const walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT)
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      const el = n.parentElement
      if (!el || el.closest('code, pre, math, script, style')) continue
      if (vis && (el.getClientRects().length === 0 || el.closest('details:not([open]) > :not(summary)'))) continue
      const text = n.nodeValue
      for (const m of text.matchAll(/[;—]/g)) {
        const where = el.closest('.manifest-table') ? 'data dictionary table (data/MANIFEST.csv)'
          : el.closest('.manifest-names') ? 'data dictionary group summary (data/MANIFEST.csv source names)'
          : el.closest('.manifest') ? 'data dictionary (other)'
          : 'page text (app/src)'
        hits.push({
          char: m[0] === ';' ? 'semicolon' : 'em dash',
          where,
          tag: el.tagName.toLowerCase() + (el.className ? `.${String(el.className).split(' ')[0]}` : ''),
          row: el.closest('tr')?.querySelector('th code, th')?.textContent?.trim().slice(0, 60) ?? null,
          context: text.slice(Math.max(0, m.index - 50), m.index + 40).replace(/\s+/g, ' '),
        })
      }
    }
    return hits
  }, visibleOnly)
}

async function measure(page) {
  return page.evaluate(() => {
    const main = document.querySelector('main')
    const mr = main.getBoundingClientRect()
    const visible = (el) => {
      if (!el || el.getClientRects().length === 0) return false
      const cs = getComputedStyle(el)
      return cs.visibility !== 'hidden' && Number(cs.opacity) > 0.05
    }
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
      const overflows = box.scrollWidth > box.clientWidth + 1
      const pastMain = Math.max(r.right, br.right) > mr.right + 1 && !overflows
      const hint = frame?.querySelector(':scope > .table-hint')
      const after = frame ? getComputedStyle(frame, '::after') : null
      const fade = !!after && after.content !== 'none' && Number(after.opacity) > 0.05 && after.display !== 'none'
      const bs = getComputedStyle(box)
      const scrollbarH = box.offsetHeight - box.clientHeight - parseFloat(bs.borderTopWidth) - parseFloat(bs.borderBottomWidth)
      const hintVisible = visible(hint)
      const status = !overflows && !pastMain ? 'fits'
        : overflows && hintVisible && fade ? 'scrolls, cue visible'
        : 'CUT, no visible cue'
      out.push({
        i, kind,
        id: fig ? fig.id.replace(/^chart-/, '') : null,
        firstHeader: (t.querySelector('th') || t.querySelector('td'))?.textContent.trim().slice(0, 40),
        cols: t.rows[0]?.cells.length ?? 0,
        tableW: Math.round(r.width), boxW: Math.round(box.clientWidth),
        overflowBy: Math.round(box.scrollWidth - box.clientWidth),
        overflows, pastMain, hint: hintVisible ? hint.textContent.trim() : null, fade, scrollbarH: Math.round(scrollbarH),
        status,
      })
    })
    return { tables: out, pageOverflow: document.documentElement.scrollWidth - window.innerWidth }
  })
}

async function openAll(page) {
  await page.evaluate(() => {
    document.querySelectorAll('main details.table-view, main details.manifest-group').forEach((d) => { d.open = true })
  })
  await page.waitForTimeout(600)
  await page.evaluate(() => new Promise((res) => requestAnimationFrame(() => requestAnimationFrame(res))))
}

async function shoot(page, key, vpName) {
  await page.addStyleTag({ content: '.site-header{position:static!important}' })
  for (const [pk, m, name] of SHOTS) {
    if (pk !== key) continue
    const handle = await page.evaluateHandle((mm) => {
      const tables = [...document.querySelectorAll('main table')]
      let t = null
      if (mm.header) t = tables.find((x) => x.querySelector('th')?.textContent.trim().startsWith(mm.header) && x.closest('.prose'))
      if (mm.pageTextHeader || mm.pageTextIndex !== undefined) {
        const list = tables.filter((x) => x.closest('.prose') && !x.closest('figure.chart'))
        t = mm.pageTextIndex !== undefined ? list[mm.pageTextIndex] : mm.last ? list[list.length - 1] : list[0]
      }
      if (mm.chart) t = document.querySelector(`#chart-${mm.chart} .table-view table`)
      if (mm.manifestIndex !== undefined) t = document.querySelectorAll('.manifest-group:not(.manifest-code) table')[mm.manifestIndex]
      if (mm.manifestCode) t = document.querySelector('.manifest-group.manifest-code table')
      if (!t) return null
      return t.closest('.table-frame') || t.closest('.table-scroll') || t
    }, m)
    const el = handle.asElement()
    if (!el) { console.log(`   shot ${name}: table not found`); continue }
    const file = path.join(OUT, `${label}-${vpName}-${name}.png`)
    // Long tables: keep the first 900 px so the image shows the cut or the cue.
    const box = await el.boundingBox()
    if (box && box.height > 900) {
      await el.evaluate((e) => e.scrollIntoView({ block: 'start' }))
      await page.evaluate(() => window.scrollBy(0, -60))
      const b2 = await el.boundingBox()
      await page.screenshot({ path: file, clip: { x: Math.max(0, b2.x - 8), y: Math.max(0, b2.y - 8), width: Math.min(b2.width + 16, page.viewportSize().width), height: 860 } })
    } else {
      await el.screenshot({ path: file })
    }
    console.log(`   shot ${path.basename(file)}`)
  }
}

for (const [vpName, vp] of Object.entries(VIEWPORTS)) {
  const ctx = await browser.newContext({ viewport: vp, deviceScaleFactor: 1, isMobile: vpName === 'phone', hasTouch: vpName === 'phone' })
  const page = await ctx.newPage()
  for (const key of keys) {
    const route = ALL[key]
    await page.goto(baseUrl + route, { waitUntil: 'networkidle', timeout: 120000 })
    await settle(page)
    let punct = null
    if (key === 'methods') {
      await page.waitForSelector('.manifest-group', { timeout: 30000 })
      punct = { visible: await punctuation(page, true) }
    }
    await openAll(page)
    if (key === 'methods') punct.all = await punctuation(page, false)
    const m = await measure(page)
    const bad = m.tables.filter((t) => t.status.startsWith('CUT'))
    const cue = m.tables.filter((t) => t.status.startsWith('scrolls'))
    const fit = m.tables.filter((t) => t.status === 'fits')
    console.log(`${vpName} ${key}: ${m.tables.length} tables, ${fit.length} fit, ${cue.length} scroll with a visible cue, ${bad.length} CUT with no cue | page sideways overflow ${m.pageOverflow}px`)
    for (const t of [...bad, ...cue]) {
      console.log(`   #${t.i} ${t.kind}${t.id ? ` ${t.id}` : ''} | "${t.firstHeader}" | ${t.cols} cols | table ${t.tableW}px in box ${t.boxW}px (+${t.overflowBy}) | ${t.status}${t.hint ? ` | hint "${t.hint}"` : ''}${t.fade ? ' | fade' : ''}${t.scrollbarH > 0 ? ` | scrollbar ${t.scrollbarH}px` : ''}`)
    }
    if (punct) {
      for (const which of ['visible', 'all']) {
        const list = punct[which]
        console.log(`   methods ${which} text: ${list.filter((h) => h.char === 'semicolon').length} semicolons, ${list.filter((h) => h.char === 'em dash').length} em dashes`)
        const byWhere = {}
        for (const h of list) byWhere[h.where] = (byWhere[h.where] ?? 0) + 1
        for (const [w, n] of Object.entries(byWhere)) console.log(`      ${n} in ${w}`)
      }
    }
    report.pages.push({ viewport: vpName, key, route, ...m, punctuation: punct })
    await shoot(page, key, vpName)
  }
  await ctx.close()
}
await browser.close()
const jsonFile = path.join(OUT, `overflow-${label}.json`)
fs.writeFileSync(jsonFile, `${JSON.stringify(report, null, 2)}\n`)
console.log(`wrote ${jsonFile}`)
