// Grader screenshot of the /charts route (all charts page), laptop width, first tiles only.
import fs from 'node:fs'
import path from 'node:path'
import { createRequire } from 'node:module'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const require = createRequire(import.meta.url)
const { chromium } = require(path.join(ROOT, 'app/node_modules/playwright-core'))
const BASE = process.argv[2] || 'https://ec391-senegal-app.vercel.app'
const SCREENS = path.join(ROOT, 'reviews/wave6/screens')
const sleep = (ms) => new Promise((r) => setTimeout(r, ms))

async function run() {
  const browser = await chromium.launch({
    executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    headless: true,
  })
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 })
  const page = await ctx.newPage()
  const errors = []
  page.on('pageerror', (e) => errors.push(String(e).slice(0, 200)))
  await page.goto(BASE + '/charts', { waitUntil: 'networkidle', timeout: 120000 })
  await sleep(4000)
  const info = await page.evaluate(() => ({
    title: document.title,
    h1: document.querySelector('h1')?.textContent?.trim(),
    height: document.documentElement.scrollHeight,
    figures: document.querySelectorAll('figure.chart').length,
    links: document.querySelectorAll('a[href*="chart"]').length,
    text: document.body.innerText.slice(0, 1500),
  }))
  const h = info.height
  for (let i = 0, y = 0; y < h && i < 3; i++, y += 1800) {
    await page.screenshot({
      path: path.join(SCREENS, `r5_charts_laptop_${String(i + 1).padStart(2, '0')}.png`),
      fullPage: true,
      clip: { x: 0, y, width: 1440, height: Math.min(1800, h - y) },
    })
  }
  console.log(JSON.stringify({ ...info, errors }, null, 1))
  await browser.close()
}
run().catch((e) => {
  console.error(e)
  process.exit(1)
})
