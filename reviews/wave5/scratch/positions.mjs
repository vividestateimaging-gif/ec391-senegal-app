// T5.3 grader scratch: record the vertical position of every chart and h2 on each
// page at laptop width, so screenshot tiles can be matched to charts.
// Usage: node positions.mjs <baseUrl> <label>
import fs from 'node:fs'
import { createRequire } from 'node:module'
const require = createRequire('/Users/caydenkhullar/Projects/ec391-senegal-app/app/package.json')
const { chromium } = require('playwright-core')
const [,, baseUrl = 'http://localhost:4173', label = 'local'] = process.argv
const PAGES = [['home', '/'], ['s1', '/profile'], ['s2', '/macro'], ['s3', '/trade'], ['s4', '/comparative-advantage'], ['s5', '/value-chains'], ['s6', '/fdi'], ['s7', '/trade-policy'], ['s9', '/case-study'], ['methods', '/methods'], ['promptlog', '/prompt-log'], ['allcharts', '/charts']]
const browser = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true })
const out = {}
for (const vp of [{ name: 'laptop', width: 1440, height: 900, tile: 2200 }, { name: 'phone', width: 390, height: 844, tile: 2600 }]) {
  const ctx = await browser.newContext({ viewport: { width: vp.width, height: vp.height }, deviceScaleFactor: 1, isMobile: vp.name === 'phone' })
  const page = await ctx.newPage()
  for (const [key, route] of PAGES) {
    await page.goto(baseUrl.replace(/\/$/, '') + route, { waitUntil: 'networkidle', timeout: 90000 })
    const h = await page.evaluate(() => document.documentElement.scrollHeight)
    for (let y = 0; y < h; y += 700) { await page.evaluate((yy) => window.scrollTo(0, yy), y); await page.waitForTimeout(40) }
    await page.evaluate(() => window.scrollTo(0, 0))
    const t0 = Date.now()
    while (Date.now() - t0 < 60000) {
      const left = await page.evaluate(() => document.querySelectorAll('figure.chart[data-state="loading"], .loading-text').length)
      if (!left) break
      await page.waitForTimeout(400)
    }
    await page.waitForTimeout(500)
    const items = await page.evaluate((tile) => {
      const abs = (el) => el.getBoundingClientRect().top + window.scrollY
      const figs = [...document.querySelectorAll('figure.chart')].map((f) => ({ kind: 'chart', id: f.id.replace(/^chart-/, ''), top: Math.round(abs(f)), h: Math.round(f.getBoundingClientRect().height), tile: Math.floor(abs(f) / tile) }))
      const h2 = [...document.querySelectorAll('main h2, main h3')].map((e) => ({ kind: e.tagName.toLowerCase(), id: e.id || null, text: e.textContent.trim().slice(0, 80), top: Math.round(abs(e)), tile: Math.floor(abs(e) / tile) }))
      const fc = [...document.querySelectorAll('aside.from-class')].map((e) => ({ kind: 'from-class', top: Math.round(abs(e)), tile: Math.floor(abs(e) / tile) }))
      return [...figs, ...h2, ...fc].sort((a, b) => a.top - b.top)
    }, vp.tile)
    out[`${vp.name}:${key}`] = items
    console.log(`${vp.name} ${key}: ${items.length} items`)
  }
  await ctx.close()
}
await browser.close()
fs.writeFileSync(`/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch/positions-${label}.json`, JSON.stringify(out, null, 1))
