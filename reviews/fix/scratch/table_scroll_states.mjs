// F-20261125-5 scratch: interactive checks of the table scroll cue.
//   1. phone, home index table: fades follow the scroll position (right only, both, left only)
//   2. laptop, home index table: no hint at 1440 px, hint appears at 700 px, goes again at 1440 px
//   3. the scroll region is focusable and described by the hint while the table is wide
//   4. Methods: a data dictionary group opened by a click gets its hint on a phone
// Usage: node table_scroll_states.mjs <baseUrl>
import { createRequire } from 'node:module'
import path from 'node:path'

const require = createRequire('/Users/caydenkhullar/Projects/ec391-senegal-app/app/package.json')
const { chromium } = require('playwright-core')

const OUT = '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/fix/scratch/F-20261125-5'
const baseUrl = (process.argv[2] || 'http://localhost:4191').replace(/\/$/, '')
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const browser = await chromium.launch({ executablePath: chrome, headless: true })
let failures = 0
const check = (name, ok, detail = '') => {
  if (!ok) failures++
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${detail ? `  (${detail})` : ''}`)
}
const frameState = (page, sel) =>
  page.evaluate((s) => {
    const t = [...document.querySelectorAll('main table')].find((x) => x.querySelector('th')?.textContent.trim().startsWith(s))
    const frame = t?.closest('.table-frame')
    const box = t?.closest('.table-scroll')
    const hint = frame?.querySelector(':scope > .table-hint')
    return frame
      ? {
          classes: frame.className,
          hint: hint ? hint.textContent.trim() : null,
          describedBy: box.getAttribute('aria-describedby'),
          hintId: hint?.id ?? null,
          tabIndex: box.tabIndex,
          role: box.getAttribute('role'),
          before: Number(getComputedStyle(frame, '::before').opacity),
          after: Number(getComputedStyle(frame, '::after').opacity),
          scrollLeft: box.scrollLeft,
          max: box.scrollWidth - box.clientWidth,
        }
      : null
  }, sel)
const scrollBox = (page, sel, to) =>
  page.evaluate(
    ([s, where]) => {
      const t = [...document.querySelectorAll('main table')].find((x) => x.querySelector('th')?.textContent.trim().startsWith(s))
      const box = t.closest('.table-scroll')
      const max = box.scrollWidth - box.clientWidth
      box.scrollLeft = where === 'end' ? max : where === 'mid' ? Math.round(max / 2) : 0
      box.closest('.table-frame').scrollIntoView({ block: 'center' })
    },
    [sel, to],
  )
const settle = (page) => page.waitForTimeout(400)

// 1 and 3: phone, home index table
{
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true })
  const page = await ctx.newPage()
  await page.goto(`${baseUrl}/`, { waitUntil: 'networkidle' })
  await page.addStyleTag({ content: '.site-header{position:static!important}' })
  await page.waitForSelector('main table')
  await settle(page)
  let s = await frameState(page, 'Index (year)')
  check('phone home index: hint shown', !!s?.hint, s?.hint)
  check('phone home index: start, right fade only', s.classes.includes('more-right') && !s.classes.includes('more-left') && s.after > 0.9 && s.before < 0.1, `${s.classes} before=${s.before} after=${s.after}`)
  check('phone home index: region is focusable and described by the hint', s.tabIndex === 0 && s.role === 'region' && s.describedBy === s.hintId && !!s.hintId, `${s.describedBy} / ${s.hintId}`)
  await scrollBox(page, 'Index (year)', 'mid')
  await settle(page)
  s = await frameState(page, 'Index (year)')
  check('phone home index: middle, both fades', s.classes.includes('more-right') && s.classes.includes('more-left') && s.after > 0.9 && s.before > 0.9, `${s.classes} scrollLeft=${s.scrollLeft}/${s.max}`)
  await page.locator('.table-frame', { has: page.locator('th', { hasText: 'Index (year)' }) }).screenshot({ path: path.join(OUT, 'states-phone-home-index-middle.png') })
  await scrollBox(page, 'Index (year)', 'end')
  await settle(page)
  s = await frameState(page, 'Index (year)')
  check('phone home index: end, left fade only', !s.classes.includes('more-right') && s.classes.includes('more-left') && s.after < 0.1 && s.before > 0.9, `${s.classes} scrollLeft=${s.scrollLeft}/${s.max}`)
  await page.locator('.table-frame', { has: page.locator('th', { hasText: 'Index (year)' }) }).screenshot({ path: path.join(OUT, 'states-phone-home-index-end.png') })
  // Keyboard: the box takes focus and the arrow keys scroll it.
  await scrollBox(page, 'Index (year)', 'start')
  await page.evaluate(() => {
    const t = [...document.querySelectorAll('main table')].find((x) => x.querySelector('th')?.textContent.trim().startsWith('Index (year)'))
    t.closest('.table-scroll').focus()
  })
  await page.keyboard.press('ArrowRight')
  await page.keyboard.press('ArrowRight')
  await settle(page)
  s = await frameState(page, 'Index (year)')
  check('phone home index: arrow keys scroll the focused box', s.scrollLeft > 0, `scrollLeft=${s.scrollLeft}`)
  await ctx.close()
}

// 2: laptop resize
{
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } })
  const page = await ctx.newPage()
  await page.goto(`${baseUrl}/`, { waitUntil: 'networkidle' })
  await page.waitForSelector('main table')
  await settle(page)
  let s = await frameState(page, 'Index (year)')
  check('laptop 1440 home index: fits, no hint, no fade', !s.hint && !s.classes.includes('more-') && !s.describedBy, `${s.classes} hint=${s.hint}`)
  await page.setViewportSize({ width: 700, height: 900 })
  await settle(page)
  s = await frameState(page, 'Index (year)')
  check('window 700 px: the table still fits (about 580 px of 660), no hint', !s.hint && s.max <= 1, `${s.classes} max=${s.max}`)
  await page.setViewportSize({ width: 480, height: 900 })
  await settle(page)
  s = await frameState(page, 'Index (year)')
  check('window 480 px: hint and right fade appear', !!s.hint && s.classes.includes('more-right'), `${s.classes} max=${s.max}`)
  await page.setViewportSize({ width: 1440, height: 900 })
  await settle(page)
  s = await frameState(page, 'Index (year)')
  check('back to 1440 px: hint and fades go again', !s.hint && !s.classes.includes('more-'), `${s.classes}`)
  await ctx.close()
}

// 4: Methods group opened by a click on a phone
{
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true })
  const page = await ctx.newPage()
  await page.goto(`${baseUrl}/methods`, { waitUntil: 'networkidle' })
  await page.waitForSelector('.manifest-group')
  const group = page.locator('.manifest-group').first()
  await group.locator('summary').click()
  await settle(page)
  const st = await group.evaluate((g) => {
    const frame = g.querySelector('.table-frame')
    return { classes: frame?.className, hint: frame?.querySelector('.table-hint')?.textContent.trim() ?? null }
  })
  check('phone methods: a group opened by a click shows the hint and right fade', !!st.hint && st.classes.includes('more-right'), `${st.classes}`)
  await page.addStyleTag({ content: '.site-header{position:static!important}' })
  await group.screenshot({ path: path.join(OUT, 'states-phone-methods-group-opened.png') })
  await ctx.close()
}

await browser.close()
console.log(failures ? `${failures} check(s) failed` : 'all checks passed')
