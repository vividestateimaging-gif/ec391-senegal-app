// Zoomed phone screenshot of the zero labels at the base of a bar chart, in the
// BUILT site (scratch check for F-20261125-16, not a test).
// Run from the repo root:
//   node reviews/fix/scratch/F-20261125-16/zoom_phone_bars.mjs <label> <page> <chart id> [x0 x1]
// for example: node reviews/fix/scratch/F-20261125-16/zoom_phone_bars.mjs after /fdi s6-greenfield-ma 2002.5 2012.5
// Saves shots/<label>-zoom-phone-<chart id>.png and prints each "0" label's
// box next to the boxes of the two bars around it (pixels), so overlap shows.
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const APP = path.resolve(HERE, '..', '..', '..', '..', 'app')
const [label = 'after', pagePath = '/fdi', id = 's6-greenfield-ma', x0 = null, x1 = null] = process.argv.slice(2)
const { chromium } = await import(pathToFileURL(path.join(APP, 'node_modules', 'playwright-core', 'index.mjs')).href)
const { preview } = await import(pathToFileURL(path.join(APP, 'node_modules', 'vite', 'dist', 'node', 'index.js')).href)
const chrome = [process.env.CHROME_PATH, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].find((p) => p && fs.existsSync(p))
const PORT = 4196
const server = await preview({ root: APP, logLevel: 'warn', preview: { port: PORT, strictPort: true, host: '127.0.0.1' } })
const browser = await chromium.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] })
try {
  const context = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 4, isMobile: true, hasTouch: true })
  const page = await context.newPage()
  await page.goto(`http://127.0.0.1:${PORT}${pagePath}`)
  await page.waitForFunction((cid) => document.getElementById(`chart-${cid}`)?.dataset.state === 'ready', id, { timeout: 180000 })
  await page.addStyleTag({ content: '.site-header { position: static !important; }' })
  await page.locator(`#chart-${id}`).scrollIntoViewIfNeeded()
  await page.waitForTimeout(400)
  const info = await page.evaluate(({ cid, a, b }) => {
    const plot = document.querySelector(`#chart-${cid} .js-plotly-plot`)
    const fl = plot._fullLayout
    const box = plot.querySelector('.nsewdrag').getBoundingClientRect()
    const r = (e) => {
      const q = e.getBoundingClientRect()
      return { l: +q.left.toFixed(1), r: +q.right.toFixed(1), t: +q.top.toFixed(1), b: +q.bottom.toFixed(1) }
    }
    const traces = [...plot.querySelectorAll('.barlayer .trace')]
    const bars = traces.map((t) => [...t.querySelectorAll('.point')].map((p) => ({ path: p.querySelector('path') ? r(p.querySelector('path')) : null, text: p.querySelector('text.bartext') })))
    const labels = []
    bars.forEach((pts, k) => pts.forEach((p, i) => {
      if (!p.text) return
      const lb = r(p.text)
      const others = bars.flatMap((o, j) => (j === k ? [] : [o[i]?.path])).filter(Boolean)
      const overlap = others.map((o) => Math.max(0, Math.min(lb.r, o.r) - Math.max(lb.l, o.l))).reduce((s, v) => Math.max(s, v), 0)
      labels.push({ trace: k, point: i, label: lb, ownBar: p.path, overlapWithOtherBarPx: +overlap.toFixed(1), fontSize: getComputedStyle(p.text).fontSize })
    }))
    const horizontal = plot.data[0].orientation === 'h'
    const clip = horizontal
      ? { x: box.left - 4, y: box.top, width: Math.min(box.width, 140), height: box.height }
      : {
          x: box.left + (a === null ? 0 : fl.xaxis.d2p(Number(a))),
          y: box.top + box.height * 0.55,
          width: (b === null ? box.width : fl.xaxis.d2p(Number(b))) - (a === null ? 0 : fl.xaxis.d2p(Number(a))),
          height: box.height * 0.45,
        }
    return { labels, clip }
  }, { cid: id, a: x0, b: x1 })
  for (const l of info.labels) console.log(JSON.stringify(l))
  const file = path.join(HERE, 'shots', `${label}-zoom-phone-${id}.png`)
  await page.screenshot({ path: file, clip: info.clip })
  console.log(`saved ${file}`)
} finally {
  await browser.close()
  await new Promise((r) => server.httpServer.close(r))
}
