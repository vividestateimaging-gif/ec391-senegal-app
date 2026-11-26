// Screenshots of harness.html (scratch design check for F-20261125-16, not a test).
// Run from the repo root:  node reviews/fix/scratch/F-20261125-16/shoot_harness.mjs
// Writes harness.built.html and shots/harness-*.png next to this file, and
// prints each case's value-axis range and the bar labels Plotly drew.
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const ROOT = path.resolve(HERE, '..', '..', '..', '..')
const APP = path.join(ROOT, 'app')
const { chromium } = await import(pathToFileURL(path.join(APP, 'node_modules', 'playwright-core', 'index.mjs')).href)

const plotly = pathToFileURL(path.join(APP, 'node_modules', 'plotly.js-dist-min', 'plotly.min.js')).href
const html = fs.readFileSync(path.join(HERE, 'harness.html'), 'utf8').replace('PLOTLY_SRC', plotly)
const built = path.join(HERE, 'harness.built.html')
fs.writeFileSync(built, html)
const shots = path.join(HERE, 'shots')
fs.mkdirSync(shots, { recursive: true })

const chrome = [process.env.CHROME_PATH, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].find((p) => p && fs.existsSync(p))
const browser = await chromium.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox', '--allow-file-access-from-files'] })
try {
  const page = await browser.newPage({ viewport: { width: 1600, height: 1200 }, deviceScaleFactor: 2 })
  const errors = []
  page.on('console', (m) => m.type() === 'error' && errors.push(m.text()))
  page.on('pageerror', (e) => errors.push(String(e)))
  await page.goto(pathToFileURL(built).href)
  await page.waitForFunction(() => window.HARNESS_READY === true, null, { timeout: 60000 })
  await page.waitForTimeout(500)
  const info = await page.evaluate(() =>
    [...document.querySelectorAll('.case')].map((box) => {
      const plot = box.querySelector('.js-plotly-plot')
      const fl = plot._fullLayout
      const valueAxis = fl.barmode && plot.data[0].orientation === 'h' ? fl.xaxis : fl.yaxis
      const labels = [...plot.querySelectorAll('text.bartext')].map((t) => {
        const r = t.getBoundingClientRect()
        return `${t.textContent}@(${Math.round(r.x - plot.getBoundingClientRect().x)},${Math.round(r.y - plot.getBoundingClientRect().y)}) fill=${t.style.fill}`
      })
      const zeroPaths = [...plot.querySelectorAll('g.point path')].filter((p) => {
        const d = p.getAttribute('d') || ''
        return d !== 'M0,0Z' && /^M[\d.]+,[\d.]+V[\d.]+H[\d.]+V[\d.]+Z$/.test(d)
      }).length
      return { title: box.querySelector('h4').textContent, range: valueAxis.range.map((v) => Math.round(v * 1000) / 1000), labels, drawnPaths: zeroPaths }
    }),
  )
  for (const c of info) console.log(`${c.title}\n   value range ${JSON.stringify(c.range)}  labels: ${c.labels.join(' | ') || 'none'}`)
  const boxes = await page.locator('.case').all()
  for (let i = 0; i < boxes.length; i++) {
    const name = info[i].title.replace(/[^a-z0-9]+/gi, '-').replace(/^-|-$/g, '').toLowerCase()
    await boxes[i].screenshot({ path: path.join(shots, `harness-${String(i).padStart(2, '0')}-${name}.png`) })
  }
  console.log(`console errors: ${errors.length ? errors.join(' || ') : 'none'}`)
} finally {
  await browser.close()
}
