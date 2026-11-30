// F-20261129-11 render check of the built site (read-only, screenshots only).
//   1. s4-rca-heatmap: every slider year prints the true RCA (data.text_frames), colors stay capped (data.frames),
//      the color bar's top tick says "5 or more", the table holds the true values. Laptop 1280 and 1440, phone 390.
//   2. s2-wgi-radar: every axis name sits inside the svg at 1280 and 1440 (and 390).
//   3. Note lead: the first sentence shows under the takeaway, the fold stays closed and holds the full note.
//   4. "A note on ..." folds: closed at first, heading in the summary with its id, Enter opens and closes it,
//      a link to the heading opens it, a link to a chart inside opens it.
//   5. FDI inflow charts: one legend entry per economy drawn.
//   6. Prompt Log: the AI checks show their entries, no "No entries yet".
//   7. Console warnings and errors on every page visited.
// Usage: node render_check.mjs [baseUrl]   (default http://127.0.0.1:4191)
import { createRequire } from 'node:module'
import fs from 'node:fs'
import path from 'node:path'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const require = createRequire(path.join(ROOT, 'app', 'package.json'))
const { chromium } = require('playwright-core')
const OUT = path.join(ROOT, 'reviews/fix/scratch/F-20261129-11/shots')
fs.mkdirSync(OUT, { recursive: true })
const BASE = (process.argv[2] || 'http://127.0.0.1:4191').replace(/\/$/, '')
const chart = (id) => JSON.parse(fs.readFileSync(path.join(ROOT, 'charts', `${id}.json`), 'utf8'))

let failures = 0
const results = []
const check = (name, ok, detail = '') => {
  if (!ok) failures++
  const line = `${ok ? 'PASS' : 'FAIL'}  ${name}${detail ? `  (${detail})` : ''}`
  results.push(line)
  console.log(line)
}

// Same as app/src/lib/format.ts formatNumber.
function formatNumber(v) {
  if (v === null || v === undefined || !Number.isFinite(v)) return 'n/a'
  const a = Math.abs(v)
  if (a === 0) return '0'
  if (a >= 1000) return v.toLocaleString('en-US', { maximumFractionDigits: 0 })
  if (a >= 100) return v.toLocaleString('en-US', { maximumFractionDigits: 1 })
  if (a >= 1) return v.toLocaleString('en-US', { maximumFractionDigits: 2 })
  return v.toLocaleString('en-US', { maximumSignificantDigits: 3 })
}

const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const browser = await chromium.launch({ executablePath: chrome, headless: true })

async function open(width, mobile = false) {
  const ctx = await browser.newContext(
    mobile
      ? { viewport: { width, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }
      : { viewport: { width, height: 900 }, deviceScaleFactor: 1 },
  )
  const page = await ctx.newPage()
  const messages = []
  page.on('console', (m) => {
    if (m.type() === 'error' || m.type() === 'warning') messages.push(`${m.type()}: ${m.text()}`)
  })
  page.on('pageerror', (e) => messages.push(`pageerror: ${String(e)}`))
  return { ctx, page, messages }
}

async function waitCharts(page) {
  await page.waitForSelector('figure.chart', { timeout: 60000 })
  await page.waitForFunction(
    () => [...document.querySelectorAll('figure.chart')].every((f) => f.dataset.state === 'ready' || f.dataset.state === 'error'),
    null,
    { timeout: 180000 },
  )
}

const heat = chart('s4-rca-heatmap')
const frameKeys = Object.keys(heat.data.frames).sort((a, b) => Number(a) - Number(b))

async function heatState(page) {
  return page.evaluate(() => {
    const fig = document.getElementById('chart-s4-rca-heatmap')
    const plot = fig.querySelector('.js-plotly-plot')
    const t = plot.data[0]
    const cellTexts = [...plot.querySelectorAll('.heatmaplayer text, g.heatmaplayer text')].map((n) => n.textContent)
    return {
      year: fig.querySelector('.year-slider-value')?.textContent ?? null,
      z: JSON.stringify(t.z),
      text: t.text,
      texttemplate: t.texttemplate ?? null,
      cellFont: t.textfont?.size ?? null,
      tickvals: t.colorbar?.tickvals ?? null,
      ticktext: t.colorbar?.ticktext ?? null,
      // The labels Plotly actually drew on the color bar, and whether each sits inside the svg.
      drawnTicks: (() => {
        const svg = plot.querySelector('.main-svg').getBoundingClientRect()
        return [...plot.querySelectorAll('.colorbar .cbaxis text')]
          .filter((n) => n.textContent && getComputedStyle(n).display !== 'none' && n.getAttribute('display') !== 'none')
          .map((n) => {
            const b = n.getBoundingClientRect()
            const turn = /rotate\(\s*(-?[\d.]+)/.exec(n.getAttribute('transform') ?? '')
            return {
              text: n.textContent,
              inside: b.left >= svg.left - 0.5 && b.right <= svg.right + 0.5 && b.top >= svg.top - 0.5 && b.bottom <= svg.bottom + 0.5,
              level: !turn || Math.abs(Number(turn[1])) < 0.5,
            }
          })
      })(),
      cellTexts,
      caption: fig.querySelector('.table-view caption')?.textContent ?? '',
      tableCells: [...fig.querySelectorAll('.table-view tbody tr')].map((tr) => [...tr.querySelectorAll('th, td')].map((c) => c.textContent.trim())),
    }
  })
}

for (const [width, mobile] of [
  [1280, false],
  [1440, false],
  [390, true],
  [320, true],
]) {
  const tag = mobile ? `phone ${width}` : `laptop ${width}`
  // ---------- 1, 3, 4: section 4 ----------
  {
    const { ctx, page, messages } = await open(width, mobile)
    await page.goto(`${BASE}/comparative-advantage`)
    await waitCharts(page)
    await page.locator('#chart-s4-rca-heatmap').scrollIntoViewIfNeeded()
    let st = await heatState(page)
    check(`${tag} heatmap opens on 2023`, st.year === '2023', st.year)
    const want = (y) => heat.data.text_frames[y].map((r) => r.map(formatNumber))
    check(`${tag} heatmap prints the true RCA in 2023`, JSON.stringify(st.text) === JSON.stringify(want('2023')), JSON.stringify(st.text?.[2]))
    check(`${tag} heatmap colors stay capped in 2023`, st.z === JSON.stringify(heat.data.frames['2023']))
    const cocoa = heat.data.y.indexOf('HS 18 Cocoa')
    const fish = heat.data.y.indexOf('HS 03 Fish and seafood')
    check(
      `${tag} heatmap: Cote d'Ivoire cocoa reads 109.3 and Senegal fish 14.92 (not 5)`,
      st.text[cocoa][1] === '109.3' && st.text[fish][0] === '14.92',
      `${st.text[cocoa][1]} ${st.text[fish][0]}`,
    )
    // Laptops: "5 or more" beside the upright bar. Phones: "5+" on the flat bar, which fits like a plain number.
    const top = mobile ? '5+' : '5 or more'
    check(`${tag} color bar top tick reads "${top}"`, Array.isArray(st.ticktext) && st.ticktext[st.ticktext.length - 1] === top && st.tickvals[st.tickvals.length - 1] === 5, JSON.stringify(st.ticktext))
    const drawn = st.drawnTicks.map((d) => d.text)
    check(
      `${tag} the color bar draws all six labels, "${top}" included, each level and inside the chart`,
      JSON.stringify(drawn) === JSON.stringify(['0', '1', '2', '3', '4', top]) && st.drawnTicks.every((d) => d.inside && d.level),
      JSON.stringify(st.drawnTicks),
    )
    if (!mobile) {
      check(`${tag} heatmap cell numbers drawn (texttemplate on, ${st.cellFont}px)`, st.texttemplate === '%{text}' && st.cellFont >= 8, `${st.texttemplate} ${st.cellFont}`)
      check(`${tag} the drawn cells include 109.3 and 14.92`, st.cellTexts.includes('109.3') && st.cellTexts.includes('14.92'), st.cellTexts.slice(0, 12).join('|'))
    } else {
      check(`${tag} heatmap keeps the phone layout (numbers only if 10px fits)`, st.texttemplate === null || st.cellFont >= 10, `${st.texttemplate} ${st.cellFont}`)
    }
    // Every slider year.
    await page.locator('#chart-s4-rca-heatmap input[type=range]').focus()
    await page.keyboard.press('Home')
    const bad = []
    for (let k = 0; k < frameKeys.length; k++) {
      if (k > 0) await page.keyboard.press('ArrowRight')
      await page.waitForTimeout(200)
      st = await heatState(page)
      const y = frameKeys[k]
      if (st.year !== y) bad.push(`step ${k} shows ${st.year}`)
      if (JSON.stringify(st.text) !== JSON.stringify(want(y))) bad.push(`${y} text is not text_frames`)
      if (st.z !== JSON.stringify(heat.data.frames[y])) bad.push(`${y} colors are not the capped frame`)
    }
    check(`${tag} every slider year (${frameKeys.join(', ')}) prints its true values and keeps capped colors`, bad.length === 0, bad.join('; '))
    // Back to 2023 for the table and the screenshot.
    await page.keyboard.press('End')
    await page.keyboard.press('ArrowLeft')
    await page.waitForTimeout(250)
    await page.locator('#chart-s4-rca-heatmap details.chart-more > summary').click()
    await page.locator('#chart-s4-rca-heatmap details.table-view > summary').click()
    await page.waitForTimeout(250)
    st = await heatState(page)
    const row = st.tableCells.find((r) => r[0] === 'HS 18 Cocoa')
    check(`${tag} table view shows the true values (cocoa row ${row?.join(' | ')})`, !!row && row[2] === '109.3', st.caption)
    check(`${tag} table caption says the colors stop at 5`, st.caption.includes('Showing 2023') && st.caption.includes('Colours stop at 5, but every number here is the true value.'), st.caption)
    await page.locator('#chart-s4-rca-heatmap details.table-view > summary').click()
    await page.locator('#chart-s4-rca-heatmap details.chart-more > summary').click()
    await page.waitForTimeout(150)
    await page.locator('#chart-s4-rca-heatmap').screenshot({ path: path.join(OUT, `heatmap-${width}.png`) })

    // 3. Note lead on the heatmap card.
    const lead = await page.evaluate(() => {
      const fig = document.getElementById('chart-s4-rca-heatmap')
      const p = fig.querySelector('.chart-note-lead')
      const r = p?.getBoundingClientRect()
      const take = fig.querySelector('.chart-takeaway')
      return {
        text: p?.textContent.replace(/\s+/g, ' ').trim() ?? null,
        visible: !!r && r.height > 0 && getComputedStyle(p).visibility !== 'hidden',
        afterTakeaway: !!(take && p && take.compareDocumentPosition(p) & Node.DOCUMENT_POSITION_FOLLOWING),
        foldOpen: fig.querySelector('details.chart-more')?.open ?? null,
        foldLabel: fig.querySelector('details.chart-more > summary')?.textContent.trim() ?? null,
        full: fig.querySelector('details.chart-more .chart-note-full')?.textContent.replace(/\s+/g, ' ').trim() ?? null,
      }
    })
    check(
      `${tag} heatmap note lead shows under the takeaway without a click`,
      lead.visible && lead.afterTakeaway && lead.foldOpen === false && lead.text === 'Note: Balassa RCA = (country exports of product k / country total exports) divided by (world exports of k / world total exports).',
      lead.text,
    )
    check(`${tag} the fold holds the full note and says so`, lead.full === `Full note: ${heat.note}` && lead.foldLabel.startsWith('Full note, all '), lead.foldLabel)

    // 4. The "A note on the data" fold.
    // A closed details element still lays out its body when script asks, but never paints it,
    // so the check reads the fold's own height (summary line only) and the body's text (still in the page).
    const fold0 = await page.evaluate(() => {
      const d = document.querySelector('details.text-fold')
      const h = d?.querySelector(':scope > summary > .text-fold-title')
      const body = d?.querySelector('.text-fold-body')
      return {
        count: document.querySelectorAll('details.text-fold').length,
        open: d?.open ?? null,
        tag: h?.tagName ?? null,
        id: h?.id ?? null,
        text: h?.textContent ?? null,
        foldHeight: d ? Math.round(d.getBoundingClientRect().height) : null,
        summaryHeight: d ? Math.round(d.querySelector(':scope > summary').getBoundingClientRect().height) : null,
        bodyText: body?.textContent.slice(0, 60) ?? null,
        hint: d?.querySelector('.text-fold-hint')?.textContent ?? null,
      }
    })
    check(
      `${tag} "A note on the data" is one fold, closed to its heading line (${fold0.foldHeight}px), heading h2#a-note-on-the-data in its summary, text still in the page`,
      fold0.count === 1 && fold0.open === false && fold0.tag === 'H2' && fold0.id === 'a-note-on-the-data' && fold0.text === 'A note on the data' && fold0.foldHeight <= fold0.summaryHeight + 2 && fold0.summaryHeight >= 44 && fold0.hint === 'Show' && /BACI for shares/.test(fold0.bodyText ?? ''),
      JSON.stringify(fold0),
    )
    await page.locator('details.text-fold > summary').scrollIntoViewIfNeeded()
    await page.locator('details.text-fold > summary').screenshot({ path: path.join(OUT, `note-fold-closed-${width}.png`) })
    // Keyboard: Tab focus lands on the summary, Enter opens, Enter closes.
    await page.locator('details.text-fold > summary').focus()
    const focused = await page.evaluate(() => document.activeElement?.matches('details.text-fold > summary') ?? false)
    await page.keyboard.press('Enter')
    await page.waitForTimeout(150)
    const afterEnter = await page.evaluate(() => {
      const d = document.querySelector('details.text-fold')
      return { open: d.open, hint: d.querySelector('.text-fold-hint').textContent, height: Math.round(d.getBoundingClientRect().height) }
    })
    await page.locator('details.text-fold').screenshot({ path: path.join(OUT, `note-fold-open-${width}.png`) })
    await page.keyboard.press('Enter')
    await page.waitForTimeout(150)
    const afterSecond = await page.evaluate(() => document.querySelector('details.text-fold').open)
    check(`${tag} the fold's summary takes keyboard focus, Enter opens it and Enter closes it`, focused && afterEnter.open && afterEnter.height > 300 && afterEnter.hint === 'Hide' && afterSecond === false, JSON.stringify({ focused, afterEnter, afterSecond }))
    const outline = await page.evaluate(() => ({
      toc: [...document.querySelectorAll('.page-toc a')].map((a) => a.getAttribute('href')),
      nav: [...document.querySelectorAll('.nav-sections a, .section-bar-list a')].map((a) => a.getAttribute('href')),
    }))
    check(`${tag} "On this page" and the side navigation still list the note`, outline.toc.includes('#a-note-on-the-data') && outline.nav.includes('#a-note-on-the-data'), JSON.stringify(outline.toc.slice(-2)))
    check(`${tag} /comparative-advantage console has no warnings or errors`, messages.length === 0, messages.join(' || '))
    await ctx.close()
  }

  // ---------- 2: radar ----------
  {
    const { ctx, page, messages } = await open(width, mobile)
    await page.goto(`${BASE}/macro`)
    await waitCharts(page)
    await page.locator('#chart-s2-wgi-radar').scrollIntoViewIfNeeded()
    await page.waitForTimeout(300)
    const measure = () =>
      page.evaluate(() => {
        const fig = document.getElementById('chart-s2-wgi-radar')
        const svg = fig.querySelector('.js-plotly-plot .main-svg')
        const box = svg.getBoundingClientRect()
        const labels = [...fig.querySelectorAll('.js-plotly-plot .angularaxistick text, .js-plotly-plot g.angular-axis text, .js-plotly-plot .polarsublayer text')]
        const seen = new Map()
        for (const t of labels) {
          const b = t.getBoundingClientRect()
          const name = t.textContent
          if (!name || /^[\d.,\s-]+$/.test(name)) continue
          seen.set(name, { top: b.top - box.top, bottom: box.bottom - b.bottom, left: b.left - box.left, right: box.right - b.right })
        }
        const plot = fig.querySelector('.js-plotly-plot')
        return { svgHeight: box.height, svgWidth: box.width, domainY: plot._fullLayout.polar.domain.y, labels: [...seen.entries()] }
      })
    const r = await measure()
    const clipped = r.labels.filter(([, b]) => b.top < 0 || b.bottom < 0 || b.left < 0 || b.right < 0)
    const bottomRoom = r.labels.find(([n]) => n.startsWith('Regulatory'))
    check(
      `${tag} WGI radar: all ${r.labels.length} axis-name lines inside the svg (${Math.round(r.svgWidth)}x${Math.round(r.svgHeight)}, domain y ${JSON.stringify(r.domainY)})`,
      r.labels.length >= 6 && clipped.length === 0,
      `clipped: ${JSON.stringify(clipped)}; Regulatory Quality room below: ${bottomRoom ? Math.round(bottomRoom[1].bottom) : 'not found'}px`,
    )
    await page.locator('#chart-s2-wgi-radar').screenshot({ path: path.join(OUT, `radar-${width}.png`) })
    if (!mobile) {
      // Before the fix: the same page with the old domain (y from 0.03) put back in the live plot.
      await page.evaluate(() => {
        const plot = document.querySelector('#chart-s2-wgi-radar .js-plotly-plot')
        return window.Plotly ? window.Plotly.relayout(plot, { 'polar.domain.y': [0.03, 0.89] }) : plot && plot._context && null
      })
      const hasPlotly = await page.evaluate(() => !!window.Plotly)
      if (hasPlotly) {
        await page.waitForTimeout(300)
        const old = await measure()
        const oldBottom = old.labels.find(([n]) => n.startsWith('Regulatory'))
        results.push(`INFO  ${tag} WGI radar with the old domain y [0.03, 0.89]: Regulatory Quality room below ${oldBottom ? Math.round(oldBottom[1].bottom) : 'n/a'}px (negative = cut off)`)
        console.log(results[results.length - 1])
        await page.locator('#chart-s2-wgi-radar').screenshot({ path: path.join(OUT, `radar-${width}-old-domain.png`) })
      } else {
        results.push(`INFO  ${tag} Plotly is not on window, old-domain comparison skipped`)
        console.log(results[results.length - 1])
      }
    }
    check(`${tag} /macro console has no warnings or errors`, messages.length === 0, messages.join(' || '))
    await ctx.close()
  }
}

// ---------- 4b: links that open a fold, every folded page ----------
{
  const { ctx, page, messages } = await open(1280)
  await page.goto(`${BASE}/comparative-advantage#a-note-on-the-data`)
  await waitCharts(page)
  await page.waitForTimeout(1500)
  const r = await page.evaluate(() => ({ open: document.querySelector('details.text-fold')?.open ?? null, top: document.getElementById('a-note-on-the-data')?.getBoundingClientRect().top ?? null }))
  check('a link to #a-note-on-the-data opens the fold and lands on it', r.open === true && r.top !== null && r.top >= 0 && r.top < 220, JSON.stringify(r))
  await page.goto(`${BASE}/trade#chart-s3-baci-vs-wdi`)
  await waitCharts(page)
  await page.waitForFunction(() => document.getElementById('chart-s3-baci-vs-wdi')?.dataset.state === 'ready', null, { timeout: 90000 })
  await page.waitForTimeout(1500)
  const s = await page.evaluate(() => ({
    note: document.getElementById('chart-s3-baci-vs-wdi')?.closest('details.text-fold')?.open ?? null,
    fold: document.getElementById('fold-s3-baci-vs-wdi')?.open ?? null,
    top: document.getElementById('chart-s3-baci-vs-wdi')?.getBoundingClientRect().top ?? null,
  }))
  check('a link to a chart inside the s3 note (#chart-s3-baci-vs-wdi) opens both folds and lands on it', s.note === true && s.fold === true && s.top !== null && s.top >= 0 && s.top < 220, JSON.stringify(s))
  const pages = { '/trade': 'A note on the data', '/comparative-advantage': 'A note on the data', '/value-chains': 'A note on the data', '/fdi': 'A note on the data', '/trade-policy': 'A note on the data', '/case-study': 'A note on sources', '/macro': null, '/profile': null }
  for (const [p, title] of Object.entries(pages)) {
    await page.goto(`${BASE}${p}`)
    await waitCharts(page)
    const f = await page.evaluate(() => [...document.querySelectorAll('details.text-fold')].map((d) => ({ open: d.open, title: d.querySelector('.text-fold-title')?.textContent, id: d.querySelector('.text-fold-title')?.id })))
    const ok = title === null ? f.length === 0 : f.length === 1 && f[0].open === false && f[0].title === title
    check(`${p}: ${title === null ? 'no folded section' : `"${title}" folded and closed`}`, ok, JSON.stringify(f))
  }
  check('fold link pages: console has no warnings or errors', messages.length === 0, messages.join(' || '))
  await ctx.close()
}

// ---------- 5: FDI legend ----------
for (const [width, mobile] of [
  [1280, false],
  [390, true],
]) {
  const { ctx, page, messages } = await open(width, mobile)
  await page.goto(`${BASE}/fdi`)
  await waitCharts(page)
  for (const id of ['s6-inflows-gdp', 's6-inward-stock-gdp', 's6-outflows-gdp', 's6-outward-stock-gdp', 's6-inflows-usd']) {
    const c = chart(id)
    await page.locator(`#chart-${id}`).scrollIntoViewIfNeeded()
    const r = await page.evaluate((cid) => {
      const fig = document.getElementById(`chart-${cid}`)
      const plot = fig.querySelector('.js-plotly-plot')
      const legendOn = !!plot._fullLayout.showlegend
      const entries = legendOn ? [...plot.querySelectorAll('g.legend g.traces')].map((g) => g.textContent) : []
      const html = [...fig.querySelectorAll('.chart-legend li')].map((li) => li.textContent.trim())
      const named = plot.data.filter((t) => t.showlegend !== false && t.name).map((t) => t.name)
      const endLabels = plot.data.filter((t) => Array.isArray(t.text) && t.text.some((x) => x)).map((t) => t.name)
      const prelimNote = fig.querySelector('.chart-key-prelim')?.textContent ?? null
      return { legendOn, entries, html, named, endLabels, prelimNote }
    }, id)
    const shownNames = r.entries.length ? r.entries : r.html.length ? r.html : r.endLabels
    const dupes = shownNames.filter((n, i) => shownNames.indexOf(n) !== i)
    const prelim = [...shownNames, ...r.named].filter((n) => /prelim/i.test(n))
    // A chart of one economy (s6-inflows-usd: one "Senegal" series) needs no legend at all.
    const single = new Set(c.data.series.map((s) => s.iso3 ?? s.name)).size === 1
    check(
      `${mobile ? 'phone' : 'laptop'} ${id}: ${single ? 'one series, no legend needed' : `one legend entry per economy drawn (${shownNames.length}: ${shownNames.join(', ')})`}, no "preliminary" entry, ${c.data.series.length} series in the file`,
      (single ? shownNames.length <= 1 : shownNames.length > 0) && dupes.length === 0 && prelim.length === 0 && r.named.length === new Set(r.named).size,
      JSON.stringify({ legend: r.entries, html: r.html, named: r.named, end: r.endLabels }),
    )
    check(`${mobile ? 'phone' : 'laptop'} ${id}: the 2025 point is drawn lighter with a key line`, !!r.prelimNote, r.prelimNote ?? 'no key line')
    await page.locator(`#chart-${id}`).screenshot({ path: path.join(OUT, `fdi-${id}-${width}.png`) })
  }
  check(`${mobile ? 'phone' : 'laptop'} /fdi console has no warnings or errors`, messages.length === 0, messages.join(' || '))
  await ctx.close()
}

// ---------- 6: Prompt Log ----------
{
  const { ctx, page, messages } = await open(1280)
  await page.goto(`${BASE}/prompt-log`)
  await page.waitForSelector('#ai-checks .record-heading', { timeout: 60000 })
  const md = fs.readFileSync(path.join(ROOT, 'AI-CHECKS.md'), 'utf8')
  const entriesPart = md.split(/^## Entries\s*$/m)[1] ?? ''
  const want = (entriesPart.match(/^### /gm) ?? []).length
  const r = await page.evaluate(() => ({
    heading: document.querySelector('#ai-checks .record-heading')?.textContent ?? null,
    entries: document.querySelectorAll('#ai-checks .record-entry').length,
    empty: !!document.querySelector('#ai-checks .record-empty'),
    firstTitle: document.querySelector('#ai-checks .record-entry h4, #ai-checks .record-entry h3')?.textContent ?? null,
    takes: [...document.querySelectorAll('#ai-checks .record-entry')].filter((li) => li.textContent.includes('Our take:')).length,
  }))
  check(`Prompt Log shows all ${want} AI-CHECKS.md entries with their takes, no "No entries yet"`, want > 0 && r.entries === want && r.takes === want && !r.empty && r.heading === `${want} entries`, JSON.stringify(r))
  await page.locator('#ai-checks').screenshot({ path: path.join(OUT, 'prompt-log-ai-checks.png') })
  await page.goto(`${BASE}/methods`)
  await page.waitForSelector('.manifest-group', { timeout: 60000 })
  const groups = await page.evaluate(() =>
    [...document.querySelectorAll('.manifest-group')].map((g) => ({ name: g.querySelector('summary')?.textContent.replace(/\s+/g, ' ').trim().slice(0, 90), cls: g.className })),
  )
  const comtrade = groups.find((g) => /UN Comtrade/.test(g.name))
  const unlisted = groups.filter((g) => /manifest-unlisted/.test(g.cls))
  check('Methods data dictionary: UN Comtrade still approved, no group unlisted', !!comtrade && /manifest-approved/.test(comtrade.cls) && unlisted.length === 0, JSON.stringify({ comtrade, unlisted }))
  const choice = await page.evaluate(() => [...document.querySelectorAll('#choices li')].find((li) => li.textContent.includes('2025 FDI'))?.textContent.replace(/\s+/g, ' ').trim() ?? null)
  check('Methods: the 2025 FDI value is "drawn lighter"', !!choice && choice.includes('drawn lighter and marked preliminary') && !choice.includes('drawn apart'), choice)
  check('Prompt Log and Methods console has no warnings or errors', messages.length === 0, messages.join(' || '))
  await ctx.close()
}

await browser.close()
fs.writeFileSync(path.join(OUT, '..', 'render_check.txt'), `${results.join('\n')}\n${failures} failed\n`)
console.log(`${failures} failed`)
process.exit(failures ? 1 : 0)
