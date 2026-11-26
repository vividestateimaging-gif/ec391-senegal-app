// F-20261125-9 scratch: semicolons and em dashes in the built Methods page, on load and with every group open.
// The counting rule is copied from reviews/fix/scratch/table_overflow_cue.mjs (punctuation()): text nodes inside
// <main>, skipping code, pre, math, script and style. "On load" also skips hidden elements and the content of closed
// <details>. Code elements are counted apart, for information.
// Differences from that script: it serves app/dist itself on a free local port (same rewrites as app/vercel.json) and
// stops the server and browser at the end, so no preview server is left running. It also checks that the new
// manifest wording is on the page and counts the dictionary rows shown.
// Usage: node reviews/fix/scratch/F-20261125-9/methods_punct.mjs <label>
import { createRequire } from 'node:module'
import fs from 'node:fs'
import http from 'node:http'
import path from 'node:path'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const DIST = path.join(ROOT, 'app', 'dist')
const OUT = path.join(ROOT, 'reviews', 'fix', 'scratch', 'F-20261125-9')
const label = process.argv[2] || 'run'
const require = createRequire(path.join(ROOT, 'app', 'package.json'))
const { chromium } = require('playwright-core')
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const VIEWPORTS = { laptop: { width: 1440, height: 900 }, phone: { width: 390, height: 844 } }
const NEW_TEXT = [
  'US government, official, not on approved list',
  'Journal officiel du Senegal (via FAOLEX) and AfCFTA Council of Ministers',
  'Low-Income Countries: The Role of Structural Transformation',
  'application/vnd.sdmx.data+csv with version=2.0.0 (SDMX-CSV 2.0.0)',
  'All economies and aggregates. WDI last updated',
  'Full RTA list export with sheets AllRTAs and RTA Changes',
]
const TYPES = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8', '.csv': 'text/csv; charset=utf-8', '.md': 'text/markdown; charset=utf-8',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.ico': 'image/x-icon', '.woff2': 'font/woff2', '.txt': 'text/plain',
}

const server = http.createServer((req, res) => {
  const url = new URL(req.url, 'http://localhost')
  const rel = decodeURIComponent(url.pathname)
  const file = path.normalize(path.join(DIST, rel))
  if (!file.startsWith(DIST)) { res.writeHead(403).end(); return }
  if (fs.existsSync(file) && fs.statSync(file).isFile()) {
    res.writeHead(200, { 'content-type': TYPES[path.extname(file)] ?? 'application/octet-stream' })
    fs.createReadStream(file).pipe(res)
    return
  }
  if (/^\/(data|assets)\//.test(rel)) { res.writeHead(404).end(); return }
  res.writeHead(200, { 'content-type': TYPES['.html'] })
  fs.createReadStream(path.join(DIST, 'index.html')).pipe(res)
})
await new Promise((ok) => server.listen(0, '127.0.0.1', ok))
const base = `http://127.0.0.1:${server.address().port}`

/** Same rule as punctuation() in table_overflow_cue.mjs, plus a separate count inside code elements. */
async function punctuation(page, visibleOnly) {
  return page.evaluate((vis) => {
    const main = document.querySelector('main')
    const hits = []
    const inCode = { semicolon: 0, 'em dash': 0 }
    const walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT)
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      const el = n.parentElement
      if (!el) continue
      if (vis && (el.getClientRects().length === 0 || el.closest('details:not([open]) > :not(summary)'))) continue
      const text = n.nodeValue
      const code = !!el.closest('code, pre, math, script, style')
      for (const m of text.matchAll(/[;—]/g)) {
        const char = m[0] === ';' ? 'semicolon' : 'em dash'
        if (code) { inCode[char] += 1; continue }
        const where = el.closest('.manifest-table') ? 'data dictionary table (data/MANIFEST.csv)'
          : el.closest('.manifest-names') ? 'data dictionary group summary (data/MANIFEST.csv source names)'
          : el.closest('.manifest') ? 'data dictionary (other)'
          : 'page text (app/src)'
        hits.push({
          char, where,
          tag: el.tagName.toLowerCase() + (el.className ? `.${String(el.className).split(' ')[0]}` : ''),
          row: el.closest('tr')?.querySelector('th code, th')?.textContent?.trim().slice(0, 60) ?? null,
          context: text.slice(Math.max(0, m.index - 50), m.index + 40).replace(/\s+/g, ' '),
        })
      }
    }
    return { hits, inCode }
  }, visibleOnly)
}

const report = { label, base, when: new Date().toISOString(), viewports: [] }
let browser
try {
  browser = await chromium.launch({ executablePath: chrome, headless: true })
  for (const [vpName, vp] of Object.entries(VIEWPORTS)) {
    const ctx = await browser.newContext({ viewport: vp, deviceScaleFactor: 1, isMobile: vpName === 'phone', hasTouch: vpName === 'phone' })
    const page = await ctx.newPage()
    const errors = []
    page.on('pageerror', (e) => errors.push(String(e)))
    await page.goto(`${base}/methods`, { waitUntil: 'networkidle', timeout: 120000 })
    await page.waitForSelector('.manifest-group', { timeout: 30000 })
    await page.waitForTimeout(500)
    const onLoad = await punctuation(page, true)
    const groups = await page.evaluate(() => document.querySelectorAll('main details.manifest-group').length)
    await page.evaluate(() => {
      document.querySelectorAll('main details.table-view, main details.manifest-group').forEach((d) => { d.open = true })
    })
    await page.waitForTimeout(800)
    const all = await punctuation(page, false)
    // Control: one injected line with one semicolon and one em dash must be counted, then it is removed again.
    await page.evaluate(() => {
      const p = document.createElement('p')
      p.id = 'punct-control'
      p.textContent = 'control line; with one em dash — here'
      document.querySelector('main').appendChild(p)
    })
    const ctl = await punctuation(page, true)
    await page.evaluate(() => document.getElementById('punct-control')?.remove())
    const control = { semicolons: ctl.hits.filter((h) => h.char === 'semicolon').length, emDashes: ctl.hits.filter((h) => h.char === 'em dash').length }
    const pageText = await page.evaluate(() => document.querySelector('main').innerText)
    const summary = await page.evaluate(() => document.querySelector('.manifest-summary')?.textContent?.trim() ?? null)
    const rowsShown = await page.evaluate(() => document.querySelectorAll('main .manifest-table tbody tr').length)
    const found = Object.fromEntries(NEW_TEXT.map((t) => [t, pageText.includes(t)]))
    const count = (list, c) => list.filter((h) => h.char === c).length
    const entry = {
      viewport: vpName, groups, rowsShown, summary, errors,
      onLoad: { semicolons: count(onLoad.hits, 'semicolon'), emDashes: count(onLoad.hits, 'em dash'), inCode: onLoad.inCode, hits: onLoad.hits },
      allOpen: { semicolons: count(all.hits, 'semicolon'), emDashes: count(all.hits, 'em dash'), inCode: all.inCode, hits: all.hits },
      newTextOnPage: found,
      control,
    }
    report.viewports.push(entry)
    console.log(`${vpName}: ${groups} dictionary groups, ${rowsShown} rows shown with every group open | "${summary}"`)
    console.log(`   on load:        ${entry.onLoad.semicolons} semicolons, ${entry.onLoad.emDashes} em dashes (inside code elements: ${JSON.stringify(onLoad.inCode)})`)
    console.log(`   every group open: ${entry.allOpen.semicolons} semicolons, ${entry.allOpen.emDashes} em dashes (inside code elements: ${JSON.stringify(all.inCode)})`)
    for (const h of all.hits) console.log(`      ${h.char} in ${h.where} | ${h.tag} | row ${h.row} | ...${h.context}...`)
    console.log(`   new manifest wording on the page: ${Object.values(found).filter(Boolean).length} of ${NEW_TEXT.length}`)
    for (const [t, ok] of Object.entries(found)) if (!ok) console.log(`      missing: ${t}`)
    console.log(`   control (one injected test line, every group still open): ${control.semicolons} semicolon(s), ${control.emDashes} em dash(es), expected ${entry.allOpen.semicolons + 1} and ${entry.allOpen.emDashes + 1}`)
    console.log(`   page errors: ${errors.length}`)
    await ctx.close()
  }
} finally {
  if (browser) await browser.close()
  server.closeAllConnections?.()
  await new Promise((ok) => server.close(ok))
}
const file = path.join(OUT, `methods-punct-${label}.json`)
fs.writeFileSync(file, `${JSON.stringify(report, null, 2)}\n`)
console.log(`wrote ${file}`)
