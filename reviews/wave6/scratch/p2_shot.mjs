// P2-BUILD scratch: screenshot the packet HTML at print width (7.5in = 720px) in print media,
// and print the height of each block, so the one-page fit can be tuned. Read-only on the packet.
// Run: node /Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave6/scratch/p2_shot.mjs
import path from 'node:path'
import { createRequire } from 'node:module'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const require = createRequire(path.join(ROOT, 'app/package.json'))
const { chromium } = require('playwright-core')
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

const browser = await chromium.launch({ executablePath: CHROME, headless: true })
const page = await browser.newPage({ viewport: { width: 720, height: 1000 } })
await page.goto('file://' + path.join(ROOT, 'approvals/src/Packet-2-Senegal-App-Review.html'))
await page.emulateMedia({ media: 'print' })
const blocks = await page.evaluate(() =>
  [...document.body.children].map((el) => ({
    tag: el.tagName.toLowerCase() + (el.className ? '.' + el.className : ''),
    h: Math.round(el.getBoundingClientRect().height),
    lines: el.tagName === 'SECTION' ? [...el.querySelectorAll('li')].map((li) => Math.round(li.getBoundingClientRect().height)) : undefined,
  })),
)
for (const b of blocks) console.log(b.tag.padEnd(16), String(b.h).padStart(4), b.lines ? 'li heights ' + b.lines.join(' ') : '')
await page.screenshot({ path: path.join(ROOT, 'reviews/wave6/scratch/p2_packet_print.png'), fullPage: true })
await browser.close()
console.log('wrote reviews/wave6/scratch/p2_packet_print.png')
