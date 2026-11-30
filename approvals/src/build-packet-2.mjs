// Packet 2 for the group (EC391 Senegal Country App, Group 1). Task P2-BUILD.
//
// The packet text lives here, once. Running this script writes:
//   approvals/src/Packet-2-Senegal-App-Review.html  the PDF's source
//   approvals/Packet-2-Senegal-App-Review.pdf       one Letter page, printed by Google Chrome
//   approvals/Packet-2-questions.md                 the same areas and questions as plain text,
//                                                   for the record and as a paste fallback
// Checks: the rendered text has no em dash, en dash or semicolon, the content fits on one
// page, and the PDF has exactly one page. With --check-links it also opens every link on the
// live site in a fresh tab and checks that the page loads and that its anchor is in view.
//
// Run:  node /Users/caydenkhullar/Projects/ec391-senegal-app/approvals/src/build-packet-2.mjs [--check-links]
// To move the reply-by date, edit REPLY_BY and REPLY_BY_DAY below, re-run, and edit the
// message in approvals/APPROVALS.md (A5) to match.
// Cayden sends the packet. This script never sends anything to anyone.

import fs from 'node:fs'
import path from 'node:path'
import { createRequire } from 'node:module'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const require = createRequire(path.join(ROOT, 'app/package.json'))
const { chromium } = require('playwright-core')

const OUT_HTML = path.join(ROOT, 'approvals/src/Packet-2-Senegal-App-Review.html')
const OUT_PDF = path.join(ROOT, 'approvals/Packet-2-Senegal-App-Review.pdf')
const OUT_MD = path.join(ROOT, 'approvals/Packet-2-questions.md')

// Dates. The plan said send Fri Nov 20, reply by Tue Nov 24. The build ran late, so the
// orchestrator moved them (Nov 29): Cayden sends Mon Nov 30, replies by Wed Dec 2, 11:59pm.
const SITE = 'https://ec391-senegal-app.vercel.app' // top of README.md
const SITE_SHORT = 'ec391-senegal-app.vercel.app'
const REPLY_BY = 'Wed Dec 2, 11:59pm'
const REPLY_BY_DAY = 'Wed Dec 2'
// Packet 3 moved earlier by Cayden on Nov 29 (inbox/processed/schedule-earlier.md).
const P3_SEND = 'Thu Dec 3'
const P3_REPLY = 'Fri Dec 4'
const DEADLINE = 'Fri Dec 11'
const CHART_COUNT = fs.readdirSync(path.join(ROOT, 'charts')).filter((f) => f.endsWith('.json')).length

// Page margins in inches, shared by the @page rule and the fit check.
const M = { top: 0.42, right: 0.5, bottom: 0.4, left: 0.5 }

// The five review areas from TEAM.md. Reviewers stay blank until someone claims an area.
// Anchors are the heading ids read from the live site (reviews/wave6/scratch/p2_live_routes.json).
// Questions come from each area's rows in RUBRIC-CHECKLIST.md.
const AREAS = [
  {
    name: 'Country profile and governance',
    sections: 'Sections 1 and 2',
    pages: ['/profile', '/macro'],
    questions: [
      {
        ref: '1.2',
        href: '/profile#1-2-how-did-the-economy-get-here-phases-and-structural',
        text: 'Do the five phases since 1960 read clearly? Could you say in one sentence why income per person barely grew?',
      },
      {
        ref: '2.2',
        href: '/macro#2-2-how-many-people-are-poor-and-how-unequal-is-senegal',
        text: 'Poverty is shown at $3.00 and $2.15 a day, in separate charts. Is it clear which is which, and why both are there?',
      },
      {
        ref: '2.3 and 2.7',
        href: '/macro#2-7-every-index-at-a-glance-ranks-and-what-they-mean-for',
        text: 'Her rubric wants a world rank, a regional rank and what it means for trade and investment on every index. Does 2.7 give all three? Is it clear why B-READY has no overall rank?',
      },
      {
        ref: 'Laptop and phone',
        href: '/macro#2-4-how-well-governed-is-senegal-the-six-wgi-dimensions',
        text: 'Can you read all six labels on the radar in 2.4? On your phone, does the 2.7 table scroll sideways cleanly?',
      },
    ],
  },
  {
    name: 'Openness, trade patterns and gravity',
    sections: 'Section 3 + gravity',
    pages: ['/trade', '/trade#gravity'],
    questions: [
      {
        ref: '3.2',
        href: '/trade#3-2-trade-balance-goods-and-services-charted-separately',
        text: 'Are goods and services balances charted apart, as she asks? Is it clear both ran a deficit every year from 2003 to 2023?',
      },
      {
        ref: '3.3 to 3.5',
        href: '/trade#3-3-what-senegal-exports-and-imports',
        text: 'Could you now tell a classmate in two sentences what Senegal sells, who buys it, and whether it leans on one or two partners? If not, why not?',
      },
      {
        ref: '3.7',
        href: '/trade#gravity',
        text: 'Gravity leads with OLS, her Problem Set 1 method, with PPML as a check. Is "Our regression in plain English" clear? Would you question how any coefficient is explained?',
      },
      {
        ref: 'Laptop and phone',
        href: '/trade',
        text: 'This is our longest page. Would you fold or cut any part? Do its charts and tables read well on your phone?',
      },
    ],
  },
  {
    name: 'Comparative advantage and value chains',
    sections: 'Sections 4 and 5',
    pages: ['/comparative-advantage', '/value-chains'],
    questions: [
      {
        ref: '4.1',
        href: '/comparative-advantage#4-1-where-does-senegal-have-a-comparative-advantage',
        text: 'Wigs (HS 67) lead the RCA top five and stay there. Does "Why wigs top the list" explain it clearly enough?',
      },
      {
        ref: '4.3 and 4.4',
        href: '/comparative-advantage#4-3-labour-abundant-capital-abundant-or-resource-rich',
        text: 'Is the answer convincing: labour-abundant, capital-scarce, and an RCA that fits Heckscher-Ohlin only on the resource side? Is the Bangladesh and Viet Nam test clear?',
      },
      {
        ref: '5.2 and 5.3',
        href: '/value-chains#5-2-how-much-does-senegal-take-part-in-global-value-chains',
        text: 'Can you tell from the page what backward and forward participation mean? Does the "sources disagree" box explain why we follow TiVA and say Senegal leans downstream?',
      },
      {
        ref: 'Laptop and phone',
        href: '/comparative-advantage#4-1-where-does-senegal-have-a-comparative-advantage',
        text: 'Is the 4.1 RCA heatmap easy to read on your laptop and phone? Do the numbers in its cells match the text?',
      },
    ],
  },
  {
    name: 'FDI and trade policy',
    sections: 'Sections 6 and 7',
    pages: ['/fdi', '/trade-policy'],
    questions: [
      {
        ref: '6.1',
        href: '/fdi#6-1-fdi-inflows-relative-to-gdp-over-20-years',
        text: '2025 FDI is drawn apart as preliminary. Is that point clearly labeled and explained, or does it look like a mistake?',
      },
      {
        ref: '6.3 and 6.5',
        href: '/fdi#6-3-fdi-by-sector',
        text: "No source publishes Senegal's FDI stock by sector, so 6.3 uses 2024 loans by sector and the WAEMU-wide stock. Is that limit plain? Does 6.5 (mainly resource-seeking) follow?",
      },
      {
        ref: '7.1 to 7.3',
        href: '/trade-policy#7-1-is-senegal-in-the-wto-and-how-high-are-its-tariffs',
        text: 'Is it clear Senegal applies the ECOWAS common tariff, not its own, and how WAEMU, ECOWAS and the AfCFTA differ?',
      },
      {
        ref: '7.5 to 7.7',
        href: '/trade-policy#7-5-how-many-investment-treaties-does-senegal-have-and-with',
        text: 'Treaties, special economic zones and restrictions: is anything hard to follow, or missing that you expected from class?',
      },
      {
        ref: 'Laptop and phone',
        href: '/trade-policy#7-2-which-trade-agreements-does-senegal-have',
        text: 'On your phone, do the long tables, like the agreements table in 7.2, scroll and read well?',
      },
    ],
  },
  {
    name: 'Case study and home page',
    sections: 'Section 9 + home',
    pages: ['/case-study', '/'],
    questions: [
      {
        ref: '9.1',
        href: '/case-study#9-1-the-episode-a-new-oil-exporter-with-a-fixed-exchange',
        text: 'Does 9.1 make clear why this episode is distinctive: oil arriving into a currency pegged to the euro and a hidden-debt crisis?',
      },
      {
        ref: 'The test and the verdict',
        href: '/case-study#what-dutch-disease-is-and-why-the-peg-changes-the-test',
        text: 'Is "What Dutch disease is, and why the peg changes the test" clear to a classmate? Does the verdict (none visible yet, the live risk is fiscal) follow from the charts?',
      },
      {
        ref: 'What to watch',
        href: '/case-study#what-to-watch',
        text: 'Is the "What to watch" table useful and easy to find? Do the ten limits read as honest without undercutting the page?',
      },
      {
        ref: 'Home',
        href: '/',
        text: 'Read the home page as the professor would. Do the five findings tell a clear story? Is anything confusing or repeated?',
      },
      {
        ref: 'Laptop and phone',
        href: '/case-study',
        text: 'On your phone, does anything on the home page or the case study look broken, cut off or hard to read?',
      },
    ],
  },
]

const STEPS = [
  ['Claim one area', "in the group chat if you haven't yet. First come, first served."],
  ['Open your pages on a laptop and on your phone.', "Jump to the parts your questions name. You don't need to read every chart."],
  [
    'Reply in the group chat',
    'with your area, a short answer to each question, then "Approve" or "Approve with fixes". For each fix, give the page, the question number and what to change.',
  ],
]

const NOTES =
  'Agents re-checked every number against the raw data, so judge whether your pages make sense, answer her questions and look right. ' +
  'Skip anything marked "pending clearance" (it waits on the professor). If a "From class" box doesn\'t match a lecture you remember, say so.'

// ---------------------------------------------------------------- HTML

const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
const url = (p) => SITE + (p === '/' ? '/' : p)
const link = (p, text) => `<a href="${url(p)}">${esc(text)}</a>`
const pageText = (p) => (p === '/' ? '/ (home)' : p)

function areaHtml(area, i) {
  const pages = area.pages.map((p) => link(p, pageText(p))).join(' and ')
  const qs = area.questions
    .map((q) => `<li><span class="ref">${link(q.href, q.ref)}.</span> ${esc(q.text)}</li>`)
    .join('\n        ')
  return `
    <section class="area">
      <div class="area-head">
        <div class="area-name">${i + 1}. ${esc(area.name)} <span class="secs">(${esc(area.sections)})</span></div>
        <div class="area-pages">${pages}</div>
        <div class="area-rev">Reviewer: <span class="blank"></span></div>
      </div>
      <ol class="qs">
        ${qs}
      </ol>
    </section>`
}

const html = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Packet 2 of 3: Senegal Country App review (EC391, Group 1)</title>
<style>
  @page { size: Letter; margin: ${M.top}in ${M.right}in ${M.bottom}in ${M.left}in; }
  * { box-sizing: border-box; }
  html, body { margin: 0; padding: 0; }
  body { font-family: Helvetica, Arial, sans-serif; font-size: 8.6pt; line-height: 1.27; color: #222; }
  a { color: #17569b; text-decoration: none; }
  h1 { font-size: 16.5pt; color: #1d4d3a; text-align: center; margin: 0 0 1pt; }
  .sub { text-align: center; color: #555; font-size: 9.4pt; margin: 0 0 5pt; }
  .sub b { color: #222; }
  h2 { font-size: 10.6pt; font-style: italic; color: #1d4d3a; margin: 7pt 0 2.5pt; }
  .live { background: #e8f3ec; border: 1px solid #c9ddd0; padding: 4pt 7pt; font-size: 9pt; }
  .live a { font-weight: bold; }
  ol.steps { margin: 0 0 2pt; padding-left: 15pt; }
  ol.steps li { margin: 0 0 1pt; }
  .notes { margin: 2pt 0 0; color: #333; }
  .area { border: 1px solid #c9d6ce; margin: 0 0 4.5pt; break-inside: avoid; }
  .area-head { display: flex; gap: 6pt; align-items: baseline; background: #e8f3ec; border-bottom: 1px solid #c9d6ce; padding: 2.5pt 6pt; }
  .area-name { flex: 0 0 auto; font-weight: bold; font-size: 9.2pt; }
  .secs { font-weight: normal; color: #555; font-size: 8.4pt; }
  .area-pages { flex: 1 1 auto; font-size: 8.5pt; }
  .area-pages a { white-space: nowrap; }
  .area-rev { flex: 0 0 auto; font-size: 8.6pt; color: #333; white-space: nowrap; }
  .blank { display: inline-block; width: 54pt; border-bottom: 1px solid #555; height: 9pt; vertical-align: bottom; }
  ol.qs { margin: 2.5pt 0 3pt; padding-left: 17pt; }
  ol.qs li { margin: 0 0 1.3pt; padding-right: 4pt; }
  .ref { font-weight: bold; }
  .foot { margin: 5pt 0 0; padding: 4pt 7pt 0; border-top: 2px solid #1d4d3a; font-size: 8.9pt; }
</style>
</head>
<body>
  <h1>EC391 Country App, Group 1: Senegal</h1>
  <p class="sub">Packet 2 of 3: review your pages on the live draft. Please reply by <b>${esc(REPLY_BY)}</b>. No reply counts as approval.</p>
  <div class="live">Live draft: ${link('/', SITE_SHORT)}. Every section is built, with ${CHART_COUNT} charts made by our own code from raw data.</div>

  <h2>How to review (30 to 45 minutes)</h2>
  <ol class="steps">
    ${STEPS.map(([b, rest]) => `<li><b>${esc(b)}</b> ${esc(rest)}</li>`).join('\n    ')}
  </ol>
  <p class="notes">${esc(NOTES)}</p>

  <h2>The five review areas and your questions (click a bold label to open that part of the site)</h2>
  ${AREAS.map(areaHtml).join('\n')}

  <p class="foot"><b>Reply by ${esc(REPLY_BY)}. No reply by ${esc(REPLY_BY_DAY)} counts as approval.</b> Your claim and your reply go into our contributions log, the record behind the peer survey. Packet 3, the final sign-off, comes ${esc(P3_SEND)} (reply by ${esc(P3_REPLY)}). Due ${esc(DEADLINE)}.</p>
</body>
</html>
`

// ---------------------------------------------------------------- questions file (plain text)

const md = [
  '# Packet 2: review areas and questions',
  '',
  'Generated by `approvals/src/build-packet-2.mjs` from the same text as `approvals/Packet-2-Senegal-App-Review.pdf`. Edit the script, not this file.',
  '',
  `Live draft: ${SITE}`,
  '',
  `Reply by ${REPLY_BY}. No reply by ${REPLY_BY_DAY} counts as approval.`,
  '',
  ...AREAS.flatMap((a, i) => [
    `## ${i + 1}. ${a.name} (${a.sections})`,
    '',
    'Reviewer: ___',
    '',
    `Pages: ${a.pages.map((p) => url(p)).join(' and ')}`,
    '',
    ...a.questions.map((q, j) => `${j + 1}. (${q.ref}) ${q.text}`),
    '',
  ]),
].join('\n')

// ---------------------------------------------------------------- build and check

const BANNED = [
  ['—', 'em dash'],
  ['–', 'en dash'],
  [';', 'semicolon'],
]
function bannedIn(label, text) {
  const found = BANNED.filter(([ch]) => text.includes(ch)).map(([, name]) => name)
  if (found.length) throw new Error(`${label} contains: ${found.join(', ')}`)
}

fs.mkdirSync(path.dirname(OUT_HTML), { recursive: true })
fs.writeFileSync(OUT_HTML, html)
bannedIn('questions file', md)
fs.writeFileSync(OUT_MD, md)

const browser = await chromium.launch({ executablePath: CHROME, headless: true })
try {
  const widthPx = Math.round((8.5 - M.left - M.right) * 96)
  const page = await browser.newPage({ viewport: { width: widthPx, height: 1000 } })
  await page.goto('file://' + OUT_HTML)
  await page.emulateMedia({ media: 'print' })

  const text = await page.evaluate(() => document.body.innerText)
  bannedIn('rendered packet text', text)

  const contentPx = await page.evaluate(() => Math.ceil(document.body.getBoundingClientRect().height))
  const printablePx = Math.floor((11 - M.top - M.bottom) * 96)
  console.log(`content height ${contentPx}px of ${printablePx}px printable (${((100 * contentPx) / printablePx).toFixed(1)}%)`)
  if (contentPx > printablePx) throw new Error('content is taller than one page')

  await page.pdf({ path: OUT_PDF, printBackground: true, preferCSSPageSize: true })
  const pdf = fs.readFileSync(OUT_PDF).toString('latin1')
  const pages = (pdf.match(/\/Type\s*\/Page(?!s)/g) || []).length
  console.log(`PDF written: ${OUT_PDF} (${fs.statSync(OUT_PDF).size} bytes, ${pages} page${pages === 1 ? '' : 's'})`)
  if (pages !== 1) throw new Error(`PDF has ${pages} pages, expected 1`)
  console.log(`HTML: ${OUT_HTML}`)
  console.log(`Questions: ${OUT_MD}`)
  console.log(`Areas: ${AREAS.length}, questions per area: ${AREAS.map((a) => a.questions.length).join(', ')}`)

  if (process.argv.includes('--check-links')) {
    const hrefs = ['/', ...AREAS.flatMap((a) => [...a.pages, ...a.questions.map((q) => q.href)])]
    let failed = 0
    for (const h of [...new Set(hrefs)]) {
      const tab = await browser.newPage({ viewport: { width: 1440, height: 900 } })
      const resp = await tab.goto(url(h), { waitUntil: 'networkidle', timeout: 60000 })
      await tab.waitForSelector('h1', { timeout: 30000 })
      let verdict = 'ok'
      const hash = h.includes('#') ? h.split('#')[1] : null
      if (hash) {
        await tab.waitForTimeout(1500)
        const top = await tab.evaluate((id) => {
          const el = document.getElementById(id)
          return el ? Math.round(el.getBoundingClientRect().top) : null
        }, hash)
        if (top === null) verdict = 'ANCHOR MISSING'
        else if (top < -20 || top > 400) verdict = `anchor not in view (top ${top}px)`
        else verdict = `ok, anchor at ${top}px`
      }
      if (!resp || resp.status() !== 200) verdict = `HTTP ${resp ? resp.status() : 'none'}`
      if (!verdict.startsWith('ok')) failed += 1
      console.log(`${verdict.padEnd(26)} ${url(h)}`)
      await tab.close()
    }
    console.log(failed ? `${failed} link(s) failed` : 'all links ok')
    if (failed) process.exitCode = 1
  }
} finally {
  await browser.close()
}
