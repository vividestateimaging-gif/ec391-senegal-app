// Measure every axis title of every chart in the BUILT site against the
// chart's svg, at one screen size. Scratch tool for F-20261125-19, not a test.
//
// Run from the repo root after `npm --prefix app run build`:
//   node reviews/fix/scratch/F-20261125-19/measure_titles.mjs <label> <phone|phone360|phone320|desktop>
// Writes titles-<label>-<size>.json next to this file and prints every title
// that runs past an edge of its svg (by more than half a pixel), with the
// title text as drawn, the chart file's own axis text, and the overflow on
// each side in CSS pixels.
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const ROOT = path.resolve(HERE, '..', '..', '..', '..')
const APP = path.join(ROOT, 'app')
const [label, size = 'phone'] = process.argv.slice(2)
if (!label) {
  console.error('Give a label and a size, for example: before phone')
  process.exit(2)
}
const VIEWPORTS = {
  desktop: { viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 },
  phone: { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true },
  phone360: { viewport: { width: 360, height: 800 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true },
  phone320: { viewport: { width: 320, height: 640 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true },
  wide640: { viewport: { width: 640, height: 900 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true },
}
if (!VIEWPORTS[size]) {
  console.error(`Unknown size ${size}`)
  process.exit(2)
}
const { chromium } = await import(pathToFileURL(path.join(APP, 'node_modules', 'playwright-core', 'index.mjs')).href)
const { preview } = await import(pathToFileURL(path.join(APP, 'node_modules', 'vite', 'dist', 'node', 'index.js')).href)

const PAGES = ['/', '/profile', '/macro', '/trade', '/comparative-advantage', '/value-chains', '/fdi', '/trade-policy', '/case-study']
const PORT = 4201
const BASE = `http://127.0.0.1:${PORT}`
const chrome = [process.env.CHROME_PATH, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].find((p) => p && fs.existsSync(p))
const charts = Object.fromEntries(
  fs
    .readdirSync(path.join(ROOT, 'charts'))
    .filter((f) => f.endsWith('.json'))
    .map((f) => JSON.parse(fs.readFileSync(path.join(ROOT, 'charts', f), 'utf8')))
    .map((c) => [c.id, c]),
)

const server = await preview({ root: APP, logLevel: 'warn', preview: { port: PORT, strictPort: true, host: '127.0.0.1' } })
const browser = await chromium.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] })
const out = {}
const errors = []
try {
  const context = await browser.newContext(VIEWPORTS[size])
  context.setDefaultTimeout(180000)
  context.setDefaultNavigationTimeout(180000)
  const page = await context.newPage()
  page.on('console', (m) => m.type() === 'error' && errors.push(`${page.url()}: ${m.text()}`))
  page.on('pageerror', (e) => errors.push(`${page.url()}: ${String(e)}`))
  for (const p of PAGES) {
    await page.goto(`${BASE}${p}`)
    await page.waitForSelector('figure.chart')
    await page.waitForFunction(
      () => [...document.querySelectorAll('figure.chart')].every((f) => f.dataset.state === 'ready' || f.dataset.state === 'error'),
      null,
      { timeout: 180000 },
    )
    await page.waitForTimeout(500)
    const figs = await page.evaluate(() =>
      [...document.querySelectorAll('figure.chart')].map((f) => {
        const plot = f.querySelector('.js-plotly-plot')
        if (!plot) return { id: f.id.replace(/^chart-/, ''), plot: false }
        const svg = plot.querySelector('.main-svg').getBoundingClientRect()
        const area = plot.querySelector('.nsewdrag')?.getBoundingClientRect() ?? null
        const titles = [...plot.querySelectorAll('.infolayer g[class^="g-"][class$="title"]')]
          .filter((g) => !g.classList.contains('g-gtitle'))
          .map((g) => {
            const t = g.querySelector('text')
            if (!t || !t.textContent) return null
            const r = t.getBoundingClientRect()
            return {
              axis: g.getAttribute('class'),
              text: t.textContent,
              lines: t.querySelectorAll('tspan.line').length || 1,
              fontSize: getComputedStyle(t).fontSize,
              box: { l: +r.left.toFixed(1), r: +r.right.toFixed(1), t: +r.top.toFixed(1), b: +r.bottom.toFixed(1), w: +r.width.toFixed(1) },
              over: {
                left: +(svg.left - r.left).toFixed(1),
                right: +(r.right - svg.right).toFixed(1),
                top: +(svg.top - r.top).toFixed(1),
                bottom: +(r.bottom - svg.bottom).toFixed(1),
              },
            }
          })
          .filter(Boolean)
        // Tick labels: the worst overflow of any tick label on each side, per axis.
        const ticks = {}
        for (const [axis, sel] of [['x', 'g.xtick text'], ['y', 'g.ytick text']]) {
          const worst = { left: -1e9, right: -1e9, top: -1e9, bottom: -1e9, longest: 0 }
          for (const t of plot.querySelectorAll(sel)) {
            const r = t.getBoundingClientRect()
            if (!r.width) continue
            worst.left = Math.max(worst.left, +(svg.left - r.left).toFixed(1))
            worst.right = Math.max(worst.right, +(r.right - svg.right).toFixed(1))
            worst.top = Math.max(worst.top, +(svg.top - r.top).toFixed(1))
            worst.bottom = Math.max(worst.bottom, +(r.bottom - svg.bottom).toFixed(1))
            worst.longest = Math.max(worst.longest, +r.width.toFixed(1))
          }
          ticks[axis] = worst
        }
        // Collisions: neighboring tick labels of one axis, and the y-axis title against the y tick labels.
        const boxes = (sel) =>
          [...plot.querySelectorAll(sel)].map((t) => t.getBoundingClientRect()).filter((r) => r.width > 0)
        const cross = (a, b) => Math.min(a.right, b.right) - Math.max(a.left, b.left) > 1 && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 1
        const collide = (list) => {
          let n = 0
          for (let i = 0; i < list.length; i++) for (let j = i + 1; j < list.length; j++) if (cross(list[i], list[j])) n++
          return n
        }
        const yTitleBox = plot.querySelector('.infolayer .g-ytitle text')?.getBoundingClientRect() ?? null
        const yTickBoxes = boxes('g.ytick text')
        const xTitleBox = plot.querySelector('.infolayer .g-xtitle text')?.getBoundingClientRect() ?? null
        const xTickBoxes = boxes('g.xtick text')
        const collisions = {
          yTicks: collide(yTickBoxes),
          xTicks: collide(xTickBoxes),
          yTitleOnTicks: yTitleBox ? yTickBoxes.filter((b) => cross(b, yTitleBox)).length : 0,
          xTitleOnTicks: xTitleBox ? xTickBoxes.filter((b) => cross(b, xTitleBox)).length : 0,
        }
        const xTickAngles = [...plot.querySelectorAll('g.xtick text')]
          .map((t) => /rotate\((-?[\d.]+)/.exec(t.getAttribute('transform') ?? '')?.[1])
          .filter((a) => a !== undefined && Math.abs(Number(a)) > 0.5).length
        return {
          id: f.id.replace(/^chart-/, ''),
          plot: true,
          ticks,
          collisions,
          xTickAngles,
          height: +plot.getBoundingClientRect().height.toFixed(1),
          orientation: plot.data.find((t) => t.type === 'bar')?.orientation ?? null,
          traceType: plot.data[0]?.type ?? null,
          svg: { l: +svg.left.toFixed(1), r: +svg.right.toFixed(1), w: +svg.width.toFixed(1), h: +svg.height.toFixed(1) },
          area: area ? { l: +area.left.toFixed(1), r: +area.right.toFixed(1), w: +area.width.toFixed(1), h: +area.height.toFixed(1) } : null,
          margin: plot._fullLayout?._size ? { l: plot._fullLayout._size.l, r: plot._fullLayout._size.r, t: plot._fullLayout._size.t, b: plot._fullLayout._size.b } : null,
          titles,
        }
      }),
    )
    for (const f of figs) out[`${p} ${f.id}`] = f
    console.log(`${size} ${p}: ${figs.length} charts`)
  }
  await context.close()
} finally {
  await browser.close()
  await new Promise((r) => server.httpServer.close(r))
}

const squash = (s) => String(s ?? '').replace(/\s+/g, '')
const lines = []
let clipped = 0
let views = 0
let titleCount = 0
for (const [key, f] of Object.entries(out)) {
  if (!f.plot) continue
  views++
  const c = charts[f.id]
  for (const t of f.titles) {
    titleCount++
    const worst = Math.max(t.over.left, t.over.right, t.over.top, t.over.bottom)
    // Horizontal bars put the chart's y_label (the values) on the x axis.
    const flip = f.orientation === 'h'
    const own = t.axis.startsWith('g-x') ? (flip ? c?.y_label : c?.x_label) : t.axis.startsWith('g-y') ? (flip ? c?.x_label : c?.y_label) : null
    const sameText = own == null ? null : squash(own) === squash(t.text)
    t.ownText = own ?? null
    t.sameText = sameText
    if (worst > 0.5) {
      clipped++
      lines.push(
        `CLIPPED ${key} [${c?.type}${f.orientation === 'h' ? ', horizontal' : ''}] ${t.axis} "${t.text}" (${t.lines} line(s), ${t.fontSize}, ${t.box.w}px) over ${JSON.stringify(t.over)} svg ${f.svg.w}px plot area ${f.area?.l - f.svg.l}..${f.area?.r - f.svg.l}`,
      )
    }
    if (sameText === false) lines.push(`TEXT DIFFERS ${key} ${t.axis}: drawn "${t.text}" vs file "${own}"`)
  }
  for (const [axis, w] of Object.entries(f.ticks ?? {})) {
    const worst = Math.max(w.left, w.right, w.top, w.bottom)
    if (worst > 0.5) lines.push(`TICKS CUT ${key} ${axis} axis tick labels over ${JSON.stringify(w)}`)
  }
  const col = f.collisions ?? {}
  if (Object.values(col).some((n) => n > 0)) lines.push(`COLLISION ${key} ${JSON.stringify(col)}`)
  if (f.xTickAngles > 0) lines.push(`ROTATED X TICKS ${key} (${f.xTickAngles} labels turned sideways)`)
}
lines.unshift(`${size}: ${views} plotted chart views, ${titleCount} axis titles, ${clipped} run past an edge of the svg`)
const file = path.join(HERE, `titles-${label}-${size}.json`)
fs.writeFileSync(file, JSON.stringify(out, null, 1))
const report = lines.join('\n')
fs.writeFileSync(path.join(HERE, `titles-${label}-${size}.txt`), report + '\n')
console.log(report)
console.log(`wrote ${path.relative(ROOT, file)}`)
console.log(`console errors: ${errors.length ? errors.join(' || ') : 'none'}`)
