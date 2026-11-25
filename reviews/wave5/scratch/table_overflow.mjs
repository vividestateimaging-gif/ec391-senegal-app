// T5.3 grader scratch: find tables that are wider than their container (clipped or side-scrolling)
// on every page at laptop and phone sizes. Usage: node table_overflow.mjs <baseUrl>
import { createRequire } from 'node:module'

const require = createRequire('/Users/caydenkhullar/Projects/ec391-senegal-app/app/package.json')
const { chromium } = require('playwright-core')

const baseUrl = (process.argv[2] || 'http://localhost:4173').replace(/\/$/, '')
const PAGES = [
  ['home', '/'], ['s1', '/profile'], ['s2', '/macro'], ['s3', '/trade'], ['s4', '/comparative-advantage'],
  ['s5', '/value-chains'], ['s6', '/fdi'], ['s7', '/trade-policy'], ['s9', '/case-study'], ['methods', '/methods'],
]
const VIEWPORTS = { laptop: { width: 1440, height: 900 }, phone: { width: 390, height: 844 } }
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const browser = await chromium.launch({ executablePath: chrome, headless: true })

for (const [vpName, vp] of Object.entries(VIEWPORTS)) {
  const ctx = await browser.newContext({ viewport: vp, deviceScaleFactor: 1, isMobile: vpName === 'phone', hasTouch: vpName === 'phone' })
  const page = await ctx.newPage()
  for (const [key, route] of PAGES) {
    await page.goto(baseUrl + route, { waitUntil: 'networkidle', timeout: 90000 })
    const h = await page.evaluate(() => document.documentElement.scrollHeight)
    for (let y = 0; y < h; y += 900) {
      await page.evaluate((yy) => window.scrollTo(0, yy), y)
      await page.waitForTimeout(40)
    }
    const t0 = Date.now()
    while (Date.now() - t0 < 60000) {
      const left = await page.evaluate(() => document.querySelectorAll('figure.chart[data-state="loading"]').length)
      if (left === 0) break
      await page.waitForTimeout(400)
    }
    const rows = await page.evaluate(() => {
      const main = document.querySelector('main')
      const mainRight = main.getBoundingClientRect().right
      const out = []
      document.querySelectorAll('main table').forEach((t, i) => {
        const r = t.getBoundingClientRect()
        const parent = t.parentElement
        const pr = parent.getBoundingClientRect()
        const fig = t.closest('figure.chart')
        const ov = getComputedStyle(parent).overflowX
        const wider = r.width > pr.width + 1 || r.right > mainRight + 1
        if (wider) {
          out.push({
            i,
            where: fig ? `chart ${fig.id.replace(/^chart-/, '')}` : 'page text',
            firstHeader: (t.querySelector('th') || t.querySelector('td'))?.textContent.trim().slice(0, 40),
            tableW: Math.round(r.width), parentW: Math.round(pr.width), mainRight: Math.round(mainRight), right: Math.round(r.right),
            parentOverflowX: ov, parentScrollable: parent.scrollWidth > parent.clientWidth + 1,
          })
        }
      })
      return out
    })
    console.log(`${vpName} ${key}: ${rows.length} table(s) wider than container`)
    for (const r of rows) console.log(`   #${r.i} ${r.where} | first cell "${r.firstHeader}" | table ${r.tableW}px vs container ${r.parentW}px | right edge ${r.right} vs main ${r.mainRight} | parent overflow-x=${r.parentOverflowX} scrollable=${r.parentScrollable}`)
  }
  await ctx.close()
}
await browser.close()
