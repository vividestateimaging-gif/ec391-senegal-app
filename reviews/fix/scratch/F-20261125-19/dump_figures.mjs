// Dump what the BUILT site hands to Plotly for every chart on every page, at
// desktop and phone sizes, so the figures before and after a change can be
// compared chart by chart. Scratch tool, not a test. Copied from
// F-20261125-16's scratch folder for F-20261125-19 (only the port and these
// comments differ).
//
// Run from the repo root after `npm --prefix app run build`:
//   node reviews/fix/scratch/F-20261125-19/dump_figures.mjs before
//   node reviews/fix/scratch/F-20261125-19/dump_figures.mjs after
// Writes figures-<label>.json next to this file:
//   { "<page> <desktop|phone> <chart id>": { data, layout, key, table, svgText, chartSha } }
// data = the trace objects (uid removed), layout = the layout object as
// Plotly holds it after drawing, key = the text of the key under the chart,
// table = the text of the "Show the numbers" table, svgText = every text the
// plot drew, chartSha = sha256 of the chart file the site served (so a chart
// file changed by another agent between two builds is easy to spot).
import crypto from 'node:crypto'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const ROOT = path.resolve(HERE, '..', '..', '..', '..')
const APP = path.join(ROOT, 'app')
const label = process.argv[2]
if (!label) {
  console.error('Give a label, for example: before')
  process.exit(2)
}
const { chromium } = await import(pathToFileURL(path.join(APP, 'node_modules', 'playwright-core', 'index.mjs')).href)
const { preview } = await import(pathToFileURL(path.join(APP, 'node_modules', 'vite', 'dist', 'node', 'index.js')).href)

const PAGES = ['/', '/profile', '/macro', '/trade', '/comparative-advantage', '/value-chains', '/fdi', '/trade-policy', '/case-study']
const PORT = 4203
const BASE = `http://127.0.0.1:${PORT}`
const chrome = [process.env.CHROME_PATH, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].find((p) => p && fs.existsSync(p))

const shaOf = (file) => {
  const p = path.join(APP, 'dist', 'data', 'charts', `${file}.json`)
  return fs.existsSync(p) ? crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex').slice(0, 16) : null
}

const server = await preview({ root: APP, logLevel: 'warn', preview: { port: PORT, strictPort: true, host: '127.0.0.1' } })
const browser = await chromium.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] })
const out = {}
const errors = []
try {
  for (const size of ['desktop', 'phone']) {
    const context = await browser.newContext(
      size === 'phone'
        ? { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }
        : { viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 },
    )
    context.setDefaultTimeout(180000)
    context.setDefaultNavigationTimeout(180000)
    const page = await context.newPage()
    page.on('console', (m) => m.type() === 'error' && errors.push(`${size} ${page.url()}: ${m.text()}`))
    page.on('pageerror', (e) => errors.push(`${size} ${page.url()}: ${String(e)}`))
    for (const p of PAGES) {
      await page.goto(`${BASE}${p}`)
      await page.waitForSelector('figure.chart')
      await page.waitForFunction(
        () => [...document.querySelectorAll('figure.chart')].every((f) => f.dataset.state === 'ready' || f.dataset.state === 'error'),
        null,
        { timeout: 180000 },
      )
      await page.waitForTimeout(400)
      const figs = await page.evaluate(() => {
        const strip = (v) => JSON.parse(JSON.stringify(v, (k, x) => (k === 'uid' ? undefined : x)))
        return [...document.querySelectorAll('figure.chart')].map((f) => {
          const plot = f.querySelector('.js-plotly-plot')
          return {
            id: f.id.replace(/^chart-/, ''),
            state: f.dataset.state,
            data: plot ? strip(plot.data) : null,
            layout: plot ? strip(plot.layout) : null,
            key: f.querySelector('.chart-key')?.textContent ?? null,
            table: f.querySelector('.table-view tbody')?.textContent ?? f.querySelector('.table-scroll tbody')?.textContent ?? null,
            svgText: plot ? [...plot.querySelectorAll('text')].map((t) => t.textContent).join('|') : null,
          }
        })
      })
      for (const f of figs) out[`${p} ${size} ${f.id}`] = { ...f, chartSha: shaOf(f.id) }
      console.log(`${size} ${p}: ${figs.length} charts`)
    }
    await context.close()
  }
} finally {
  await browser.close()
  await new Promise((r) => server.httpServer.close(r))
}
const file = path.join(HERE, `figures-${label}.json`)
fs.writeFileSync(file, JSON.stringify(out))
console.log(`wrote ${path.relative(ROOT, file)}: ${Object.keys(out).length} chart views`)
console.log(`console errors: ${errors.length ? errors.join(' || ') : 'none'}`)
