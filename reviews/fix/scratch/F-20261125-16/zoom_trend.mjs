// Zoomed screenshot of s6-stock-source-trend, 2011 to 2014 near zero, in the
// BUILT site (scratch check for F-20261125-16, not a test).
// Run from the repo root:  node reviews/fix/scratch/F-20261125-16/zoom_trend.mjs <label>
// Saves shots/<label>-zoom-s6-stock-source-trend.png and prints, for each
// trace, the marker size Plotly was given at 2011, 2012 and 2014.
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const APP = path.resolve(HERE, '..', '..', '..', '..', 'app')
const label = process.argv[2] ?? 'after'
const { chromium } = await import(pathToFileURL(path.join(APP, 'node_modules', 'playwright-core', 'index.mjs')).href)
const { preview } = await import(pathToFileURL(path.join(APP, 'node_modules', 'vite', 'dist', 'node', 'index.js')).href)
const chrome = [process.env.CHROME_PATH, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].find((p) => p && fs.existsSync(p))
const PORT = 4195
const server = await preview({ root: APP, logLevel: 'warn', preview: { port: PORT, strictPort: true, host: '127.0.0.1' } })
const browser = await chromium.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] })
try {
  const context = await browser.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 4 })
  const page = await context.newPage()
  await page.goto(`http://127.0.0.1:${PORT}/fdi`)
  await page.waitForFunction(() => {
    const f = document.getElementById('chart-s6-stock-source-trend')
    return f && f.dataset.state === 'ready'
  }, null, { timeout: 180000 })
  await page.addStyleTag({ content: '.site-header { position: static !important; }' })
  await page.locator('#chart-s6-stock-source-trend').scrollIntoViewIfNeeded()
  await page.waitForTimeout(400)
  const info = await page.evaluate(() => {
    const plot = document.querySelector('#chart-s6-stock-source-trend .js-plotly-plot')
    const fl = plot._fullLayout
    const box = plot.querySelector('.nsewdrag').getBoundingClientRect()
    const at = (yr) => plot.data.map((t) => {
      const i = (t.x ?? []).indexOf(yr)
      return i < 0 ? null : `${t.name}${t.showlegend === false ? ' (extra trace)' : ''}: y=${t.y[i]} size=${Array.isArray(t.marker?.size) ? t.marker.size[i] : t.marker?.size}`
    }).filter(Boolean)
    return {
      clip: { x: box.left + fl.xaxis.d2p(2010.7), y: box.top + fl.yaxis.d2p(950), width: fl.xaxis.d2p(2014.4) - fl.xaxis.d2p(2010.7), height: fl.yaxis.d2p(-120) - fl.yaxis.d2p(950) },
      y2011: at(2011),
      y2012: at(2012),
      y2014: at(2014),
    }
  })
  for (const k of ['y2011', 'y2012', 'y2014']) console.log(`${k.slice(1)}:\n   ${info[k].join('\n   ')}`)
  const file = path.join(HERE, 'shots', `${label}-zoom-s6-stock-source-trend.png`)
  await page.screenshot({ path: file, clip: info.clip })
  console.log(`saved ${path.relative(path.resolve(APP, '..'), file)}`)
} finally {
  await browser.close()
  await new Promise((r) => server.httpServer.close(r))
}
