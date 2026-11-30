// P2-BUILD: open every page of the LIVE site in Google Chrome and record the
// page title, the h1, and every heading that carries an id (the anchors a
// reviewer can be sent to). Read-only. Writes reviews/wave6/scratch/p2_live_routes.json
//
// Run:  node /Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave6/scratch/p2_live_routes.mjs
import fs from 'node:fs'
import path from 'node:path'
import { createRequire } from 'node:module'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const OUT = path.join(ROOT, 'reviews/wave6/scratch/p2_live_routes.json')
const BASE = 'https://ec391-senegal-app.vercel.app'
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const ROUTES = ['/', '/profile', '/macro', '/trade', '/comparative-advantage', '/value-chains', '/fdi', '/trade-policy', '/case-study', '/answers']

const require = createRequire(path.join(ROOT, 'app/package.json'))
const { chromium } = require('playwright-core')

const browser = await chromium.launch({ executablePath: CHROME, headless: true })
const page = await browser.newPage({ viewport: { width: 1440, height: 900 } })
const result = { base: BASE, checked_at: new Date().toISOString(), pages: [] }

for (const route of ROUTES) {
  const url = BASE + route
  const resp = await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 })
  await page.waitForSelector('h1', { timeout: 30000 })
  const info = await page.evaluate(() => {
    const h1 = document.querySelector('h1')?.textContent?.trim() ?? null
    const heads = [...document.querySelectorAll('h2, h3')]
      .map((h) => {
        const holder = h.id ? h : h.closest('[id]')
        return { tag: h.tagName.toLowerCase(), text: h.textContent.trim(), id: h.id || null, nearest_id: holder ? holder.id : null }
      })
      .filter((h) => h.text.length > 0)
    const cards = document.querySelectorAll('[data-chart-id], .chart-card').length
    return { title: document.title, h1, heads, cards }
  })
  result.pages.push({ route, url, status: resp ? resp.status() : null, ...info })
  console.log(route, resp ? resp.status() : null, '|', info.h1, '|', info.heads.length, 'headings |', info.cards, 'cards')
}

await browser.close()
fs.writeFileSync(OUT, JSON.stringify(result, null, 2))
console.log('wrote', OUT)
