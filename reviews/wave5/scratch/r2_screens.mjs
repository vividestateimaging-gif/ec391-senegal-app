// T5.3-r2 screenshot script. Starts vite preview on app/dist, opens every page in
// Google Chrome at laptop and phone sizes, scrolls to render every Plotly chart,
// saves segmented full-page screenshots to reviews/wave5/screens/r2_*.png.
import { createRequire } from 'node:module'
import { spawn } from 'node:child_process'
import { mkdirSync, writeFileSync } from 'node:fs'
import { setTimeout as sleep } from 'node:timers/promises'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const APP = `${ROOT}/app`
const OUT = `${ROOT}/reviews/wave5/screens`
const require = createRequire(`${APP}/package.json`)
const { chromium } = require('playwright-core')

const PORT = 4179
const BASE = `http://localhost:${PORT}`
const PAGES = [
  ['home', '/'],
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
const SIZES = {
  laptop: { width: 1440, height: 900 },
  phone: { width: 390, height: 844, isMobile: true, hasTouch: true, deviceScaleFactor: 2 },
}
const only = process.argv[2] ? process.argv[2].split(',') : null
const SEG = 5000

mkdirSync(OUT, { recursive: true })

const server = spawn('npm', ['run', 'preview', '--', '--port', String(PORT), '--strictPort'], {
  cwd: APP,
  stdio: ['ignore', 'pipe', 'pipe'],
})
let serverLog = ''
server.stdout.on('data', (d) => (serverLog += d))
server.stderr.on('data', (d) => (serverLog += d))

async function waitForServer() {
  for (let i = 0; i < 60; i++) {
    try {
      const r = await fetch(BASE + '/')
      if (r.ok) return
    } catch {}
    await sleep(500)
  }
  throw new Error('preview server did not start:\n' + serverLog)
}

const report = []
try {
  await waitForServer()
  const browser = await chromium.launch({
    executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    headless: true,
  })
  for (const [sizeName, viewport] of Object.entries(SIZES)) {
    const context = await browser.newContext({ viewport: { width: viewport.width, height: viewport.height }, isMobile: !!viewport.isMobile, hasTouch: !!viewport.hasTouch, deviceScaleFactor: viewport.deviceScaleFactor || 1 })
    for (const [name, path] of PAGES) {
      if (only && !only.includes(name)) continue
      const page = await context.newPage()
      const errors = []
      page.on('pageerror', (e) => errors.push('pageerror: ' + e.message))
      page.on('console', (m) => { if (m.type() === 'error') errors.push('console: ' + m.text()) })
      await page.goto(BASE + path, { waitUntil: 'networkidle', timeout: 60000 })
      await sleep(1000)
      // scroll through the page so lazy charts render
      const total = await page.evaluate(() => document.documentElement.scrollHeight)
      for (let y = 0; y < total + viewport.height; y += Math.floor(viewport.height * 0.8)) {
        await page.evaluate((yy) => window.scrollTo(0, yy), y)
        await sleep(120)
      }
      await sleep(1500)
      await page.evaluate(() => window.scrollTo(0, 0))
      await sleep(500)
      const height = await page.evaluate(() => document.documentElement.scrollHeight)
      const plots = await page.locator('.js-plotly-plot').count()
      const fromClass = await page.getByText(/from class/i).count()
      const text = await page.evaluate(() => document.body.innerText)
      writeFileSync(`${OUT}/r2_${name}_${sizeName}.txt`, text)
      let seg = 0
      for (let y = 0; y < height; y += SEG) {
        const h = Math.min(SEG, height - y)
        await page.screenshot({ path: `${OUT}/r2_${name}_${sizeName}_${String(seg).padStart(2, '0')}.png`, fullPage: true, clip: { x: 0, y, width: viewport.width, height: h } })
        seg++
      }
      report.push({ name, sizeName, path, height, segments: seg, plots, fromClass, errors: errors.slice(0, 5) })
      console.log(`${name} ${sizeName}: height=${height} segs=${seg} plots=${plots} fromClass=${fromClass} errors=${errors.length}`)
      await page.close()
    }
    await context.close()
  }
  await browser.close()
} finally {
  server.kill()
}
writeFileSync(`${OUT}/r2_report.json`, JSON.stringify(report, null, 2))
console.log('done')
