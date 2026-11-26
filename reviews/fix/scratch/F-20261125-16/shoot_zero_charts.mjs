// Screenshots of the BUILT site for F-20261125-16 (zero values), before and
// after the change. Scratch tool, not a test.
//
// Run from the repo root after `npm --prefix app run build`:
//   node reviews/fix/scratch/F-20261125-16/shoot_zero_charts.mjs before
//   node reviews/fix/scratch/F-20261125-16/shoot_zero_charts.mjs after
// Saves shots/<label>-<desktop|phone>-<chart id>.png next to this file, plus
// hover shots: s6-stock-by-source on the Indonesia row, s6-stock-source-trend
// at 2011, 2012 and 2014. Prints, for each chart, the bar labels Plotly drew
// and the hover text.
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

const CHARTS = {
  '/fdi': ['s6-stock-by-source', 's6-stock-source-trend', 's6-greenfield-ma', 's6-outward-stock-gdp'],
  '/value-chains': ['s5-forwardness-sectors', 's5-forwardness-country'],
  '/trade-policy': ['s7-cet-bands', 's7-ntm-chapters', 's7-bits-timeline'],
  '/case-study': ['s9-waemu-inflation', 's9-monthly-ramp', 's9-monthly-tonnes'],
  '/comparative-advantage': ['s4-fuel-share'],
  '/trade': ['s3-fuel-export-share'],
}
const PORT = 4194
const BASE = `http://127.0.0.1:${PORT}`
const SHOTS = path.join(HERE, 'shots')
fs.mkdirSync(SHOTS, { recursive: true })
const chrome = [process.env.CHROME_PATH, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].find((p) => p && fs.existsSync(p))

/** Move the mouse onto a category (bars) or an x value (lines) of a chart, then read the hover label. */
async function hoverAt(page, id, where) {
  const pos = await page.evaluate(
    ({ cid, w }) => {
      const plot = document.querySelector(`#chart-${cid} .js-plotly-plot`)
      const fl = plot._fullLayout
      const box = plot.querySelector('.nsewdrag').getBoundingClientRect()
      if (w.category !== undefined) {
        const horizontal = plot.data[0].orientation === 'h'
        const ax = horizontal ? fl.yaxis : fl.xaxis
        const c = ax.d2p(w.category)
        return horizontal ? { x: box.left + box.width * 0.5, y: box.top + c } : { x: box.left + c, y: box.top + box.height * 0.5 }
      }
      return { x: box.left + fl.xaxis.d2p(w.x), y: box.top + box.height * 0.5 }
    },
    { cid: id, w: where },
  )
  await page.mouse.move(pos.x, pos.y)
  await page.waitForTimeout(400)
  return page.evaluate((cid) => {
    const plot = document.querySelector(`#chart-${cid} .js-plotly-plot`)
    const layer = plot.querySelector('.hoverlayer')
    return layer ? [...layer.querySelectorAll('text')].map((t) => t.textContent).filter(Boolean).join(' | ') : ''
  }, id)
}

const server = await preview({ root: APP, logLevel: 'warn', preview: { port: PORT, strictPort: true, host: '127.0.0.1' } })
const browser = await chromium.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] })
const errors = []
try {
  for (const size of ['desktop', 'phone']) {
    const context = await browser.newContext(
      size === 'phone'
        ? { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }
        : { viewport: { width: 1280, height: 900 }, deviceScaleFactor: 2 },
    )
    context.setDefaultTimeout(180000)
    context.setDefaultNavigationTimeout(180000)
    const page = await context.newPage()
    page.on('console', (m) => m.type() === 'error' && errors.push(`${size}: ${m.text()}`))
    page.on('pageerror', (e) => errors.push(`${size}: ${String(e)}`))
    for (const [p, ids] of Object.entries(CHARTS)) {
      await page.goto(`${BASE}${p}`)
      await page.waitForSelector('figure.chart')
      await page.waitForFunction(
        () => [...document.querySelectorAll('figure.chart')].every((f) => f.dataset.state === 'ready' || f.dataset.state === 'error'),
        null,
        { timeout: 180000 },
      )
      await page.waitForTimeout(400)
      await page.addStyleTag({ content: '.site-header { position: static !important; }' })
      for (const id of ids) {
        const el = page.locator(`#chart-${id}`)
        if (!(await el.count())) {
          console.log(`${size} ${id}: not on ${p}`)
          continue
        }
        await el.scrollIntoViewIfNeeded()
        await page.waitForTimeout(150)
        const info = await page.evaluate((cid) => {
          const fig = document.getElementById(`chart-${cid}`)
          const plot = fig.querySelector('.js-plotly-plot')
          return {
            barText: [...plot.querySelectorAll('text.bartext')].map((t) => t.textContent),
            key: fig.querySelector('.chart-key')?.textContent ?? '',
          }
        }, id)
        console.log(`${size} ${id}: bar labels [${info.barText.join(',')}]${info.key ? ` key: ${info.key}` : ''}`)
        await el.screenshot({ path: path.join(SHOTS, `${label}-${size}-${id}.png`) })
      }
      if (p === '/fdi' && size === 'desktop') {
        const plotOf = (id) => page.locator(`#chart-${id} .js-plotly-plot`)
        await plotOf('s6-stock-by-source').scrollIntoViewIfNeeded()
        const hIdn = await hoverAt(page, 's6-stock-by-source', { category: 'Indonesia' })
        console.log(`hover s6-stock-by-source Indonesia: ${hIdn}`)
        await plotOf('s6-stock-by-source').screenshot({ path: path.join(SHOTS, `${label}-hover-s6-stock-by-source-indonesia.png`) })
        const hPor = await hoverAt(page, 's6-stock-by-source', { category: 'Portugal' })
        console.log(`hover s6-stock-by-source Portugal: ${hPor}`)
        await plotOf('s6-stock-by-source').screenshot({ path: path.join(SHOTS, `${label}-hover-s6-stock-by-source-portugal.png`) })
        await plotOf('s6-stock-source-trend').scrollIntoViewIfNeeded()
        for (const yr of [2011, 2012, 2014]) {
          const h = await hoverAt(page, 's6-stock-source-trend', { x: yr })
          console.log(`hover s6-stock-source-trend ${yr}: ${h}`)
          await plotOf('s6-stock-source-trend').screenshot({ path: path.join(SHOTS, `${label}-hover-s6-stock-source-trend-${yr}.png`) })
        }
        await page.mouse.move(5, 5)
      }
    }
    await context.close()
  }
} finally {
  await browser.close()
  await new Promise((r) => server.httpServer.close(r))
}
console.log(`console errors: ${errors.length ? errors.join(' || ') : 'none'}`)
