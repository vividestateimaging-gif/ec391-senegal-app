// Read-only probe: the heatmap color bar labels as drawn (text, transform, box) on a phone and a laptop.
// Usage: node colorbar_probe.mjs [baseUrl]
import { createRequire } from 'node:module'
import path from 'node:path'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const require = createRequire(path.join(ROOT, 'app', 'package.json'))
const { chromium } = require('playwright-core')
const BASE = (process.argv[2] || 'http://127.0.0.1:4192').replace(/\/$/, '')
const browser = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true })
for (const [width, mobile] of [
  [390, true],
  [320, true],
  [1280, false],
]) {
  const ctx = await browser.newContext(
    mobile ? { viewport: { width, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true } : { viewport: { width, height: 900 } },
  )
  const page = await ctx.newPage()
  await page.goto(`${BASE}/comparative-advantage`)
  await page.waitForFunction(() => document.getElementById('chart-s4-rca-heatmap')?.dataset.state === 'ready', null, { timeout: 120000 })
  await page.waitForTimeout(500)
  const out = await page.evaluate(() => {
    const plot = document.querySelector('#chart-s4-rca-heatmap .js-plotly-plot')
    const svg = plot.querySelector('.main-svg').getBoundingClientRect()
    return [...plot.querySelectorAll('.colorbar .cbaxis text')].map((n) => {
      const b = n.getBoundingClientRect()
      return {
        text: n.textContent,
        transform: n.getAttribute('transform'),
        parentTransform: n.parentElement?.getAttribute('transform'),
        box: [Math.round(b.left - svg.left), Math.round(b.top - svg.top), Math.round(b.width), Math.round(b.height)],
      }
    })
  })
  console.log(width, JSON.stringify(out))
  await ctx.close()
}
await browser.close()
