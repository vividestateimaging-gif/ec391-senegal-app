// Probe one chart at one phone width in the BUILT site: boxes of the figure,
// the plot div, the svg and the x-axis title lines, what element sits under
// the last title line, and two screenshots (element and page clip).
// Scratch tool for F-20261125-19, not a test.
//
// Run from the repo root after `npm --prefix app run build`:
//   node reviews/fix/scratch/F-20261125-19/probe_bottom.mjs <page> <chart id> <width>
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const APP = path.resolve(HERE, '..', '..', '..', '..', 'app')
const [pagePath = '/trade-policy', id = 's7-ntm-chapters', width = '320'] = process.argv.slice(2)
const { chromium } = await import(pathToFileURL(path.join(APP, 'node_modules', 'playwright-core', 'index.mjs')).href)
const { preview } = await import(pathToFileURL(path.join(APP, 'node_modules', 'vite', 'dist', 'node', 'index.js')).href)
const chrome = [process.env.CHROME_PATH, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].find((p) => p && fs.existsSync(p))
const PORT = 4204
const server = await preview({ root: APP, logLevel: 'warn', preview: { port: PORT, strictPort: true, host: '127.0.0.1' } })
const browser = await chromium.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] })
try {
  const context = await browser.newContext({ viewport: { width: Number(width), height: 640 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true })
  const page = await context.newPage()
  await page.goto(`http://127.0.0.1:${PORT}${pagePath}`)
  await page.waitForFunction(
    () => [...document.querySelectorAll('figure.chart')].every((f) => f.dataset.state === 'ready' || f.dataset.state === 'error'),
    null,
    { timeout: 180000 },
  )
  await page.addStyleTag({ content: '.site-header { position: static !important; }' })
  await page.waitForTimeout(1500)
  await page.evaluate((cid) => document.getElementById(`chart-${cid}`)?.scrollIntoView({ block: 'start' }), id)
  await page.waitForTimeout(800)
  const info = await page.evaluate((cid) => {
    const r = (e) => {
      const q = e.getBoundingClientRect()
      return { t: +q.top.toFixed(1), b: +q.bottom.toFixed(1), h: +q.height.toFixed(1), l: +q.left.toFixed(1), w: +q.width.toFixed(1) }
    }
    const fig = document.getElementById(`chart-${cid}`)
    const plot = fig.querySelector('.js-plotly-plot')
    const svgs = [...plot.querySelectorAll('svg.main-svg')]
    const title = plot.querySelector('.g-xtitle text')
    const lines = [...title.querySelectorAll('tspan.line')].map((s) => ({ text: s.textContent, ...r(s) }))
    const last = lines[lines.length - 1]
    // Scroll so the last line is on screen, then ask what is drawn there.
    window.scrollBy(0, last.t - 300)
    const again = title.querySelectorAll('tspan.line')[lines.length - 1].getBoundingClientRect()
    const hit = document.elementFromPoint(again.left + again.width / 2, again.top + again.height / 2)
    const clipped = []
    for (let e = plot; e && e !== document.body; e = e.parentElement) {
      const cs = getComputedStyle(e)
      if (cs.overflow !== 'visible' || cs.maxHeight !== 'none') clipped.push(`${e.tagName.toLowerCase()}.${[...e.classList].join('.')} overflow ${cs.overflow} max-height ${cs.maxHeight} height ${cs.height}`)
    }
    return {
      figure: r(fig),
      wrap: r(plot.parentElement),
      plotDiv: r(plot),
      svgs: svgs.map(r),
      svgAttrH: svgs.map((s) => s.getAttribute('height')),
      layoutHeight: plot._fullLayout.height,
      lines,
      hitAtLastLine: hit ? `${hit.tagName.toLowerCase()}.${hit.getAttribute('class') ?? ''}` : null,
      ancestorsClipping: clipped,
    }
  }, id)
  console.log(JSON.stringify(info, null, 1))
  const box = await page.locator(`#chart-${id} .js-plotly-plot`).boundingBox()
  await page.screenshot({ path: path.join(HERE, 'shots', `probe-${width}-${id}-pageclip.png`), clip: box, fullPage: true })
  await page.locator(`#chart-${id} .js-plotly-plot`).screenshot({ path: path.join(HERE, 'shots', `probe-${width}-${id}-element.png`) })
  console.log('saved shots/probe-*.png')
} finally {
  await browser.close()
  await new Promise((r) => server.httpServer.close(r))
}
