// Probe Plotly's DOM in the BUILT site, to write robust render-test checks
// (scratch for F-20261125-16, not a test). Run from the repo root:
//   node reviews/fix/scratch/F-20261125-16/probe_dom.mjs
// 1. s6-stock-by-source: one g.point per data value, null bars included?
//    Which points carry a bar label?
// 2. s6-stock-source-trend: markers with a visible box per line trace, and the
//    x pixel of each, so a size-0 marker can be told from a drawn one.
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const APP = path.resolve(HERE, '..', '..', '..', '..', 'app')
const { chromium } = await import(pathToFileURL(path.join(APP, 'node_modules', 'playwright-core', 'index.mjs')).href)
const { preview } = await import(pathToFileURL(path.join(APP, 'node_modules', 'vite', 'dist', 'node', 'index.js')).href)
const chrome = [process.env.CHROME_PATH, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].find((p) => p && fs.existsSync(p))
const PORT = 4197
const server = await preview({ root: APP, logLevel: 'warn', preview: { port: PORT, strictPort: true, host: '127.0.0.1' } })
const browser = await chromium.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] })
try {
  const page = await (await browser.newContext({ viewport: { width: 1280, height: 900 } })).newPage()
  await page.goto(`http://127.0.0.1:${PORT}/fdi`)
  await page.waitForFunction(() => ['s6-stock-by-source', 's6-stock-source-trend'].every((id) => document.getElementById(`chart-${id}`)?.dataset.state === 'ready'), null, { timeout: 180000 })
  const out = await page.evaluate(() => {
    const bar = document.querySelector('#chart-s6-stock-by-source .js-plotly-plot')
    const bars = [...bar.querySelectorAll('.barlayer .trace')].map((tr, k) => ({
      values: bar.data[k].x.length,
      points: tr.querySelectorAll('.point').length,
      paths: [...tr.querySelectorAll('.point')].map((p) => p.querySelector('path')?.getAttribute('d') ?? 'none').map((d) => (d.length > 18 ? d.slice(0, 18) + '...' : d)),
      labelled: [...tr.querySelectorAll('.point')].map((p, i) => (p.querySelector('text.bartext') ? `${i}:${p.querySelector('text.bartext').textContent}` : null)).filter(Boolean),
    }))
    const line = document.querySelector('#chart-s6-stock-source-trend .js-plotly-plot')
    const fl = line._fullLayout
    const area = line.querySelector('.nsewdrag').getBoundingClientRect()
    const lines = [...line.querySelectorAll('.scatterlayer .trace')].map((tr, k) => {
      const pts = [...tr.querySelectorAll('path.point')]
      return {
        name: line.data[k]?.name,
        points: pts.length,
        visible: pts.filter((p) => {
          const r = p.getBoundingClientRect()
          return r.width > 0.5 && r.height > 0.5
        }).map((p) => {
          const r = p.getBoundingClientRect()
          return Math.round(fl.xaxis.p2d(r.left + r.width / 2 - area.left))
        }),
        d0: pts[0]?.getAttribute('d') ?? null,
      }
    })
    return { bars, lines }
  })
  console.log(JSON.stringify(out, null, 1))
} finally {
  await browser.close()
  await new Promise((r) => server.httpServer.close(r))
}
