// T5.3-r3: targeted viewport screenshots of the Prompt Log page sections
// (AI checks, Prompts in other AI tools, How we check AI output) at laptop
// and phone size, so the grader can read what Ramondo sees there.
// Serves app/dist on 127.0.0.1:4198 (r3_shots2.mjs uses 4199), closes when done.
import fs from 'node:fs'
import http from 'node:http'
import path from 'node:path'
import { createRequire } from 'node:module'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const DIST = path.join(ROOT, 'app/dist')
const SCREENS = path.join(ROOT, 'reviews/wave5/screens')
const OUT = path.join(ROOT, 'reviews/wave5/scratch/r3_promptlog_sections.json')
const PORT = 4198
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

const require = createRequire(path.join(ROOT, 'app/package.json'))
const { chromium } = require('playwright-core')

const MIME = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css',
  '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.ico': 'image/x-icon',
  '.md': 'text/markdown; charset=utf-8', '.csv': 'text/csv; charset=utf-8', '.woff2': 'font/woff2', '.woff': 'font/woff', '.map': 'application/json',
}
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

const SECTIONS = [
  ['aichecks', /^AI checks/i],
  ['othertools', /^Prompts in other AI tools/i],
  ['howwecheck', /^How we check AI output/i],
]
const SIZES = { laptop: { width: 1440, height: 900 }, phone: { width: 390, height: 844 } }

async function main() {
  await new Promise((r) => server.listen(PORT, '127.0.0.1', r))
  const browser = await chromium.launch({ executablePath: CHROME, headless: true })
  const result = {}
  try {
    for (const [sizeName, viewport] of Object.entries(SIZES)) {
      const ctx = await browser.newContext({ viewport, deviceScaleFactor: 1, isMobile: sizeName === 'phone', hasTouch: sizeName === 'phone' })
      const page = await ctx.newPage()
      await page.goto(`http://127.0.0.1:${PORT}/prompt-log`, { waitUntil: 'networkidle', timeout: 60000 })
      await page.waitForTimeout(1500)
      result[sizeName] = {}
      // Headings on the page, so we know what sections exist.
      const headings = await page.evaluate(() => Array.from(document.querySelectorAll('h2, h3')).map((h) => `${h.tagName}: ${h.textContent.trim().slice(0, 120)}`))
      result[sizeName].headings = headings
      for (const [key, re] of SECTIONS) {
        const idx = await page.evaluate((src) => {
          const re = new RegExp(src, 'i')
          const hs = Array.from(document.querySelectorAll('h2'))
          const i = hs.findIndex((h) => re.test(h.textContent.trim()))
          if (i >= 0) hs[i].scrollIntoView({ block: 'start' })
          return i
        }, re.source)
        if (idx < 0) { result[sizeName][key] = 'heading not found'; continue }
        await page.waitForTimeout(500)
        // Text of the section: from this h2 to the next h2, so the grader can read it exactly.
        const text = await page.evaluate((src) => {
          const re = new RegExp(src, 'i')
          const hs = Array.from(document.querySelectorAll('h2'))
          const h = hs.find((x) => re.test(x.textContent.trim()))
          let out = []
          let el = h
          while (el) {
            el = el.nextElementSibling
            if (!el || el.tagName === 'H2') break
            out.push(el.innerText)
          }
          return out.join('\n').slice(0, 4000)
        }, re.source)
        result[sizeName][key] = text
        await page.screenshot({ path: path.join(SCREENS, `r3_prompt-log_${sizeName}_${key}.png`), fullPage: false })
      }
      await ctx.close()
    }
  } finally {
    await browser.close()
    server.close()
  }
  fs.writeFileSync(OUT, JSON.stringify(result, null, 1))
  console.log(`wrote ${OUT}`)
}

main().catch((e) => { console.error(e); server.close(); process.exit(1) })
