// F-20261126-11 scratch: interactive checks of the table fit steps and the scroll cue.
// Adapted from reviews/fix/scratch/table_scroll_states.mjs (F-20261125-5).
//   1. laptop 1440: the three target tables fit with a fit step and no hint, the s3 card spans main exactly
//   2. window resizes (1440 -> 1280 -> 1100 -> 480 -> 1440): each state either fits or shows hint and fade,
//      and the step comes back at 1440
//   3. phone 390: no fit step, hint and fades follow the scroll position, arrow keys scroll the focused box
//   4. survey of the three targets at other widths (768 to 1920): never wider than the box without the cue,
//      never sideways scrolling of the page
//   5. context screenshot of the s3 card and its neighbours at 1440
// Usage (from the repo root): node reviews/fix/scratch/F-20261126-11/fit_states.mjs <baseUrl>
import { createRequire } from 'node:module'
import path from 'node:path'

const require = createRequire('/Users/caydenkhullar/Projects/ec391-senegal-app/app/package.json')
const { chromium } = require('playwright-core')

const OUT = '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/fix/scratch/F-20261126-11'
const baseUrl = (process.argv[2] || 'http://127.0.0.1:4311').replace(/\/$/, '')
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const browser = await chromium.launch({ executablePath: chrome, headless: true })
let failures = 0
const check = (name, ok, detail = '') => {
  if (!ok) failures++
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${detail ? `  (${detail})` : ''}`)
}
const settle = (page) => page.waitForTimeout(500)

async function ready(page) {
  const t0 = Date.now()
  while (Date.now() - t0 < 120000) {
    const left = await page.evaluate(() => document.querySelectorAll('figure.chart-loading').length)
    if (left === 0) break
    await page.waitForTimeout(300)
  }
  await settle(page)
}

const state = (page, id) =>
  page.evaluate((cid) => {
    const fig = document.getElementById(`chart-${cid}`)
    const frame = fig?.querySelector(':scope > .table-frame')
    const box = frame?.querySelector('.table-scroll')
    if (!frame || !box) return null
    const hint = frame.querySelector(':scope > .table-hint')
    const main = document.querySelector('main')
    const mcs = getComputedStyle(main)
    const mr = main.getBoundingClientRect()
    const fr = fig.getBoundingClientRect()
    return {
      fit: frame.dataset.fit ?? null,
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
      boxW: box.clientWidth,
      cardW: Math.round(fr.width),
      cardRight: Math.round(fr.right),
      mainContentRight: Math.round(mr.right - parseFloat(mcs.paddingRight)),
      mainContentW: Math.round(mr.width - parseFloat(mcs.paddingLeft) - parseFloat(mcs.paddingRight)),
      font: getComputedStyle(box.querySelector('table')).fontSize,
      pageOverflow: document.documentElement.scrollWidth - window.innerWidth,
    }
  }, id)

const ok = (s) => s && s.pageOverflow <= 1 && (s.max <= 1 ? !s.hint : !!s.hint && s.after > 0.9)
const brief = (s) => `fit=${s.fit} box=${s.boxW} card=${s.cardW} over=${s.max} hint=${!!s.hint} fadeR=${s.after} font=${s.font} pageOverflow=${s.pageOverflow}`

// 1 and 2: laptop, then resizes
{
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } })
  const page = await ctx.newPage()
  await page.goto(`${baseUrl}/trade-policy`, { waitUntil: 'networkidle' })
  await ready(page)
  for (const id of ['s7-integration-stages', 's7-agreements']) {
    const s = await state(page, id)
    check(`1440 ${id}: columns step, fits, no hint, no fade`, s.fit === 'columns' && s.max <= 1 && !s.hint && s.after < 0.1 && s.before < 0.1 && !s.describedBy, brief(s))
    check(`1440 ${id}: card keeps the page column width (900)`, s.cardW === 900, `card ${s.cardW}`)
  }
  const sizes = [1280, 1100, 960, 700, 480, 1440]
  for (const w of sizes) {
    await page.setViewportSize({ width: w, height: 900 })
    await settle(page)
    const s = await state(page, 's7-integration-stages')
    check(`window ${w}: s7-integration-stages fits or shows hint and fade`, ok(s), brief(s))
    if (w === 480) check('window 480: no fit step (box under 560 px)', s.fit === null, brief(s))
    if (w === 1440) check('back to 1440: columns step again, no hint', s.fit === 'columns' && !s.hint && s.max <= 1, brief(s))
  }

  await page.setViewportSize({ width: 1440, height: 900 })
  await page.goto(`${baseUrl}/trade`, { waitUntil: 'networkidle' })
  await ready(page)
  let s = await state(page, 's3-concentration-table')
  check('1440 s3-concentration-table: card step, fits, no hint', s.fit === 'card' && s.max <= 1 && !s.hint && s.after < 0.1, brief(s))
  check('1440 s3-concentration-table: card spans main exactly', s.cardW === s.mainContentW && s.cardRight === s.mainContentRight, `card ${s.cardW} right ${s.cardRight}, main content ${s.mainContentW} right ${s.mainContentRight}`)
  check('1440 s3-concentration-table: 12px type in the card step', s.font === '12px', s.font)
  for (const w of [1280, 1100, 700, 480, 1440]) {
    await page.setViewportSize({ width: w, height: 900 })
    await settle(page)
    s = await state(page, 's3-concentration-table')
    check(`window ${w}: s3-concentration-table fits or shows hint and fade`, ok(s), brief(s))
    if (w === 1440) check('back to 1440: card step again', s.fit === 'card' && s.max <= 1 && !s.hint, brief(s))
  }
  // 5: context screenshot at 1440, the s3 card with the end of the card above it
  await page.addStyleTag({ content: '.site-header{position:static!important}' })
  await page.evaluate(() => {
    const fig = document.getElementById('chart-s3-concentration-table')
    window.scrollTo(0, fig.getBoundingClientRect().top + window.scrollY - 220)
  })
  await settle(page)
  await page.screenshot({ path: path.join(OUT, 'after-laptop-s3-context.png') })
  console.log('   shot after-laptop-s3-context.png')
  await ctx.close()
}

// 3: phone
{
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true })
  const page = await ctx.newPage()
  await page.goto(`${baseUrl}/trade-policy`, { waitUntil: 'networkidle' })
  await ready(page)
  const id = 's7-integration-stages'
  const scrollTo = (where) =>
    page.evaluate(([cid, wh]) => {
      const box = document.querySelector(`#chart-${cid} .table-scroll`)
      const max = box.scrollWidth - box.clientWidth
      box.scrollLeft = wh === 'end' ? max : wh === 'mid' ? Math.round(max / 2) : 0
    }, [id, where])
  let s = await state(page, id)
  check('phone: no fit step', s.fit === null, brief(s))
  check('phone: hint shown', !!s.hint, s.hint)
  check('phone: start, right fade only', s.classes.includes('more-right') && !s.classes.includes('more-left') && s.after > 0.9 && s.before < 0.1, `${s.classes} before=${s.before} after=${s.after}`)
  check('phone: region is focusable and described by the hint', s.tabIndex === 0 && s.role === 'region' && s.describedBy === s.hintId && !!s.hintId, `${s.describedBy} / ${s.hintId}`)
  await scrollTo('mid')
  await settle(page)
  s = await state(page, id)
  check('phone: middle, both fades', s.classes.includes('more-right') && s.classes.includes('more-left') && s.after > 0.9 && s.before > 0.9, `${s.classes} scrollLeft=${s.scrollLeft}/${s.max}`)
  await scrollTo('end')
  await settle(page)
  s = await state(page, id)
  check('phone: end, left fade only', !s.classes.includes('more-right') && s.classes.includes('more-left') && s.after < 0.1 && s.before > 0.9, `${s.classes} scrollLeft=${s.scrollLeft}/${s.max}`)
  await scrollTo('start')
  await page.evaluate((cid) => document.querySelector(`#chart-${cid} .table-scroll`).focus(), id)
  await page.keyboard.press('ArrowRight')
  await page.keyboard.press('ArrowRight')
  await settle(page)
  s = await state(page, id)
  check('phone: arrow keys scroll the focused box', s.scrollLeft > 0, `scrollLeft=${s.scrollLeft}`)
  await ctx.close()
}

// 4: other widths
{
  const ctx = await browser.newContext({ viewport: { width: 1920, height: 1080 } })
  const page = await ctx.newPage()
  for (const [route, ids] of [['/trade', ['s3-concentration-table']], ['/trade-policy', ['s7-agreements', 's7-integration-stages']]]) {
    await page.setViewportSize({ width: 1920, height: 1080 })
    await page.goto(baseUrl + route, { waitUntil: 'networkidle' })
    await ready(page)
    for (const w of [1920, 1536, 1366, 1280, 1024, 768, 640]) {
      await page.setViewportSize({ width: w, height: 900 })
      await settle(page)
      for (const id of ids) {
        const s = await state(page, id)
        check(`width ${w} ${id}: fits or shows hint and fade, page does not scroll sideways`, ok(s), brief(s))
      }
    }
  }
  await ctx.close()
}

await browser.close()
console.log(failures ? `${failures} check(s) failed` : 'all checks passed')
