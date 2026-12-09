// Throwaway screenshots of the Methods data dictionary (F-20261208-2): the
// groups of the official texts at 1280, 390 and 320 px, from the built site
// in app/dist (run `npm --prefix app run build` first). Not a test: the render
// test checks fit. Saves to reviews/fix/scratch/F-20261208-2/shots/.
// Usage (from the repo root): node reviews/fix/scratch/F-20261208-2/shoot_dictionary.mjs
import fs from 'node:fs'
import { createRequire } from 'node:module'
import path from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const APP = path.resolve(HERE, '..', '..', '..', '..', 'app')
const req = createRequire(path.join(APP, 'package.json'))
// Either entry may be CommonJS, whose exports arrive on "default".
const load = async (name) => {
  const mod = await import(pathToFileURL(req.resolve(name)).href)
  return mod.default && !Object.keys(mod).some((k) => k !== 'default') ? mod.default : { ...mod.default, ...mod }
}
const { chromium } = await load('playwright-core')
const { preview } = await load('vite')
const OUT = path.join(HERE, 'shots')
fs.mkdirSync(OUT, { recursive: true })
const PORT = 4192
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

const server = await preview({ root: APP, logLevel: 'warn', preview: { port: PORT, strictPort: true, host: '127.0.0.1' } })
const browser = await chromium.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] })
try {
  for (const width of [1280, 390, 320]) {
    const mobile = width < 600
    const context = await browser.newContext(
      mobile
        ? { viewport: { width, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }
        : { viewport: { width, height: 900 }, deviceScaleFactor: 1 },
    )
    const page = await context.newPage()
    await page.goto(`http://127.0.0.1:${PORT}/methods`)
    await page.waitForSelector('.manifest-group')
    await page.addStyleTag({ content: '.site-header { position: static !important; }' })
    const info = await page.evaluate(() => ({
      overflow: document.documentElement.scrollWidth - window.innerWidth,
      groups: [...document.querySelectorAll('.manifest-group')]
        .filter((g) => !g.querySelector('.status-approved') && !g.classList.contains('manifest-code'))
        .map((g) => `${g.querySelector('.manifest-source').textContent} [${g.querySelector('.status-badge')?.textContent}] ${Math.round(g.querySelector('.status-badge').getBoundingClientRect().height)}px tall`),
    }))
    console.log(`${width}px: overflow ${info.overflow}px`)
    for (const g of info.groups) console.log(`   ${g}`)
    const first = page.locator('.manifest-group:has(.status-official-text)').first()
    await first.scrollIntoViewIfNeeded()
    await page.evaluate(() => window.scrollBy(0, -40))
    await page.screenshot({ path: path.join(OUT, `methods-dictionary-${width}.png`) })
    await context.close()
  }
} finally {
  await browser.close()
  await new Promise((r) => server.httpServer.close(r))
}
