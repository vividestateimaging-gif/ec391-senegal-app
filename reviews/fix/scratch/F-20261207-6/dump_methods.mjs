// F-20261207-6 scratch: dump what a reader sees on the BUILT Methods page.
//
// Usage (after `npm run build` in app/):
//   node reviews/fix/scratch/F-20261207-6/dump_methods.mjs <label>
//
// Serves app/dist with `vite preview` on port 4197, opens /methods in headless
// Chrome at laptop width, opens every fold, then writes next to this script:
//   methods_<label>_prose.txt     visible text of the page outside the data dictionary tables
//   methods_<label>_code.json     every <code> element outside the data dictionary tables
//   methods_<label>_links.json    every link: text, href, and whether it sits in the data dictionary
//   methods_<label>_manifest.json the data dictionary rows as shown (file, notes, made-by columns)
// Read-only for the site. Stops the server and browser it started.

import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const ROOT = path.resolve(HERE, '..', '..', '..', '..')
const APP = path.join(ROOT, 'app')
const { chromium } = await import(pathToFileURL(path.join(APP, 'node_modules/playwright-core/index.mjs')).href)
const { preview } = await import(pathToFileURL(path.join(APP, 'node_modules/vite/dist/node/index.js')).href)

const label = process.argv[2] || 'now'
const PORT = 4197
const BASE = `http://127.0.0.1:${PORT}`

const chrome = [
  process.env.CHROME_PATH,
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  '/Applications/Chromium.app/Contents/MacOS/Chromium',
].find((p) => p && fs.existsSync(p))
if (!chrome) {
  console.error('No Chrome found. Set CHROME_PATH.')
  process.exit(2)
}
if (!fs.existsSync(path.join(APP, 'dist', 'index.html'))) {
  console.error('No build found. Run npm run build in app/ first.')
  process.exit(2)
}

const server = await preview({ root: APP, logLevel: 'warn', preview: { port: PORT, strictPort: true, host: '127.0.0.1' } })
const browser = await chromium.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] })
let failed = false
try {
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } })
  const errors = []
  page.on('console', (m) => {
    if (m.type() === 'error') errors.push(m.text())
  })
  page.on('pageerror', (e) => errors.push(String(e)))
  await page.goto(`${BASE}/methods`)
  await page.waitForSelector('.manifest-group', { timeout: 30000 })
  await page.evaluate(() => document.querySelectorAll('details').forEach((d) => (d.open = true)))

  const out = await page.evaluate(() => {
    const art = document.querySelector('article.page-methods')
    const inDict = (el) => !!el.closest('.manifest')
    const links = [...art.querySelectorAll('a')].map((a) => ({
      text: a.innerText.trim(),
      href: a.getAttribute('href'),
      inDictionary: inDict(a),
    }))
    const code = [...art.querySelectorAll('code')].filter((c) => !inDict(c)).map((c) => c.innerText.trim())
    const manifest = [...art.querySelectorAll('.manifest-group')].map((g) => ({
      group: g.querySelector('.manifest-source')?.innerText.trim(),
      status: g.querySelector('.status-badge')?.innerText.trim() ?? null,
      summaryNames: g.querySelector('.manifest-names')?.innerText.trim(),
      head: [...g.querySelectorAll('thead th')].map((th) => th.innerText.trim()),
      rows: [...g.querySelectorAll('tbody tr')].map((tr) => [...tr.children].map((c) => c.innerText.trim())),
    }))
    const summary = art.querySelector('.manifest-summary')?.innerText.trim()
    const searchHint = art.querySelector('.manifest-tools input')?.getAttribute('placeholder')
    // Prose: the page text with the data dictionary tables taken out (their
    // summary line and search box stay, they are reader-facing prose too).
    art.querySelectorAll('.manifest-group').forEach((g) => g.remove())
    const prose = art.innerText
    return { links, code, manifest, summary, searchHint, prose }
  })

  const write = (name, data) =>
    fs.writeFileSync(path.join(HERE, `methods_${label}_${name}`), typeof data === 'string' ? data : JSON.stringify(data, null, 1))
  write('prose.txt', `${out.prose}\n\n[search box hint] ${out.searchHint}\n`)
  write('code.json', out.code)
  write('links.json', out.links)
  write('manifest.json', { summary: out.summary, groups: out.manifest })
  const rows = out.manifest.reduce((n, g) => n + g.rows.length, 0)
  console.log(
    `label=${label} prose_chars=${out.prose.length} code=${out.code.length} links=${out.links.length} ` +
      `groups=${out.manifest.length} rows=${rows} console_errors=${errors.length}`,
  )
  if (errors.length) console.log(errors.join('\n'))
} catch (e) {
  failed = true
  console.error(e)
} finally {
  await browser.close()
  await new Promise((resolve) => server.httpServer.close(resolve))
}
process.exit(failed ? 1 : 0)
