// D-BUILD copy of the D-AUDIT height script (reviews/design/scratch/shoot_audit.mjs).
// Same measurements and screenshots, but the dist folder and the output folder
// are arguments, so the audit's own shots and measure.json are never overwritten.
// Serves the given dist read-only on 127.0.0.1.
//
// Usage: node reviews/design/scratch/D-BUILD/heights.mjs --dist=<path to dist> --out=<label> [name ...] [--force] [--no-full]
//   names: home s1 s2 s3 s4 s5 s6 s7 s9 answers methods prompt-log charts 404 (gravity is shot during s3)
//   --no-full skips the full-page screenshots (heights are still measured).
// Writes, under reviews/design/scratch/D-BUILD/<label>/:
//   shots/<name>-1440.png and <name>-390.png (full page, unless --no-full)
//   shots/detail/<name>-<w>-top.png, -mid.png and -card1.png
//   measure.json, merged after every page and size
import fs from 'node:fs'
import http from 'node:http'
import path from 'node:path'
import { createRequire } from 'node:module'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const argOf = (name, dflt) => {
  const a = process.argv.find((x) => x.startsWith(`--${name}=`))
  return a ? a.slice(name.length + 3) : dflt
}
const DIST = path.resolve(argOf('dist', path.join(ROOT, '.worktrees/design/app/dist')))
const OUT = path.join(ROOT, 'reviews/design/scratch/D-BUILD', argOf('out', 'after'))
const SHOTS = path.join(OUT, 'shots')
const DETAIL = path.join(SHOTS, 'detail')
const REPORT = path.join(OUT, 'measure.json')
const NO_FULL = process.argv.includes('--no-full')
let PORT = Number(argOf('port', '4491'))
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

const require = createRequire(path.join(ROOT, '.worktrees/design/app/package.json'))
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

const ALL = [
  ['home', '/'], ['s1', '/profile'], ['s2', '/macro'], ['s3', '/trade'], ['s4', '/comparative-advantage'],
  ['s5', '/value-chains'], ['s6', '/fdi'], ['s7', '/trade-policy'], ['s9', '/case-study'],
  ['answers', '/answers'], ['methods', '/methods'], ['prompt-log', '/prompt-log'], ['charts', '/charts'], ['404', '/no-such-page'],
]
const args = process.argv.slice(2)
const force = args.includes('--force')
const wanted = args.filter((a) => !a.startsWith('--'))
const PAGES = wanted.length ? ALL.filter(([n]) => wanted.includes(n)) : ALL
const SIZES = [
  ['1440', { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 }],
  ['390', { viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true }],
]

// Reads width and height from a PNG header (bytes 16 to 24 of the IHDR chunk).
function pngSize(file) {
  try {
    const fd = fs.openSync(file, 'r')
    const b = Buffer.alloc(24)
    fs.readSync(fd, b, 0, 24, 0)
    fs.closeSync(fd)
    return { w: b.readUInt32BE(16), h: b.readUInt32BE(20), bytes: fs.statSync(file).size }
  } catch { return null }
}

// Everything measured inside the page. Heights in CSS px.
const MEASURE = () => {
  const q = (sel, root = document) => Array.from(root.querySelectorAll(sel))
  const h = (el) => (el ? Math.round(el.getBoundingClientRect().height) : 0)
  const sum = (arr) => arr.reduce((a, b) => a + b, 0)
  const words = (s) => ((s || '').trim().match(/\S+/g) || []).length
  const docTop = (el) => el.getBoundingClientRect().top + window.scrollY
  const visible = (el) => !!el && el.getClientRects().length > 0 && getComputedStyle(el).visibility !== 'hidden'
  const main = document.querySelector('main')
  const article = document.querySelector('main article.page') || main

  // Chart cards, part by part.
  const charts = q('figure.chart').map((f) => {
    const part = (sel) => sum(q(sel, f).filter(visible).map(h))
    const foot = f.querySelector('.chart-foot')
    const inFoot = (sel) => (foot ? sum(q(sel, foot).filter(visible).map(h)) : 0)
    const tableFrame = q(':scope > .table-frame, :scope > .table-scroll', f)
    return {
      id: f.id.replace(/^chart-/, ''),
      type: (Array.from(f.classList).find((c) => c.startsWith('chart-type-')) || '').replace('chart-type-', ''),
      state: f.getAttribute('data-state'),
      top: Math.round(docTop(f)),
      height: h(f),
      head: part(':scope > .chart-head'),
      switcher: part(':scope > .peer-switcher'),
      slider: part(':scope > .year-slider'),
      legend: part(':scope > .chart-legend'),
      plot: part(':scope > .chart-plot-wrap') + sum(tableFrame.map(h)),
      key: part(':scope > .chart-key'),
      takeaway: part(':scope > .chart-takeaway'),
      rank: part(':scope > .chart-rank'),
      units: inFoot('.chart-units'),
      note: inFoot('.chart-note'),
      pending: inFoot('.chart-pending'),
      sources: inFoot('.chart-sources'),
      tableView: inFoot('.table-view'),
      meta: inFoot('.chart-meta'),
      noteChars: (f.querySelector('.chart-note')?.textContent || '').length,
      takeawayChars: (f.querySelector('.chart-takeaway')?.textContent || '').length,
      sourceCount: q('.chart-source', f).length,
      placedInText: !f.closest('.chart-list'),
      isError: f.classList.contains('chart-has-error') || !!f.querySelector('.chart-error'),
    }
  })

  // Page text.
  const prose = q('.prose', article).filter((p) => !p.closest('figure.chart'))
  const paras = q('.prose p', article).filter((p) => !p.closest('figure.chart') && !p.closest('.text-box'))
  const paraWords = paras.map((p) => words(p.textContent))
  const proseTables = q('.prose table', article)

  // Sections: every h2 of the page (not the From class or text box titles).
  const h2s = q('h2', article).filter((x) => !x.classList.contains('from-class-title') && !x.classList.contains('text-box-title'))
  const artTop = docTop(article)
  const artBottom = artTop + article.getBoundingClientRect().height
  const sections = h2s.map((x, i) => {
    const top = docTop(x)
    const end = i + 1 < h2s.length ? docTop(h2s[i + 1]) : artBottom
    const inRange = (el) => { const t = docTop(el); return t >= top && t < end }
    return {
      text: x.textContent.trim().slice(0, 90),
      id: x.id || null,
      top: Math.round(top),
      height: Math.round(end - top),
      charts: charts.filter((c) => c.top >= top && c.top < end).length,
      words: sum(paras.filter(inRange).map((p) => words(p.textContent))),
    }
  })

  // Tap targets: controls and standalone links (inline links inside running text are exempt in WCAG 2.5.8).
  const ctrlSel = 'header a, header button, nav a, main a, main button, main summary, main input, main select, main label.chip'
  const ctrls = q(ctrlSel).filter(visible)
  const small = {}
  let n24 = 0
  let n44 = 0
  let counted = 0
  for (const el of ctrls) {
    const cs = getComputedStyle(el)
    const r = el.getBoundingClientRect()
    if (r.width === 0 || r.height === 0) continue
    const inline = el.tagName === 'A' && cs.display === 'inline' && !!el.closest('p, li, td, th, figcaption, dd')
    if (inline) continue
    counted++
    const under24 = r.height < 24 || r.width < 24
    const under44 = r.height < 44
    if (under24) n24++
    if (under44) n44++
    if (under24 || under44) {
      const parent = el.parentElement?.className?.toString().split(' ')[0] || el.parentElement?.tagName.toLowerCase()
      const kind = `${el.tagName.toLowerCase()}${el.className ? '.' + el.className.toString().split(' ')[0] : ''} in ${parent}`
      const s = small[kind] || (small[kind] = { kind, count: 0, under24: 0, minH: 999, maxH: 0, example: el.textContent.trim().slice(0, 40) })
      s.count++
      if (under24) s.under24++
      s.minH = Math.min(s.minH, Math.round(r.height))
      s.maxH = Math.max(s.maxH, Math.round(r.height))
    }
  }

  // Smallest text sizes in HTML (not the plots) and in the plot SVGs.
  const sizeChars = {}
  const walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT)
  while (walker.nextNode()) {
    const t = walker.currentNode
    const txt = t.textContent.trim()
    if (!txt) continue
    const el = t.parentElement
    if (!el || el.closest('svg') || !visible(el)) continue
    const px = Math.round(parseFloat(getComputedStyle(el).fontSize))
    sizeChars[px] = (sizeChars[px] || 0) + txt.length
  }
  const svgSizes = {}
  for (const t of q('main svg text')) {
    if (!t.textContent.trim()) continue
    const px = Math.round(parseFloat(getComputedStyle(t).fontSize) || parseFloat(t.getAttribute('font-size') || '0'))
    svgSizes[px] = (svgSizes[px] || 0) + 1
  }

  const body = document.body.innerText
  const firstH2 = h2s[0]
  const pageEl = document.querySelector('main article.page')
  const proseEl = q('.prose p', article)[0]
  return {
    url: location.pathname,
    title: document.title,
    h1: q('h1').map((x) => x.textContent.trim()),
    docHeight: document.documentElement.scrollHeight,
    viewport: { w: window.innerWidth, h: window.innerHeight },
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
    headerH: h(document.querySelector('.site-header')),
    pageBox: pageEl ? { left: Math.round(pageEl.getBoundingClientRect().left), width: Math.round(pageEl.getBoundingClientRect().width) } : null,
    proseWidth: proseEl ? Math.round(proseEl.getBoundingClientRect().width) : null,
    introHeight: firstH2 ? Math.round(docTop(firstH2) - artTop) : null,
    tocItems: q('.page-toc li').length,
    tocH: h(document.querySelector('.page-toc')),
    fromClass: q('.from-class').map((x) => ({ h: h(x), items: q('li', x).length })),
    textBoxes: q('.text-box').length,
    h2: sections,
    h3count: q('h3', article).filter((x) => !x.classList.contains('chart-title')).length,
    chartCount: charts.length,
    chartsReady: charts.filter((c) => c.state === 'ready').length,
    chartErrors: charts.filter((c) => c.isError || c.state === 'error').map((c) => c.id),
    chartTypes: charts.reduce((acc, c) => { acc[c.type] = (acc[c.type] || 0) + 1; return acc }, {}),
    chartsTotalH: sum(charts.map((c) => c.height)),
    parts: ['head', 'switcher', 'slider', 'legend', 'plot', 'key', 'takeaway', 'rank', 'units', 'note', 'pending', 'sources', 'tableView', 'meta']
      .reduce((acc, k) => { acc[k] = sum(charts.map((c) => c[k])); return acc }, {}),
    noteChars: { total: sum(charts.map((c) => c.noteChars)), max: Math.max(0, ...charts.map((c) => c.noteChars)), over400: charts.filter((c) => c.noteChars > 400).length },
    sourcesTotal: sum(charts.map((c) => c.sourceCount)),
    proseBlocks: prose.length,
    proseH: sum(prose.map(h)),
    proseWords: sum(prose.map((p) => words(p.innerText))),
    paragraphs: paras.length,
    paraWordsMax: Math.max(0, ...paraWords),
    paraOver100: paraWords.filter((w) => w > 100).length,
    proseTables: proseTables.length,
    pendingLines: q('.chart-pending').length,
    pendingMentions: (body.match(/pending clearance/gi) || []).length,
    emDashes: (body.match(/[—–]/g) || []).length,
    semicolons: (body.match(/;/g) || []).length,
    tap: { counted, under24: n24, under44: n44, kinds: Object.values(small).sort((a, b) => b.count - a.count).slice(0, 25) },
    textSizes: sizeChars,
    svgTextSizes: svgSizes,
    charts,
  }
}

function loadReport() {
  try { return JSON.parse(fs.readFileSync(REPORT, 'utf8')) } catch { return {} }
}
function saveReport(name, size, data) {
  const rep = loadReport()
  rep[name] = rep[name] || {}
  rep[name][size] = data
  fs.writeFileSync(REPORT, JSON.stringify(rep, null, 1))
}

async function waitCharts(page, ms) {
  const t0 = Date.now()
  while (Date.now() - t0 < ms) {
    const left = await page.evaluate(() =>
      document.querySelectorAll('figure.chart[data-state="loading"], figure.chart-loading, .chart-plot[data-plot-state="loading"]').length)
    if (left === 0) return Date.now() - t0
    await page.waitForTimeout(250)
  }
  return -1
}

async function main() {
  fs.mkdirSync(DETAIL, { recursive: true })
  // Attempt 1 may have left a server on 4291. Try the next ports if it is busy.
  for (let tries = 0; ; tries++) {
    try {
      await new Promise((resolve, reject) => {
        const onErr = (e) => { server.off('listening', onOk); reject(e) }
        const onOk = () => { server.off('error', onErr); resolve() }
        server.once('error', onErr)
        server.once('listening', onOk)
        server.listen(PORT, '127.0.0.1')
      })
      break
    } catch (e) {
      if (e.code !== 'EADDRINUSE' || tries > 10) throw e
      console.log(`port ${PORT} busy, trying ${PORT + 1}`)
      PORT += 1
    }
  }
  console.log(`serving ${DIST} on http://127.0.0.1:${PORT}; pages: ${PAGES.map(([n]) => n).join(', ')}`)
  const browser = await chromium.launch({ executablePath: CHROME, headless: true })
  try {
    for (const [name, route] of PAGES) {
      for (const [size, opts] of SIZES) {
        const full = path.join(SHOTS, `${name}-${size}.png`)
        if (!force && loadReport()[name]?.[size] && (NO_FULL || fs.existsSync(full))) { console.log(`skip ${name} ${size} (done)`); continue }
        const ctx = await browser.newContext(opts)
        ctx.setDefaultTimeout(90000)
        ctx.setDefaultNavigationTimeout(180000)
        const page = await ctx.newPage()
        const consoleMsgs = []
        page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') consoleMsgs.push(`${m.type()}: ${m.text().slice(0, 160)}`) })
        page.on('pageerror', (e) => consoleMsgs.push(`pageerror: ${String(e).slice(0, 160)}`))
        const t0 = Date.now()
        await page.goto(`http://127.0.0.1:${PORT}${route}`, { waitUntil: 'networkidle' })
        const navMs = Date.now() - t0
        const readyMs = await waitCharts(page, 120000)
        const totalReadyMs = readyMs < 0 ? -1 : Date.now() - t0
        if (name === 'methods') { try { await page.waitForSelector('.manifest-group', { timeout: 30000 }) } catch {} }
        // Scroll through once, so anything that waits for the screen has drawn, then back to the top.
        const h0 = await page.evaluate(() => document.documentElement.scrollHeight)
        for (let y = 0; y < h0; y += opts.viewport.height) { await page.evaluate((yy) => window.scrollTo(0, yy), y); await page.waitForTimeout(40) }
        await page.evaluate(() => window.scrollTo(0, 0))
        await waitCharts(page, 60000)
        await page.waitForTimeout(1200)
        const m = await page.evaluate(MEASURE)
        m.navMs = navMs
        m.chartsReadyMs = totalReadyMs
        m.console = consoleMsgs.slice(0, 30)

        await page.screenshot({ path: path.join(DETAIL, `${name}-${size}-top.png`), fullPage: false })
        await page.evaluate((hh) => window.scrollTo(0, Math.floor(hh / 2)), m.docHeight)
        await page.waitForTimeout(500)
        await page.screenshot({ path: path.join(DETAIL, `${name}-${size}-mid.png`), fullPage: false })
        await page.evaluate(() => window.scrollTo(0, 0))
        await page.waitForTimeout(300)
        const card = page.locator('figure.chart').first()
        if (await card.count()) {
          try { await card.scrollIntoViewIfNeeded(); await page.waitForTimeout(300); await card.screenshot({ path: path.join(DETAIL, `${name}-${size}-card1.png`) }) } catch (e) { m.card1Error = String(e).slice(0, 160) }
        }
        await page.evaluate(() => window.scrollTo(0, 0))
        await page.waitForTimeout(300)
        if (!NO_FULL) {
          try {
            await page.screenshot({ path: full, fullPage: true })
            m.fullShot = pngSize(full)
          } catch (e) { m.fullShotError = String(e).slice(0, 200) }
        }

        if (name === 's3') {
          const grav = page.locator('section#gravity')
          if (await grav.count()) {
            const gfile = path.join(SHOTS, `gravity-${size}.png`)
            if (!NO_FULL) {
              try {
                await grav.screenshot({ path: gfile })
                m.gravityShot = pngSize(gfile)
              } catch (e) { m.gravityShotError = String(e).slice(0, 200) }
            }
            m.gravityBlock = await page.evaluate(() => {
              const g = document.querySelector('section#gravity')
              const r = g.getBoundingClientRect()
              return { top: Math.round(r.top + window.scrollY), height: Math.round(r.height), charts: g.querySelectorAll('figure.chart').length }
            })
          }
        }
        saveReport(name, size, m)
        console.log(`${name} ${size}: height=${m.docHeight} charts=${m.chartCount} ready=${m.chartsReady} errors=${m.chartErrors.length} overflowX=${m.overflowX} readyMs=${m.chartsReadyMs} full=${NO_FULL ? 'skipped' : m.fullShot ? m.fullShot.w + 'x' + m.fullShot.h : 'FAILED ' + (m.fullShotError || '')} console=${m.console.length}`)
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
