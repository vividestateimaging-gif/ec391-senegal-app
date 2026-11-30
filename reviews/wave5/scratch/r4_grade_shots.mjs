// T5.3 r4 (grade as Ramondo): serve app/dist, open every route in Google Chrome
// at laptop and phone sizes, save screenshots under reviews/wave5/screens/r4_grade_*
// and dump what each chart card renders (axis titles, units, source, takeaway,
// note, rank) to reviews/wave5/scratch/r4_grade_dom.json. Read-only on the app.
//
// Run from anywhere:  node /Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch/r4_grade_shots.mjs
import http from 'node:http'
import fs from 'node:fs'
import path from 'node:path'
import { createRequire } from 'node:module'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const DIST = path.join(ROOT, 'app/dist')
const SCREENS = path.join(ROOT, 'reviews/wave5/screens')
const SCRATCH = path.join(ROOT, 'reviews/wave5/scratch')
const PORT = 4199
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

const require = createRequire(path.join(ROOT, 'app/package.json'))
const { chromium } = require('playwright-core')

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.ico': 'image/x-icon',
  '.woff': 'font/woff',
  '.woff2': 'font/woff2',
  '.md': 'text/markdown; charset=utf-8',
  '.csv': 'text/csv; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
  '.map': 'application/json',
}

function serve() {
  const server = http.createServer((req, res) => {
    try {
      const url = new URL(req.url, `http://localhost:${PORT}`)
      let rel = decodeURIComponent(url.pathname)
      let file = path.normalize(path.join(DIST, rel))
      if (!file.startsWith(DIST)) {
        res.writeHead(403)
        return res.end()
      }
      if (!fs.existsSync(file) || fs.statSync(file).isDirectory()) file = path.join(DIST, 'index.html')
      const ext = path.extname(file).toLowerCase()
      res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' })
      fs.createReadStream(file).pipe(res)
    } catch (e) {
      res.writeHead(500)
      res.end(String(e))
    }
  })
  return new Promise((resolve) => server.listen(PORT, '127.0.0.1', () => resolve(server)))
}

const ROUTES = [
  ['home', '/'],
  ['answers', '/answers'],
  ['s1', '/profile'],
  ['s2', '/macro'],
  ['s3', '/trade'],
  ['s4', '/comparative-advantage'],
  ['s5', '/value-chains'],
  ['s6', '/fdi'],
  ['s7', '/trade-policy'],
  ['s9', '/case-study'],
  ['methods', '/methods'],
  ['promptlog', '/prompt-log'],
  ['charts', '/charts'],
]
const VIEWPORTS = {
  laptop: { width: 1440, height: 900, scale: 1 },
  phone: { width: 390, height: 844, scale: 2 },
}
// Chart cards photographed one by one on the phone too (every card is shot on the laptop).
const PHONE_CARDS = new Set([
  's1-facts-table', 's1-income-timeline', 's2-wgi-radar', 's2-index-ranks', 's2-gdp-levels', 's3-openness',
  's3-top-exports', 's3-export-partners', 'gravity-coefficients', 'gravity-distance-scatter', 's4-rca-heatmap',
  's4-top5-rca', 's5-participation-sen-civ', 's5-rank-table', 's6-inflows-gdp', 's6-rank-table', 's7-tariff-ranks',
  's7-agreements', 's9-export-mix', 's9-what-to-watch', 's9-debt', 's9-monthly-ramp',
])

const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a)

async function settle(page, label) {
  await page.waitForLoadState('networkidle', { timeout: 60000 }).catch(() => log(label, 'networkidle timeout'))
  await page
    .waitForFunction(
      () =>
        document.querySelectorAll('figure.chart[data-state="loading"], .chart-plot[data-plot-state="loading"], .loading-text')
          .length === 0,
      null,
      { timeout: 120000 },
    )
    .catch((e) => log(label, 'settle timeout:', e.message.split('\n')[0]))
  await page.waitForTimeout(700)
}

async function openFolds(page) {
  // Open the "More detail" folds so the cross-check charts draw, and the From class "show more".
  const n = await page.$$eval('details.chart-fold:not([open]) > summary, details.from-class-more:not([open]) > summary, details.page-toc-fold:not([open]) > summary', (els) => {
    els.forEach((s) => s.click())
    return els.length
  })
  return n
}

const PAGE_EXTRACT = () => {
  const t = (el) => (el ? el.textContent.replace(/\s+/g, ' ').trim() : null)
  const main = document.querySelector('main')
  const charts = [...document.querySelectorAll('figure.chart, .chart-error, [class*="chart-error"]')].map((f) => {
    const q = (sel) => t(f.querySelector(sel))
    const all = (sel) => [...f.querySelectorAll(sel)].map((e) => t(e))
    const plot = f.querySelector('.chart-plot')
    const rect = f.getBoundingClientRect()
    const prect = plot ? plot.getBoundingClientRect() : null
    const svgTitles = all('.g-xtitle text, .g-ytitle text, .g-x2title text, .g-y2title text, text.xtitle, text.ytitle')
    const xTitles = all('.g-xtitle text, text.xtitle, .g-x2title text')
    const yTitles = all('.g-ytitle text, text.ytitle, .g-y2title text')
    const cbTitles = all('.cbtitle, .colorbar text.cbtitle')
    const ticks = { x: f.querySelectorAll('.xtick text').length, y: f.querySelectorAll('.ytick text').length }
    const legendSvg = f.querySelectorAll('g.legend .traces').length
    const legendHtml = f.querySelectorAll('.chart-legend li').length
    const table = f.querySelector('table')
    const tcols = table ? [...table.querySelectorAll('thead th')].map((th) => t(th)) : []
    const trows = table ? table.querySelectorAll('tbody tr').length : 0
    const polar = !!f.querySelector('.polarlayer, .angularaxis')
    const typeClass = [...f.classList].find((c) => c.startsWith('chart-type-')) || null
    return {
      id: (f.id || '').replace(/^chart-/, ''),
      classes: f.className,
      type: typeClass ? typeClass.replace('chart-type-', '') : null,
      state: f.dataset ? f.dataset.state : null,
      plotState: plot ? plot.dataset.plotState : null,
      inFold: !!f.closest('details.chart-fold'),
      foldOpen: f.closest('details.chart-fold') ? f.closest('details.chart-fold').open : null,
      questions: q('.chart-questions'),
      title: q('.chart-title'),
      subtitle: q('.chart-subtitle'),
      xTitles,
      yTitles,
      svgTitles,
      cbTitles,
      polar,
      ticks,
      legendSvg,
      legendHtml,
      peerSwitcher: !!f.querySelector('.peer-switcher, [class*="peer-switcher"]'),
      peerSummary: q('.peer-switcher summary, [class*="peer-switcher"] summary'),
      yearSlider: !!f.querySelector('.year-slider, [class*="year-slider"]'),
      keyText: q('.chart-key'),
      takeaway: q('.chart-takeaway'),
      rank: q('.chart-rank'),
      pending: q('.chart-pending'),
      brief: q('.chart-brief'),
      note: q('.chart-note'),
      sources: all('.chart-source'),
      meta: q('.chart-meta'),
      moreLabel: q('.chart-more > summary'),
      tableCaption: q('.table-caption'),
      tableCols: tcols,
      tableRows: trows,
      errorText: q('.chart-plot-status-error') || (f.classList.contains('chart-error') ? t(f) : null),
      height: Math.round(rect.height),
      width: Math.round(rect.width),
      plotWidth: prect ? Math.round(prect.width) : null,
      plotHeight: prect ? Math.round(prect.height) : null,
      ariaLabel: plot ? plot.getAttribute('aria-label') : null,
    }
  })
  const fromClass = [...document.querySelectorAll('aside.from-class')].map((a) => ({
    title: t(a.querySelector('.from-class-title')),
    level: a.querySelector('.from-class-title') ? a.querySelector('.from-class-title').tagName : null,
    items: a.querySelectorAll('li').length,
    shown: a.querySelectorAll(':scope > ul > li').length,
    concepts: [...a.querySelectorAll('.from-class-concept')].map((e) => t(e)),
    meta: [...a.querySelectorAll('.from-class-meta')].map((e) => t(e)),
    top: Math.round(a.getBoundingClientRect().top + window.scrollY),
  }))
  const headings = [...document.querySelectorAll('main h1, main h2, main h3, main h4')]
    .filter((h) => !h.classList.contains('chart-title') && !h.classList.contains('from-class-title'))
    .map((h) => `${h.tagName} ${t(h)}`)
  return {
    docTitle: document.title,
    h1: t(document.querySelector('main h1')),
    kicker: t(document.querySelector('.page-kicker, [class*="kicker"]')),
    lead: t(document.querySelector('.page-lead, [class*="lead"]')),
    toc: [...document.querySelectorAll('.page-toc a, [class*="toc"] a')].map((a) => `${t(a)} -> ${a.getAttribute('href')}`),
    pendingBanner: t(document.querySelector('.pending-banner, [class*="pending-banner"]')),
    sectionBar: [...document.querySelectorAll('.section-bar a, [class*="section-bar"] a')].map((a) => t(a)),
    navLinks: [...document.querySelectorAll('#site-nav a')].map((a) => `${t(a)} -> ${a.getAttribute('href')}`),
    headings,
    fromClass,
    charts,
    folds: [...document.querySelectorAll('details.chart-fold > summary')].map((s) => t(s)),
    footer: t(document.querySelector('.site-footer')),
    scrollWidth: document.documentElement.scrollWidth,
    innerWidth: window.innerWidth,
    scrollHeight: document.documentElement.scrollHeight,
    mainTextLength: main ? main.innerText.length : 0,
    mainText: main ? main.innerText : '',
  }
}

async function run() {
  fs.mkdirSync(SCREENS, { recursive: true })
  const server = await serve()
  log('serving', DIST, 'on', PORT)
  const browser = await chromium.launch({ executablePath: CHROME, headless: true })
  const out = { generated: new Date().toISOString(), pages: {} }
  try {
    for (const [vpName, vp] of Object.entries(VIEWPORTS)) {
      const context = await browser.newContext({
        viewport: { width: vp.width, height: vp.height },
        deviceScaleFactor: vp.scale,
        isMobile: vpName === 'phone',
        hasTouch: vpName === 'phone',
      })
      for (const [key, route] of ROUTES) {
        const label = `${vpName}/${key}`
        const page = await context.newPage()
        const consoleErrors = []
        page.on('console', (m) => {
          if (m.type() === 'error' || m.type() === 'warning') consoleErrors.push(`${m.type()}: ${m.text().slice(0, 300)}`)
        })
        page.on('pageerror', (e) => consoleErrors.push(`pageerror: ${String(e).slice(0, 300)}`))
        try {
          await page.goto(`http://127.0.0.1:${PORT}${route}`, { waitUntil: 'domcontentloaded', timeout: 60000 })
          await settle(page, label)
          // 1. The page as she first sees it (folds closed): top of page, then the whole page.
          await page.screenshot({ path: path.join(SCREENS, `r4_grade_${vpName}_${key}_top.png`) })
          try {
            await page.screenshot({ path: path.join(SCREENS, `r4_grade_${vpName}_${key}_full.png`), fullPage: true })
          } catch (e) {
            log(label, 'fullPage failed:', e.message.split('\n')[0])
          }
          // Laptop: viewport-sized slices of the whole page so text stays legible when read.
          if (vpName === 'laptop') {
            const total = await page.evaluate(() => document.documentElement.scrollHeight)
            const step = vp.height
            const n = Math.min(Math.ceil(total / step), 40)
            for (let i = 0; i < n; i++) {
              await page.evaluate((y) => window.scrollTo(0, y), i * step)
              await page.waitForTimeout(120)
              await page.screenshot({ path: path.join(SCREENS, `r4_grade_${vpName}_${key}_slice${String(i).padStart(2, '0')}.png`) })
            }
            await page.evaluate(() => window.scrollTo(0, 0))
          }
          // 2. Open folds so every chart draws, then extract the DOM.
          const opened = await openFolds(page)
          if (opened) await settle(page, label + ' (folds)')
          const data = await page.evaluate(PAGE_EXTRACT)
          data.consoleErrors = consoleErrors
          data.foldsOpened = opened
          out.pages[label] = data
          fs.writeFileSync(path.join(SCRATCH, `r4_grade_text_${vpName}_${key}.txt`), data.mainText)
          delete data.mainText
          log(label, `charts=${data.charts.length} fromClass=${data.fromClass.length} h=${data.scrollHeight} sw=${data.scrollWidth} errs=${consoleErrors.length}`)
          // 3. Chart cards one by one.
          const ids = data.charts.map((c) => c.id).filter(Boolean)
          for (const id of ids) {
            if (vpName === 'phone' && !PHONE_CARDS.has(id)) continue
            const loc = page.locator(`#chart-${id}`).first()
            try {
              await loc.scrollIntoViewIfNeeded({ timeout: 5000 })
              await page.waitForTimeout(150)
              await loc.screenshot({ path: path.join(SCREENS, `r4_grade_${vpName}_card_${id}.png`), timeout: 15000 })
            } catch (e) {
              log(label, 'card shot failed', id, e.message.split('\n')[0])
            }
          }
          // 4. One example of the opened Note/sources fold, and the phone menu.
          if (key === 's3') {
            const more = page.locator('#chart-s3-openness details.chart-more > summary').first()
            if (await more.count()) {
              await more.click()
              await page.waitForTimeout(300)
              await page.locator('#chart-s3-openness').first().screenshot({ path: path.join(SCREENS, `r4_grade_${vpName}_card_s3-openness_open.png`) })
            }
          }
          if (vpName === 'phone' && key === 'home') {
            await page.evaluate(() => window.scrollTo(0, 0))
            const btn = page.locator('.menu-toggle').first()
            if (await btn.count()) {
              await btn.click()
              await page.waitForTimeout(400)
              await page.screenshot({ path: path.join(SCREENS, `r4_grade_${vpName}_home_menu.png`) })
            }
          }
        } catch (e) {
          log(label, 'FAILED:', e.message.split('\n')[0])
          out.pages[label] = { error: String(e), consoleErrors }
        } finally {
          await page.close()
        }
        fs.writeFileSync(path.join(SCRATCH, 'r4_grade_dom.json'), JSON.stringify(out, null, 1))
      }
      await context.close()
    }
  } finally {
    await browser.close()
    server.close()
    log('done, server closed')
  }
}

run().catch((e) => {
  console.error(e)
  process.exit(1)
})
