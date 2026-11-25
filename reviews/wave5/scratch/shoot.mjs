// T5.3 grader scratch: screenshot every page at laptop and phone sizes and
// audit the rendered DOM (charts, axis titles, takeaways, sources, From class).
// Usage: node shoot.mjs <baseUrl> <label> [laptop|phone|both] [pages...]
// Writes only under reviews/wave5/screens and reviews/wave5/scratch.
import fs from 'node:fs'
import path from 'node:path'
import { createRequire } from 'node:module'

const require = createRequire('/Users/caydenkhullar/Projects/ec391-senegal-app/app/package.json')
const { chromium } = require('playwright-core')

const [,, baseUrl = 'https://ec391-senegal-app.vercel.app', label = 'live', mode = 'both', ...only] = process.argv
const SCREENS = '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/screens'
const SCRATCH = '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch'
fs.mkdirSync(SCREENS, { recursive: true })

const PAGES = [
  ['home', '/'], ['s1', '/profile'], ['s2', '/macro'], ['s3', '/trade'], ['s4', '/comparative-advantage'],
  ['s5', '/value-chains'], ['s6', '/fdi'], ['s7', '/trade-policy'], ['s9', '/case-study'],
  ['methods', '/methods'], ['promptlog', '/prompt-log'], ['allcharts', '/charts'],
]
const VIEWPORTS = { laptop: { width: 1440, height: 900 }, phone: { width: 390, height: 844 } }
const TILE = { laptop: 2200, phone: 2600 }
const MAX_TILES = 40

const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const browser = await chromium.launch({ executablePath: chrome, headless: true })

async function settle(page) {
  // Scroll through the page so every lazy chart mounts, then wait for all figures to leave 'loading'.
  const h = await page.evaluate(() => document.documentElement.scrollHeight)
  for (let y = 0; y < h; y += 700) {
    await page.evaluate((yy) => window.scrollTo(0, yy), y)
    await page.waitForTimeout(60)
  }
  await page.evaluate(() => window.scrollTo(0, 0))
  const t0 = Date.now()
  while (Date.now() - t0 < 90000) {
    const left = await page.evaluate(() => document.querySelectorAll('figure.chart[data-state="loading"]').length)
    const loadingText = await page.evaluate(() => document.querySelectorAll('.loading-text').length)
    if (left === 0 && loadingText === 0) break
    await page.waitForTimeout(500)
  }
  await page.waitForTimeout(800)
}

async function auditDom(page) {
  return page.evaluate(() => {
    const txt = (el) => (el ? el.textContent.trim() : null)
    const main = document.querySelector('main')
    const mainText = main ? main.innerText : ''
    const figs = [...document.querySelectorAll('figure.chart')].map((f) => {
      const svg = f.querySelector('.main-svg')
      const xt = [...f.querySelectorAll('.g-xtitle text, .xtitle')].map((e) => e.textContent.trim()).filter(Boolean)
      const yt = [...f.querySelectorAll('.g-ytitle text, .ytitle')].map((e) => e.textContent.trim()).filter(Boolean)
      const legend = !!f.querySelector('.legend, .chart-legend')
      const table = f.querySelector('table')
      return {
        id: f.id.replace(/^chart-/, ''),
        state: f.getAttribute('data-state'),
        cls: f.className,
        title: txt(f.querySelector('.chart-title')),
        subtitle: txt(f.querySelector('.chart-subtitle')),
        hasPlot: !!svg,
        xTitles: xt,
        yTitles: yt,
        legend,
        tableRows: table ? table.querySelectorAll('tbody tr').length : 0,
        takeaway: txt(f.querySelector('.chart-takeaway')),
        rank: txt(f.querySelector('.chart-rank')),
        units: txt(f.querySelector('.chart-units')),
        noteLen: (txt(f.querySelector('.chart-note')) || '').length,
        pending: txt(f.querySelector('.chart-pending')),
        sources: [...f.querySelectorAll('.chart-sources a')].map((a) => ({ text: a.textContent.trim(), href: a.href })),
        error: txt(f.querySelector('.chart-error')),
        peerSwitcher: !!f.querySelector('.peer-switcher, details.peer-switcher, [class*="peer"]'),
        yearSlider: !!f.querySelector('[class*="year-slider"], input[type="range"]'),
        height: f.getBoundingClientRect().height,
      }
    })
    const fromClass = [...document.querySelectorAll('aside.from-class')].map((a) => ({
      title: txt(a.querySelector('.from-class-title')),
      items: a.querySelectorAll('li').length,
      concepts: [...a.querySelectorAll('.from-class-concept')].map((e) => e.textContent.trim()),
    }))
    return {
      title: document.title,
      h1: txt(document.querySelector('h1')),
      kicker: txt(document.querySelector('.page-kicker')),
      lead: txt(document.querySelector('.page-lead')),
      toc: [...document.querySelectorAll('.page-toc li a')].map((a) => a.textContent.trim()),
      h2s: [...document.querySelectorAll('main h2')].map((h) => h.textContent.trim()),
      fromClass,
      figures: figs,
      nFigures: figs.length,
      nReady: figs.filter((f) => f.state === 'ready').length,
      nError: figs.filter((f) => f.state === 'error').length,
      nLoading: figs.filter((f) => f.state === 'loading').length,
      pendingClearanceInText: (mainText.match(/\(pending clearance\)/g) || []).length,
      classLinksPathInText: (mainText.match(/config\/class_links\.json/g) || []).length,
      chartIdRefsInText: (mainText.match(/\((?:[^()]*?)(?:s\d|gravity)-[a-z0-9-]+[^()]*\)/g) || []).length,
      emDash: (mainText.match(/—/g) || []).length,
      semicolons: (mainText.match(/;/g) || []).length,
      words: mainText.split(/\s+/).length,
      scrollWidth: document.documentElement.scrollWidth,
      innerWidth: window.innerWidth,
      scrollHeight: document.documentElement.scrollHeight,
      siteError: txt(document.querySelector('.site-error')),
      placeholder: txt(document.querySelector('.placeholder')),
      buildStamp: txt(document.querySelector('.build-stamp')),
      footer: txt(document.querySelector('.site-footer')),
      navItems: [...document.querySelectorAll('nav.site-nav a')].map((a) => a.textContent.trim()),
    }
  })
}

const results = {}
for (const vpName of mode === 'both' ? ['laptop', 'phone'] : [mode]) {
  const vp = VIEWPORTS[vpName]
  const ctx = await browser.newContext({ viewport: vp, deviceScaleFactor: 1, isMobile: vpName === 'phone', hasTouch: vpName === 'phone' })
  const page = await ctx.newPage()
  const consoleErrors = []
  const failed = []
  page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') consoleErrors.push(`${m.type()}: ${m.text().slice(0, 300)}`) })
  page.on('requestfailed', (r) => failed.push(`${r.url()} ${r.failure()?.errorText}`))
  page.on('response', (r) => { if (r.status() >= 400) failed.push(`${r.status()} ${r.url()}`) })
  for (const [key, route] of PAGES) {
    if (only.length && !only.includes(key)) continue
    consoleErrors.length = 0
    failed.length = 0
    const url = baseUrl.replace(/\/$/, '') + route
    const t0 = Date.now()
    try {
      await page.goto(url, { waitUntil: 'networkidle', timeout: 90000 })
    } catch (e) {
      console.log(`goto failed ${url}: ${e.message}`)
    }
    await settle(page)
    const ms = Date.now() - t0
    const dom = await auditDom(page)
    dom.loadMs = ms
    dom.consoleErrors = [...new Set(consoleErrors)].slice(0, 40)
    dom.failedRequests = [...new Set(failed)].slice(0, 40)
    results[`${vpName}:${key}`] = dom
    // Full-page tiles.
    const H = dom.scrollHeight
    const W = vp.width
    let n = 0
    for (let y = 0; y < H && n < MAX_TILES; y += TILE[vpName], n++) {
      const h = Math.min(TILE[vpName], H - y)
      const file = path.join(SCREENS, `${label}-${vpName}-${key}-${String(n).padStart(2, '0')}.png`)
      await page.screenshot({ path: file, fullPage: true, clip: { x: 0, y, width: W, height: h } })
    }
    console.log(`${vpName} ${key}: ${dom.nFigures} figs (${dom.nReady} ready, ${dom.nError} err, ${dom.nLoading} loading), h=${H}, tiles=${n}, ${ms}ms, overflow=${dom.scrollWidth > dom.innerWidth}`)
  }
  await ctx.close()
}
await browser.close()
fs.writeFileSync(path.join(SCRATCH, `dom-${label}.json`), JSON.stringify(results, null, 1))
console.log('done')
