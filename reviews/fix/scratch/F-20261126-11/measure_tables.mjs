// F-20261126-11 scratch: measure every table chart at 1440x900 and 390x844.
//
// For each figure.chart-type-table on the section pages:
//   card width, table box width (.table-scroll clientWidth), table width, overflow in px,
//   the narrowest width the table can take (table width probed at 1px = its min-content width),
//   cells whose text spills out of the cell (scrollWidth > clientWidth), column widths,
//   the narrowest column, the tallest cell in lines, whether the hint line and right fade show.
// Optional: inject a CSS file before measuring (to try a fix without rebuilding), save
// screenshots of the three target tables.
//
// Usage (from the repo root):
//   node reviews/fix/scratch/F-20261126-11/measure_tables.mjs <baseUrl> <label> [--shots] [--css=<file>]
//        [--pages=s3,s7] [--vp=laptop,phone]
import { createRequire } from 'node:module'
import fs from 'node:fs'
import path from 'node:path'

const require = createRequire('/Users/caydenkhullar/Projects/ec391-senegal-app/app/package.json')
const { chromium } = require('playwright-core')

const OUT = '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/fix/scratch/F-20261126-11'
const args = process.argv.slice(2)
const flags = Object.fromEntries(args.filter((a) => a.startsWith('--')).map((a) => {
  const [k, v] = a.slice(2).split('=')
  return [k, v ?? true]
}))
const pos = args.filter((a) => !a.startsWith('--'))
const baseUrl = (pos[0] || 'http://127.0.0.1:4311').replace(/\/$/, '')
const label = pos[1] || 'run'
const ALL = {
  s1: '/profile', s2: '/macro', s3: '/trade', s4: '/comparative-advantage', s5: '/value-chains',
  s6: '/fdi', s7: '/trade-policy', s9: '/case-study',
}
const keys = flags.pages ? String(flags.pages).split(',') : Object.keys(ALL)
const VIEWPORTS = {
  laptop: { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 },
  phone: { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true },
  // Only with --vp=w1280 (a smaller laptop, not part of the default run).
  w1280: { viewport: { width: 1280, height: 800 }, deviceScaleFactor: 1 },
}
const vps = flags.vp ? String(flags.vp).split(',') : ['laptop', 'phone']
const TARGETS = ['s7-agreements', 's7-integration-stages', 's3-concentration-table']
const extraCss = flags.css ? fs.readFileSync(String(flags.css), 'utf8') : null

const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const browser = await chromium.launch({ executablePath: chrome, headless: true })
const report = { label, baseUrl, css: flags.css ?? null, when: new Date().toISOString(), pages: [] }

async function settle(page) {
  const t0 = Date.now()
  while (Date.now() - t0 < 120000) {
    const left = await page.evaluate(() => document.querySelectorAll('figure.chart-loading').length)
    if (left === 0) break
    await page.waitForTimeout(300)
  }
  await page.waitForTimeout(400)
  await page.evaluate(() => new Promise((res) => requestAnimationFrame(() => requestAnimationFrame(res))))
}

async function measure(page) {
  return page.evaluate(() => {
    const out = []
    for (const fig of document.querySelectorAll('figure.chart-type-table')) {
      const table = fig.querySelector('.table-scroll table')
      if (!table) continue
      const box = table.closest('.table-scroll')
      const frame = box.closest('.table-frame')
      const tw = table.getBoundingClientRect().width
      // Narrowest width the table can take: probe a 1px width and read what the browser uses.
      const prev = table.style.width
      table.style.width = '1px'
      const minContent = table.getBoundingClientRect().width
      table.style.width = prev
      const head = [...table.tHead.rows[0].cells]
      const colW = head.map((c) => Math.round(c.getBoundingClientRect().width))
      const lh = parseFloat(getComputedStyle(table).lineHeight) || 20
      // Tallest cell of each column, in lines of text.
      const lines = head.map(() => 0)
      const spills = []
      for (const row of table.rows) {
        ;[...row.cells].forEach((cell, j) => {
          const cs = getComputedStyle(cell)
          const inner = cell.clientHeight - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom)
          lines[j] = Math.max(lines[j], Math.round(inner / lh))
          if (cell.scrollWidth > cell.clientWidth + 1) spills.push(`${j}:${cell.textContent.trim().slice(0, 30)}`)
        })
      }
      let narrow = 0
      colW.forEach((w, j) => { if (w < colW[narrow]) narrow = j })
      const hint = frame?.querySelector(':scope > .table-hint')
      const after = frame ? getComputedStyle(frame, '::after') : null
      out.push({
        id: fig.id.replace(/^chart-/, ''),
        cols: head.length,
        rows: table.tBodies[0]?.rows.length ?? 0,
        cardW: Math.round(fig.getBoundingClientRect().width),
        boxW: box.clientWidth,
        tableW: Math.round(tw),
        minContentW: Math.round(minContent),
        overflow: box.scrollWidth - box.clientWidth,
        tableH: Math.round(table.getBoundingClientRect().height),
        fontPx: parseFloat(getComputedStyle(table).fontSize),
        colW,
        lines,
        narrowest: { col: narrow, w: colW[narrow], header: head[narrow].textContent.trim().slice(0, 40) },
        spills,
        hint: !!hint,
        fadeRight: after ? Number(after.opacity) : 0,
      })
    }
    return { tables: out, pageOverflow: document.documentElement.scrollWidth - window.innerWidth }
  })
}

async function shoot(page, vpName) {
  await page.addStyleTag({ content: '.site-header{position:static!important}' })
  for (const id of TARGETS) {
    const el = page.locator(`#chart-${id}`)
    if ((await el.count()) === 0) continue
    const file = path.join(OUT, `${label}-${vpName}-${id}.png`)
    await el.scrollIntoViewIfNeeded()
    await page.waitForTimeout(200)
    await el.screenshot({ path: file })
    console.log(`   shot ${path.basename(file)}`)
  }
}

for (const vpName of vps) {
  const ctx = await browser.newContext(VIEWPORTS[vpName])
  ctx.setDefaultTimeout(90000)
  ctx.setDefaultNavigationTimeout(180000)
  const page = await ctx.newPage()
  for (const key of keys) {
    await page.goto(baseUrl + ALL[key], { waitUntil: 'networkidle' })
    if (extraCss) await page.addStyleTag({ content: extraCss })
    await settle(page)
    const m = await measure(page)
    const over = m.tables.filter((t) => t.overflow > 1)
    console.log(`${vpName} ${key}: ${m.tables.length} table charts, ${over.length} wider than their box | page sideways overflow ${m.pageOverflow}px`)
    for (const t of m.tables) {
      const mark = t.overflow > 1 ? 'OVER' : 'fits'
      console.log(
        `   ${mark} ${t.id.padEnd(30)} ${String(t.cols).padStart(2)}c ${String(t.rows).padStart(2)}r | card ${t.cardW} box ${t.boxW} table ${t.tableW} min ${t.minContentW} (+${t.overflow}) h ${t.tableH} | narrowest col ${t.narrowest.col} ${t.narrowest.w}px | max lines ${Math.max(...t.lines)}${t.spills.length ? ` | SPILLS ${t.spills.length}: ${t.spills.slice(0, 3).join(' / ')}` : ''}${t.hint ? ' | hint' : ''}${t.fadeRight > 0.5 ? ' | fade' : ''}`,
      )
    }
    report.pages.push({ viewport: vpName, key, route: ALL[key], ...m })
    if (flags.shots) await shoot(page, vpName)
  }
  await ctx.close()
}
await browser.close()
const jsonFile = path.join(OUT, `measure-${label}.json`)
fs.writeFileSync(jsonFile, `${JSON.stringify(report, null, 1)}\n`)
console.log(`wrote ${path.relative('/Users/caydenkhullar/Projects/ec391-senegal-app', jsonFile)}`)
