// D-AUDIT second pass: chart-id links in text, where "pending clearance" sits,
// which elements use 11 px text, table chart heights, and the first screen of each page.
// Serves app/dist read-only on 127.0.0.1 (no npm command, no tracked file is touched).
// Usage (from anywhere): node reviews/design/scratch/measure2.mjs
// Writes reviews/design/scratch/measure2.json
import fs from 'node:fs'
import http from 'node:http'
import path from 'node:path'
import { createRequire } from 'node:module'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const DIST = path.join(ROOT, 'app/dist')
const REPORT = path.join(ROOT, 'reviews/design/scratch/measure2.json')
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
let PORT = 4301

const require = createRequire(path.join(ROOT, 'app/package.json'))
const { chromium } = require('playwright-core')

const MIME = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.ico': 'image/x-icon', '.md': 'text/markdown; charset=utf-8',
  '.csv': 'text/csv; charset=utf-8', '.woff2': 'font/woff2', '.woff': 'font/woff', '.map': 'application/json',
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

const PAGES = [
  ['home', '/'], ['s1', '/profile'], ['s2', '/macro'], ['s3', '/trade'], ['s4', '/comparative-advantage'],
  ['s5', '/value-chains'], ['s6', '/fdi'], ['s7', '/trade-policy'], ['s9', '/case-study'], ['methods', '/methods'],
  ['prompt-log', '/prompt-log'], ['charts', '/charts'],
]
const SIZES = [
  ['1440', { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 }],
  ['390', { viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true }],
]

const MEASURE = () => {
  const q = (sel, root = document) => Array.from(root.querySelectorAll(sel))
  const docTop = (el) => el.getBoundingClientRect().top + window.scrollY
  const visible = (el) => !!el && el.getClientRects().length > 0
  const article = document.querySelector('main article.page') || document.querySelector('main')

  // Chart ids cited in running text (not inside chart cards).
  const refs = q('.prose a.chart-ref', article).filter((a) => !a.closest('figure.chart'))
  const refChars = refs.reduce((s, a) => s + a.textContent.length, 0)
  const refsInCards = q('figure.chart a.chart-ref').length
  // Paragraph with the most refs.
  let maxRefs = 0
  let maxRefsText = ''
  for (const p of q('.prose p, .prose li, .prose td', article)) {
    if (p.closest('figure.chart')) continue
    const n = p.querySelectorAll('a.chart-ref').length
    if (n > maxRefs) { maxRefs = n; maxRefsText = p.textContent.slice(0, 90) }
  }
  const proseChars = q('.prose', article).filter((p) => !p.closest('figure.chart')).reduce((s, p) => s + p.textContent.length, 0)

  // "pending clearance": where it is written.
  const re = /pending clearance/gi
  const countIn = (els) => els.reduce((s, e) => s + ((e.textContent.match(re) || []).length), 0)
  const pending = {
    prose: countIn(q('.prose', article).filter((p) => !p.closest('figure.chart'))),
    chartNote: countIn(q('.chart-note')),
    chartPendingLine: countIn(q('.chart-pending')),
    chartTakeaway: countIn(q('.chart-takeaway')),
    tableCells: countIn(q('figure.chart .table-scroll td, figure.chart .table-scroll th').filter((c) => !c.closest('.table-view'))),
    tableView: countIn(q('figure.chart .table-view')),
    other: 0,
  }
  const bodyCount = (document.body.innerText.match(re) || []).length
  pending.total = bodyCount

  // 11 and 12 px text: which elements.
  const small = {}
  const walker = document.createTreeWalker(document.querySelector('main'), NodeFilter.SHOW_TEXT)
  while (walker.nextNode()) {
    const t = walker.currentNode
    const txt = t.textContent.trim()
    if (!txt) continue
    const el = t.parentElement
    if (!el || el.closest('svg') || !visible(el)) continue
    const px = Math.round(parseFloat(getComputedStyle(el).fontSize))
    if (px > 12) continue
    const key = `${px}px ${el.tagName.toLowerCase()}.${(el.className || '').toString().split(' ')[0]} in ${(el.parentElement?.className || el.parentElement?.tagName || '').toString().split(' ')[0]}`
    small[key] = (small[key] || 0) + txt.length
  }

  // Table charts: height of the table body, rows, columns.
  const tables = q('figure.chart-type-table').map((f) => {
    const frame = f.querySelector(':scope > .table-frame') || f.querySelector('.table-frame')
    const rows = frame ? frame.querySelectorAll('tbody tr').length : 0
    const cols = frame ? (frame.querySelector('thead tr')?.children.length || 0) : 0
    return {
      id: f.id.replace(/^chart-/, ''),
      card: Math.round(f.getBoundingClientRect().height),
      table: frame ? Math.round(frame.getBoundingClientRect().height) : 0,
      rows,
      cols,
      scrollsX: frame ? (frame.querySelector('.table-scroll')?.scrollWidth || 0) > (frame.querySelector('.table-scroll')?.clientWidth || 0) + 1 : false,
      hint: !!f.querySelector('.table-hint'),
    }
  })

  // Prose tables (in page text).
  const proseTables = q('.prose table', article).map((t) => ({ rows: t.querySelectorAll('tbody tr').length, h: Math.round(t.getBoundingClientRect().height) }))

  // First screen: what is in it.
  const vh = window.innerHeight
  const firstChart = q('figure.chart')[0]
  const firstH2 = q('h2', article).find((h) => !h.classList.contains('from-class-title'))
  const firstTakeaway = q('.chart-takeaway')[0]

  // Long paragraphs: their first words (for the audit examples).
  const longParas = q('.prose p', article)
    .filter((p) => !p.closest('figure.chart'))
    .map((p) => ({ words: (p.textContent.match(/\S+/g) || []).length, start: p.textContent.slice(0, 70), top: Math.round(docTop(p)) }))
    .filter((p) => p.words > 150)

  // Headings that start with a question number (for a rubric map).
  const qHeads = q('h2', article).map((h) => h.textContent.trim()).filter((t) => /^\d+\.\d+\s/.test(t))

  // "Answers question" lines on chart cards.
  const answers = {}
  for (const m of q('.chart-meta')) {
    const mm = m.textContent.match(/Answers questions? ([\d., and]+)\./)
    if (!mm) continue
    for (const k of mm[1].match(/\d+\.\d+/g) || []) answers[k] = (answers[k] || 0) + 1
  }

  return {
    url: location.pathname,
    refs: refs.length, refChars, refsInCards, maxRefs, maxRefsText, proseChars,
    pending,
    small,
    tables,
    proseTables,
    firstScreen: {
      firstChartTop: firstChart ? Math.round(docTop(firstChart)) : null,
      firstH2Top: firstH2 ? Math.round(docTop(firstH2)) : null,
      firstTakeawayTop: firstTakeaway ? Math.round(docTop(firstTakeaway)) : null,
      vh,
    },
    longParas,
    qHeads,
    answers,
  }
}

async function main() {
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
      PORT += 1
    }
  }
  console.log(`serving on ${PORT}`)
  const browser = await chromium.launch({ executablePath: CHROME, headless: true })
  const out = {}
  try {
    for (const [name, route] of PAGES) {
      out[name] = {}
      for (const [size, opts] of SIZES) {
        const ctx = await browser.newContext(opts)
        ctx.setDefaultTimeout(90000)
        const page = await ctx.newPage()
        await page.goto(`http://127.0.0.1:${PORT}${route}`, { waitUntil: 'networkidle', timeout: 180000 })
        const t0 = Date.now()
        while (Date.now() - t0 < 120000) {
          const left = await page.evaluate(() => document.querySelectorAll('figure.chart[data-state="loading"], figure.chart-loading').length)
          if (left === 0) break
          await page.waitForTimeout(250)
        }
        await page.waitForTimeout(800)
        const m = await page.evaluate(MEASURE)
        out[name][size] = m
        fs.writeFileSync(REPORT, JSON.stringify(out, null, 1))
        console.log(`${name} ${size}: refs ${m.refs} (${m.refChars} chars of ${m.proseChars}), max ${m.maxRefs} in one paragraph, pending ${JSON.stringify(m.pending)}, tables ${m.tables.length}, firstH2 ${m.firstScreen.firstH2Top}, firstChart ${m.firstScreen.firstChartTop}, firstTakeaway ${m.firstScreen.firstTakeawayTop}`)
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
