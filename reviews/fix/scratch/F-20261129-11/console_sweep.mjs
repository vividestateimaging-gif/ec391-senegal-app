// Read-only: open every route of the built site at 1280 px, open every folded section and chart fold
// (so charts drawn only on open are validated too), wait for every chart, and list console warnings and errors.
// Usage: node console_sweep.mjs [baseUrl]
import { createRequire } from 'node:module'
import fs from 'node:fs'
import path from 'node:path'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const require = createRequire(path.join(ROOT, 'app', 'package.json'))
const { chromium } = require('playwright-core')
const BASE = (process.argv[2] || 'http://127.0.0.1:4192').replace(/\/$/, '')
const ROUTES = ['/', '/answers', '/profile', '/macro', '/trade', '/comparative-advantage', '/value-chains', '/fdi', '/trade-policy', '/case-study', '/methods', '/prompt-log', '/charts']
const browser = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true })
const lines = []
let total = 0
for (const route of ROUTES) {
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } })
  ctx.setDefaultTimeout(120000)
  const page = await ctx.newPage()
  const messages = []
  page.on('console', (m) => {
    if (m.type() === 'error' || m.type() === 'warning') messages.push(`${m.type()}: ${m.text()}`)
  })
  page.on('pageerror', (e) => messages.push(`pageerror: ${String(e)}`))
  await page.goto(`${BASE}${route}`)
  await page.waitForTimeout(1500)
  const hasCharts = await page.evaluate(() => document.querySelectorAll('figure.chart').length > 0)
  const done = () =>
    page.waitForFunction(
      () => [...document.querySelectorAll('figure.chart')].every((f) => f.dataset.state === 'ready' || f.dataset.state === 'error'),
      null,
      { timeout: 300000 },
    )
  if (hasCharts) await done()
  const opened = await page.evaluate(() => {
    const t = [...document.querySelectorAll('details.text-fold')]
    t.forEach((d) => {
      d.open = true
    })
    const c = [...document.querySelectorAll('details.chart-fold')]
    c.forEach((d) => {
      d.open = true
    })
    return { sections: t.length, charts: c.length }
  })
  await page.waitForTimeout(800)
  if (hasCharts || opened.charts) await done()
  const counts = await page.evaluate(() => ({
    charts: document.querySelectorAll('figure.chart').length,
    errors: document.querySelectorAll('.chart-error').length,
  }))
  total += messages.length
  lines.push(`${route}: ${counts.charts} charts drawn, ${counts.errors} error boxes, opened ${opened.sections} folded sections and ${opened.charts} chart folds, ${messages.length} console warnings or errors${messages.length ? `\n    ${messages.join('\n    ')}` : ''}`)
  console.log(lines[lines.length - 1])
  await ctx.close()
}
await browser.close()
fs.writeFileSync(path.join(ROOT, 'reviews/fix/scratch/F-20261129-11/console_sweep.txt'), `${lines.join('\n')}\n${total} console warnings or errors in total\n`)
console.log(`${total} console warnings or errors in total`)
