// D-BUILD helper: serves the design worktree's app/dist read-only and checks
// the interactive parts by eye and by number (not a test, the render test is).
// Usage: node reviews/design/scratch/D-BUILD/probe.mjs <what> [--port=4691]
//   what: nav | answers | home | promptlog | folds
// Screenshots go to reviews/design/scratch/D-BUILD/probe/.
import fs from 'node:fs'
import http from 'node:http'
import path from 'node:path'
import { createRequire } from 'node:module'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const APP = path.join(ROOT, '.worktrees/design/app')
const DIST = path.join(APP, 'dist')
const OUT = path.join(ROOT, 'reviews/design/scratch/D-BUILD/probe')
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const require = createRequire(path.join(APP, 'package.json'))
const { chromium } = require('playwright-core')
const what = process.argv[2] || 'nav'
const PORT = Number((process.argv.find((a) => a.startsWith('--port=')) || '--port=4691').slice(7))
const BASE = `http://127.0.0.1:${PORT}`
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.md': 'text/markdown; charset=utf-8', '.csv': 'text/csv; charset=utf-8' }

const server = http.createServer((req, res) => {
  const url = decodeURIComponent((req.url || '/').split('?')[0])
  let file = path.join(DIST, url)
  if (!file.startsWith(DIST)) { res.writeHead(403); res.end(); return }
  if (!fs.existsSync(file) || fs.statSync(file).isDirectory()) {
    if (path.extname(url)) { res.writeHead(404); res.end('not found'); return }
    file = path.join(DIST, 'index.html')
  }
  res.writeHead(200, { 'Content-Type': MIME[path.extname(file)] || 'application/octet-stream' })
  fs.createReadStream(file).pipe(res)
})

const DESKTOP = { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 }
const PHONE = { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }

async function open(browser, opts, url) {
  const ctx = await browser.newContext(opts)
  ctx.setDefaultTimeout(90000)
  const page = await ctx.newPage()
  const errors = []
  page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text().slice(0, 200)) })
  page.on('pageerror', (e) => errors.push(String(e).slice(0, 200)))
  await page.goto(`${BASE}${url}`, { waitUntil: 'networkidle' })
  await page.waitForFunction(() => [...document.querySelectorAll('figure.chart')].every((f) => f.dataset.state === 'ready' || f.dataset.state === 'error'), null, { timeout: 120000 })
  await page.waitForTimeout(800)
  return { ctx, page, errors }
}

const current = (page) => page.evaluate(() => ({
  nav: document.querySelector('.nav-sections a[aria-current="location"]')?.textContent ?? null,
  bar: document.querySelector('.section-bar-current')?.textContent ?? null,
}))

async function nav(browser) {
  {
    const { ctx, page, errors } = await open(browser, DESKTOP, '/case-study#limits')
    await page.waitForTimeout(1500)
    console.log('desktop /case-study#limits current:', JSON.stringify(await current(page)))
    await page.locator('#chart-s3-export-partners').count()
    await ctx.close()
    if (errors.length) console.log('console errors:', errors.join(' || '))
  }
  {
    const { ctx, page, errors } = await open(browser, DESKTOP, '/trade')
    console.log('desktop /trade at top:', JSON.stringify(await current(page)))
    await page.locator('#chart-s3-export-partners').evaluate((e) => e.scrollIntoView({ block: 'start' }))
    await page.waitForTimeout(600)
    console.log('desktop /trade at s3-export-partners:', JSON.stringify(await current(page)))
    await page.screenshot({ path: path.join(OUT, 'nav-desktop-trade-34.png') })
    await page.locator('#gravity').evaluate((e) => e.scrollIntoView({ block: 'start' }))
    await page.waitForTimeout(600)
    console.log('desktop /trade at gravity:', JSON.stringify(await current(page)))
    await page.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight))
    await page.waitForTimeout(600)
    console.log('desktop /trade at the bottom:', JSON.stringify(await current(page)))
    await page.screenshot({ path: path.join(OUT, 'nav-desktop-trade-bottom.png') })
    if (errors.length) console.log('console errors:', errors.join(' || '))
    await ctx.close()
  }
  {
    const { ctx, page, errors } = await open(browser, PHONE, '/trade')
    await page.screenshot({ path: path.join(OUT, 'nav-phone-trade-top.png') })
    await page.locator('#chart-s3-export-partners').evaluate((e) => e.scrollIntoView({ block: 'start' }))
    await page.waitForTimeout(600)
    console.log('phone /trade at s3-export-partners:', JSON.stringify(await current(page)))
    await page.screenshot({ path: path.join(OUT, 'nav-phone-trade-34.png') })
    await page.locator('.section-bar-toggle').click()
    await page.waitForTimeout(300)
    await page.screenshot({ path: path.join(OUT, 'nav-phone-trade-list.png') })
    await page.locator('#section-bar-list a', { hasText: '3.6' }).click()
    await page.waitForTimeout(1500)
    const h = await page.evaluate(() => {
      const el = document.getElementById('3-6-twenty-years-toward-commodities-manufacturing-or-services')
      return el ? Math.round(el.getBoundingClientRect().top) : null
    })
    console.log('phone after choosing 3.6: heading top', h, 'list open', await page.locator('#section-bar-list').isVisible(), JSON.stringify(await current(page)))
    await page.screenshot({ path: path.join(OUT, 'nav-phone-trade-36.png') })
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth)
    console.log('phone overflow', overflow)
    await page.locator('.menu-toggle').click()
    await page.waitForTimeout(300)
    await page.screenshot({ path: path.join(OUT, 'nav-phone-menu.png') })
    if (errors.length) console.log('console errors:', errors.join(' || '))
    await ctx.close()
  }
}

async function shots(browser, list) {
  for (const [name, opts, url, action] of list) {
    const { ctx, page, errors } = await open(browser, opts, url)
    if (action) await action(page)
    await page.screenshot({ path: path.join(OUT, `${name}.png`), fullPage: false })
    console.log(`${name}: height ${await page.evaluate(() => document.documentElement.scrollHeight)}${errors.length ? ` errors: ${errors.join(' || ')}` : ''}`)
    await ctx.close()
  }
}

async function main() {
  fs.mkdirSync(OUT, { recursive: true })
  await new Promise((r) => server.listen(PORT, '127.0.0.1', r))
  const browser = await chromium.launch({ executablePath: CHROME, headless: true })
  try {
    if (what === 'nav') await nav(browser)
    if (what === 'answers') await shots(browser, [['answers-desktop', DESKTOP, '/answers'], ['answers-phone', PHONE, '/answers']])
    if (what === 'home') await shots(browser, [['home-desktop', DESKTOP, '/'], ['home-phone', PHONE, '/']])
    if (what === 'promptlog') await shots(browser, [['promptlog-desktop', DESKTOP, '/prompt-log'], ['promptlog-phone', PHONE, '/prompt-log']])
  } finally {
    await browser.close()
    server.close()
  }
}
main().catch((e) => { console.error(e); server.close(); process.exit(1) })
