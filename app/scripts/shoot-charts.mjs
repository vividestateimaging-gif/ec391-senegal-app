#!/usr/bin/env node
// Screenshots of the BUILT site, for reviewing pages by eye. Not a test.
// Run `npm run build` first, then for example:
//
//   node scripts/shoot-charts.mjs /case-study s9-debt s9-monthly-ramp
//   node scripts/shoot-charts.mjs --phone /profile s1-income-timeline
//   node scripts/shoot-charts.mjs /macro --top          (first screen of the page)
//   node scripts/shoot-charts.mjs /trade-policy --all   (every chart on the page)
//
// It serves dist/ with `vite preview`, opens the page in headless Chrome,
// waits until every chart on the page is drawn or shows its error box, and
// prints the page's chart states, error boxes and console errors. Images go
// to test-output/shots/ (git-ignored). Set CHROME_PATH if Chrome is not found.

import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { chromium } from 'playwright-core'
import { preview } from 'vite'

const APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const OUT = path.join(APP, 'test-output', 'shots')
const PORT = Number(process.env.SHOT_PORT || 4181)
const BASE = `http://127.0.0.1:${PORT}`

const args = process.argv.slice(2)
const phone = args.includes('--phone')
const top = args.includes('--top')
const all = args.includes('--all')
const pagePath = args.find((a) => a.startsWith('/'))
const ids = args.filter((a) => !a.startsWith('/') && !a.startsWith('--'))
if (!pagePath) {
  console.error('Give a page path, for example: node scripts/shoot-charts.mjs /case-study s9-debt')
  process.exit(2)
}

const chrome = [
  process.env.CHROME_PATH,
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  '/Applications/Chromium.app/Contents/MacOS/Chromium',
  '/usr/bin/google-chrome',
  '/usr/bin/chromium',
].find((p) => p && fs.existsSync(p))
if (!chrome) {
  console.error('No Chrome found. Set CHROME_PATH.')
  process.exit(2)
}
if (!fs.existsSync(path.join(APP, 'dist', 'index.html'))) {
  console.error('No build found. Run npm run build first.')
  process.exit(2)
}

fs.mkdirSync(OUT, { recursive: true })
const server = await preview({ root: APP, logLevel: 'warn', preview: { port: PORT, strictPort: true, host: '127.0.0.1' } })
const browser = await chromium.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] })
try {
  const context = await browser.newContext(
    phone
      ? { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }
      : { viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 },
  )
  const page = await context.newPage()
  const errors = []
  page.on('console', (m) => {
    if (m.type() === 'error') errors.push(m.text())
  })
  page.on('pageerror', (e) => errors.push(String(e)))
  await page.goto(`${BASE}${pagePath}`)
  await page.waitForSelector('figure.chart', { timeout: 30000 })
  await page.waitForFunction(
    () => [...document.querySelectorAll('figure.chart')].every((f) => f.dataset.state === 'ready' || f.dataset.state === 'error'),
    null,
    { timeout: 60000 },
  )
  await page.waitForTimeout(500)
  // Unpin the sticky site header so it does not cover element screenshots.
  await page.addStyleTag({ content: '.site-header { position: static !important; }' })
  const summary = await page.evaluate(() => ({
    h1: document.querySelector('h1')?.textContent,
    figures: [...document.querySelectorAll('figure.chart')].map((f) => `${f.id.replace(/^chart-/, '')}:${f.dataset.state}`),
    errorBoxes: [...document.querySelectorAll('.chart-error')].map((e) => e.closest('figure')?.id),
    overflow: document.documentElement.scrollWidth - window.innerWidth,
  }))
  console.log(`h1: ${summary.h1}`)
  console.log(`charts (${summary.figures.length}): ${summary.figures.join(' ')}`)
  console.log(`error boxes: ${summary.errorBoxes.length ? summary.errorBoxes.join(', ') : 'none'}`)
  console.log(`sideways overflow: ${summary.overflow}px`)
  const tag = phone ? 'phone' : 'desktop'
  const slug = pagePath.replace(/[^a-z0-9]+/gi, '-').replace(/^-|-$/g, '') || 'home'
  if (top) {
    const file = path.join(OUT, `${slug}-top-${tag}.png`)
    await page.screenshot({ path: file })
    console.log(`saved ${path.relative(APP, file)}`)
  }
  const wanted = all ? summary.figures.map((f) => f.split(':')[0]) : ids
  for (const id of wanted) {
    const el = page.locator(`#chart-${id}`)
    if (!(await el.count())) {
      console.log(`no chart ${id} on this page`)
      continue
    }
    await el.scrollIntoViewIfNeeded()
    await page.waitForTimeout(150)
    const file = path.join(OUT, `${slug}-${id}-${tag}.png`)
    await el.screenshot({ path: file })
    console.log(`saved ${path.relative(APP, file)}`)
  }
  console.log(`console errors: ${errors.length ? errors.join(' || ') : 'none'}`)
} finally {
  await browser.close()
  await new Promise((r) => server.httpServer.close(r))
}
