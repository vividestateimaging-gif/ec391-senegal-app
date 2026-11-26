// Phone (or desktop) screenshots of the charts whose axis title ran past the
// svg edge before F-20261125-19, in the BUILT site. Scratch tool, not a test.
//
// Run from the repo root after `npm --prefix app run build`:
//   node reviews/fix/scratch/F-20261125-19/shoot_titles.mjs <label> [phone|phone360|phone320|desktop]
// Saves shots/<label>-<size>-<chart id>.png (the plot only) and
// shots/<label>-<size>-full-s6-stock-by-source.png (the whole chart card).
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const APP = path.resolve(HERE, '..', '..', '..', '..', 'app')
const [label, size = 'phone'] = process.argv.slice(2)
if (!label) {
  console.error('Give a label, for example: before')
  process.exit(2)
}
// Tall viewports: with mobile emulation, Playwright drew page background
// instead of the part of a plot below the viewport (seen at 320x640 on
// s7-ntm-chapters, whose title the layout probe found fully inside the svg).
// Chart layout depends on the width only (fixed chart heights, width media
// queries), so a tall viewport shows the same charts, whole.
const VIEWPORTS = {
  desktop: { viewport: { width: 1280, height: 1500 }, deviceScaleFactor: 2 },
  phone: { viewport: { width: 390, height: 1500 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true },
  phone360: { viewport: { width: 360, height: 1500 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true },
  phone320: { viewport: { width: 320, height: 1500 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true },
}
const CHARTS = {
  '/macro': ['s2-bready-pillars', 's2-lpi-components'],
  '/trade': [
    's3-export-partners',
    's3-import-partners',
    's3-structure-2025-comtrade',
    'gravity-predicted-vs-observed',
    'gravity-distance-scatter',
    'gravity-partner-residuals',
    'gravity-peer-distance-elasticity',
  ],
  '/comparative-advantage': ['s4-rca-broad-groups', 's4-rca-fuels-effect', 's4-capital-per-worker', 's4-abundance-ratios'],
  '/value-chains': ['s5-ssa-participation', 's5-eora-peers-split', 's5-forwardness-sectors'],
  '/fdi': ['s6-stock-by-source', 's6-flows-by-sector', 's6-outward-destinations'],
  '/trade-policy': ['s7-cet-bands', 's7-tariff-peers', 's7-ntm-chapters', 's7-ntm-coverage', 's7-ntm-sectors'],
  '/case-study': ['s9-export-mix', 's9-oil-destinations', 's9-waemu-inflation'],
}
const { chromium } = await import(pathToFileURL(path.join(APP, 'node_modules', 'playwright-core', 'index.mjs')).href)
const { preview } = await import(pathToFileURL(path.join(APP, 'node_modules', 'vite', 'dist', 'node', 'index.js')).href)
const PORT = 4202
const BASE = `http://127.0.0.1:${PORT}`
const SHOTS = path.join(HERE, 'shots')
fs.mkdirSync(SHOTS, { recursive: true })
const chrome = [process.env.CHROME_PATH, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].find((p) => p && fs.existsSync(p))

const server = await preview({ root: APP, logLevel: 'warn', preview: { port: PORT, strictPort: true, host: '127.0.0.1' } })
const browser = await chromium.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] })
const errors = []
try {
  const context = await browser.newContext(VIEWPORTS[size])
  context.setDefaultTimeout(180000)
  context.setDefaultNavigationTimeout(180000)
  const page = await context.newPage()
  page.on('console', (m) => m.type() === 'error' && errors.push(`${m.text()}`))
  page.on('pageerror', (e) => errors.push(String(e)))
  for (const [p, ids] of Object.entries(CHARTS)) {
    await page.goto(`${BASE}${p}`)
    await page.waitForSelector('figure.chart')
    await page.waitForFunction(
      () => [...document.querySelectorAll('figure.chart')].every((f) => f.dataset.state === 'ready' || f.dataset.state === 'error'),
      null,
      { timeout: 180000 },
    )
    // Plotly draws, then makes room for the titles and draws again: a shot
    // taken too soon can catch a chart in between (seen once at 320px), so
    // the page settles first, and each chart after it is scrolled to.
    await page.waitForTimeout(1500)
    await page.addStyleTag({ content: '.site-header { position: static !important; }' })
    for (const id of ids) {
      const plot = page.locator(`#chart-${id} .js-plotly-plot`)
      if (!(await plot.count())) {
        console.log(`${id}: not on ${p}`)
        continue
      }
      await page.evaluate((cid) => document.querySelector(`#chart-${cid} .js-plotly-plot`)?.scrollIntoView({ block: 'start' }), id)
      await page.waitForTimeout(700)
      await plot.screenshot({ path: path.join(SHOTS, `${label}-${size}-${id}.png`) })
      if (id === 's6-stock-by-source') {
        await page.locator(`#chart-${id}`).screenshot({ path: path.join(SHOTS, `${label}-${size}-full-${id}.png`) })
      }
      const title = await page.evaluate((cid) => {
        const t = document.querySelector(`#chart-${cid} .g-xtitle text`)
        return t ? [...t.querySelectorAll('tspan.line')].map((s) => s.textContent).join(' / ') || t.textContent : ''
      }, id)
      console.log(`${size} ${id}: x title as drawn: ${title}`)
    }
  }
  await context.close()
} finally {
  await browser.close()
  await new Promise((r) => server.httpServer.close(r))
}
console.log(`console errors: ${errors.length ? errors.join(' || ') : 'none'}`)
