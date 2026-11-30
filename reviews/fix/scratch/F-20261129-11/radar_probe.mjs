// Read-only probe: which element classes hold the WGI radar's axis names in the built site.
// Usage: node radar_probe.mjs [baseUrl]
import { createRequire } from 'node:module'
import path from 'node:path'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const require = createRequire(path.join(ROOT, 'app', 'package.json'))
const { chromium } = require('playwright-core')
const BASE = (process.argv[2] || 'http://127.0.0.1:4192').replace(/\/$/, '')
const browser = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true })
const page = await browser.newPage({ viewport: { width: 1280, height: 900 } })
await page.goto(`${BASE}/macro`)
await page.waitForFunction(() => document.getElementById('chart-s2-wgi-radar')?.dataset.state === 'ready', null, { timeout: 90000 })
const out = await page.evaluate(() =>
  [...document.querySelectorAll('#chart-s2-wgi-radar .js-plotly-plot text')].map((t) => ({
    text: t.textContent,
    cls: t.getAttribute('class'),
    parent: t.parentElement?.getAttribute('class'),
    grand: t.parentElement?.parentElement?.getAttribute('class'),
  })),
)
console.log(JSON.stringify(out, null, 1))
await browser.close()
