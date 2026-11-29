// T5.3-r3 screenshots and DOM report, resumable variant of r3_shots.mjs.
// Same server, browser and DOM script as r3_shots.mjs, but:
//  - pages can be given on the command line (default: all 12, with the two
//    pages the cut-off run missed first: charts and prompt-log),
//  - the DOM report is merged into r3_dom_report.json after every page and
//    size, so a cut-off run keeps what it has done.
// Usage: node reviews/wave5/scratch/r3_shots2.mjs [page ...]
import fs from 'node:fs'
import http from 'node:http'
import path from 'node:path'
import { createRequire } from 'node:module'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const DIST = path.join(ROOT, 'app/dist')
const SCREENS = path.join(ROOT, 'reviews/wave5/screens')
const REPORT = path.join(ROOT, 'reviews/wave5/scratch/r3_dom_report.json')
const PORT = 4199
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

const require = createRequire(path.join(ROOT, 'app/package.json'))
const { chromium } = require('playwright-core')

const MIME = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css',
  '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.ico': 'image/x-icon',
  '.md': 'text/markdown; charset=utf-8', '.csv': 'text/csv; charset=utf-8', '.woff2': 'font/woff2', '.woff': 'font/woff', '.map': 'application/json',
}

const server = http.createServer((req, res) => {
  const url = decodeURIComponent((req.url || '/').split('?')[0])
  let file = path.join(DIST, url)
  if (!file.startsWith(DIST)) { res.writeHead(403); res.end(); return }
  if (!fs.existsSync(file) || fs.statSync(file).isDirectory()) {
    if (path.extname(url)) { res.writeHead(404); res.end('not found'); return }
    file = path.join(DIST, 'index.html')
  }
  res.writeHead(200, { 'Content-Type': MIME[path.extname(file)] || 'application/octet-stream' })
  fs.createReadStream(file).pipe(res)
})

const ALL_PAGES = [
  ['charts', '/charts'], ['prompt-log', '/prompt-log'],
  ['home', '/'], ['s1-profile', '/profile'], ['s2-macro', '/macro'], ['s3-trade', '/trade'],
  ['s4-ca', '/comparative-advantage'], ['s5-gvc', '/value-chains'], ['s6-fdi', '/fdi'],
  ['s7-policy', '/trade-policy'], ['s9-case', '/case-study'], ['methods', '/methods'],
]
const wanted = process.argv.slice(2)
const PAGES = wanted.length ? ALL_PAGES.filter(([n]) => wanted.includes(n)) : ALL_PAGES
const SIZES = { laptop: { width: 1440, height: 900 }, phone: { width: 390, height: 844 } }

const DOM_SCRIPT = () => {
  const q = (sel, root = document) => Array.from(root.querySelectorAll(sel))
  const text = (el) => (el ? el.textContent.trim() : null)
  const charts = q('figure.chart').map((f) => {
    const axisX = q('.g-xtitle text, .xtitle', f).map((t) => t.textContent.trim()).filter(Boolean)
    const axisY = q('.g-ytitle text, .ytitle', f).map((t) => t.textContent.trim()).filter(Boolean)
    const isTable = f.classList.contains('chart-type-table')
    return {
      id: f.id.replace(/^chart-/, ''),
      type: Array.from(f.classList).find((c) => c.startsWith('chart-type-'))?.replace('chart-type-', ''),
      state: f.getAttribute('data-state'),
      title: text(f.querySelector('.chart-title')),
      hasTakeaway: !!f.querySelector('.chart-takeaway'),
      takeawayLen: (text(f.querySelector('.chart-takeaway')) || '').length,
      hasRankLine: !!f.querySelector('.chart-rank'),
      rankLine: text(f.querySelector('.chart-rank')),
      hasUnits: !!f.querySelector('.chart-units'),
      hasNote: !!f.querySelector('.chart-note'),
      noteLen: (text(f.querySelector('.chart-note')) || '').length,
      sources: q('.chart-source a', f).map((a) => a.href),
      pending: text(f.querySelector('.chart-pending')),
      isTable,
      axisX, axisY,
      plotCount: q('.js-plotly-plot', f).length,
      height: Math.round(f.getBoundingClientRect().height),
      errorText: text(f.querySelector('.chart-error, [class*="error"]')),
    }
  })
  const body = document.body.innerText
  return {
    url: location.pathname,
    title: document.title,
    h1: q('h1').map(text),
    h2: q('h2').map(text),
    h3count: q('h3').length,
    fromClass: q('.from-class').map((a) => ({ title: text(a.querySelector('.from-class-title')), items: q('li', a).length, isEmpty: a.classList.contains('is-empty') })),
    chartCount: charts.length,
    ready: charts.filter((c) => c.state === 'ready').length,
    errors: charts.filter((c) => c.state === 'error' || c.errorText).map((c) => ({ id: c.id, err: c.errorText })),
    noAxisX: charts.filter((c) => !c.isTable && c.state === 'ready' && c.axisX.length === 0).map((c) => c.id),
    noAxisY: charts.filter((c) => !c.isTable && c.state === 'ready' && c.axisY.length === 0).map((c) => c.id),
    noRankLine: charts.filter((c) => !c.hasRankLine).map((c) => c.id),
    pendingBoxes: charts.filter((c) => c.pending).map((c) => ({ id: c.id, pending: c.pending })),
    internalIds: (body.match(/\b(G1\.\d+|T\d\.\d+|F-2026\d*-?\d*)\b/g) || []).slice(0, 30),
    emDashes: (body.match(/[—–]/g) || []).length,
    semicolons: (body.match(/;/g) || []).length,
    pendingClearanceMentions: (body.match(/pending clearance/gi) || []).length,
    bodyLength: body.length,
    docHeight: document.documentElement.scrollHeight,
    charts,
  }
}

function loadReport() {
  try { return JSON.parse(fs.readFileSync(REPORT, 'utf8')) } catch { return {} }
}
function saveReport(name, sizeName, dom) {
  const rep = loadReport()
  rep[name] = rep[name] || {}
  rep[name][sizeName] = dom
  fs.writeFileSync(REPORT, JSON.stringify(rep, null, 1))
}

async function main() {
  fs.mkdirSync(SCREENS, { recursive: true })
  await new Promise((r) => server.listen(PORT, '127.0.0.1', r))
  console.log(`serving ${DIST} on http://127.0.0.1:${PORT}; pages: ${PAGES.map(([n]) => n).join(', ')}`)
  const browser = await chromium.launch({ executablePath: CHROME, headless: true })
  try {
    for (const [name, route] of PAGES) {
      for (const [sizeName, viewport] of Object.entries(SIZES)) {
        const ctx = await browser.newContext({ viewport, deviceScaleFactor: 1, isMobile: sizeName === 'phone', hasTouch: sizeName === 'phone' })
        const page = await ctx.newPage()
        const consoleErrors = []
        page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') consoleErrors.push(`${m.type()}: ${m.text().slice(0, 200)}`) })
        page.on('pageerror', (e) => consoleErrors.push(`pageerror: ${String(e).slice(0, 200)}`))
        await page.goto(`http://127.0.0.1:${PORT}${route}`, { waitUntil: 'networkidle', timeout: 60000 })
        const h = await page.evaluate(() => document.documentElement.scrollHeight)
        for (let y = 0; y < h; y += viewport.height) { await page.evaluate((yy) => window.scrollTo(0, yy), y); await page.waitForTimeout(150) }
        await page.evaluate(() => window.scrollTo(0, 0))
        try {
          await page.waitForFunction(() => {
            const figs = Array.from(document.querySelectorAll('figure.chart'))
            return figs.length > 0 && figs.every((f) => f.getAttribute('data-state') !== 'loading')
          }, null, { timeout: 90000 })
        } catch { consoleErrors.push('timeout: some charts still loading after 90s (or page has no figure.chart)') }
        await page.waitForTimeout(1500)
        const dom = await page.evaluate(DOM_SCRIPT)
        dom.consoleErrors = consoleErrors.slice(0, 40)
        const base = path.join(SCREENS, `r3_${name}_${sizeName}`)
        await page.screenshot({ path: `${base}_top.png`, fullPage: false })
        try { await page.screenshot({ path: `${base}_full.png`, fullPage: true }) } catch (e) { dom.fullPageError = String(e).slice(0, 200) }
        const fc = page.locator('.from-class').first()
        if (await fc.count()) { try { await fc.scrollIntoViewIfNeeded(); await fc.screenshot({ path: `${base}_fromclass.png` }) } catch {} }
        const figs = page.locator('figure.chart')
        const n = await figs.count()
        for (let i = 0; i < Math.min(2, n); i++) {
          try { await figs.nth(i).scrollIntoViewIfNeeded(); await page.waitForTimeout(400); await figs.nth(i).screenshot({ path: `${base}_chart${i + 1}.png` }) } catch (e) { dom[`chart${i + 1}ShotError`] = String(e).slice(0, 200) }
        }
        if (sizeName === 'laptop') {
          const tbl = page.locator('figure.chart-type-table').first()
          if (await tbl.count()) { try { await tbl.scrollIntoViewIfNeeded(); await tbl.screenshot({ path: `${base}_table1.png` }) } catch {} }
          await page.evaluate((hh) => window.scrollTo(0, Math.floor(hh / 2)), h)
          await page.waitForTimeout(600)
          await page.screenshot({ path: `${base}_mid.png`, fullPage: false })
        }
        saveReport(name, sizeName, dom)
        console.log(`${name} ${sizeName}: charts=${dom.chartCount} ready=${dom.ready} errors=${dom.errors.length} fromClass=${dom.fromClass.length} height=${dom.docHeight} (saved)`)
        await ctx.close()
      }
    }
  } finally {
    await browser.close()
    server.close()
  }
  console.log(`done; report at ${REPORT}`)
}

main().catch((e) => { console.error(e); server.close(); process.exit(1) })
