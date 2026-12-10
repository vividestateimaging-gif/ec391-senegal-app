// Packet 3 for the group (EC391 Senegal Country App, Group 1). Task P3-BUILD.
//
// Packet 3 is the final sign-off on the finished site. The packet text lives here, once.
// Running this script writes:
//   approvals/src/Packet-3-Senegal-App-Final.html  the PDF's source
//   approvals/Packet-3-Senegal-App-Final.pdf       one Letter page, printed by Google Chrome
//   approvals/Packet-3-message.md                  the group-chat message, ready to paste, then the
//                                                  whole packet as plain text (paste fallback)
// Every number in the packet is read from a repo file when the script runs, and the TRACE list it
// prints gives the file and line of each. If a file no longer says what the packet says, the build
// stops before writing anything.
// Checks: no em dash, en dash or semicolon and no internal ids or file names in the group-facing
// text, the content fits on one page, and the PDF has exactly one page.
//   --check-links   also opens every packet link on the live site and checks that the page loads
//                   and that its anchor is in view
//   --list-anchors  only prints the heading anchors of each live page, then stops (read-only)
//   --measure       prints the height of each block (it also prints when the page is too tall)
//
// Run:  node /Users/caydenkhullar/Projects/ec391-senegal-app/approvals/src/build-packet-3.mjs [--check-links | --list-anchors | --measure]
//
// To move the reply-by time, edit REPLY_BY below and re-run. The PDF and the message change
// together. Then update the A6 row in approvals/APPROVALS.md.
// Cayden sends the packet. This script never sends anything to anyone.

import fs from 'node:fs'
import path from 'node:path'
import { createRequire } from 'node:module'

// THE ONE DATE TO CHANGE. Set Thu Dec 10, about 1:30am ET, by the orchestrator: replies by
// Fri Dec 11, 12pm ET, which leaves time to freeze, build the bundle and upload before DEADLINE.
const REPLY_BY = 'Fri Dec 11, 12pm ET'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const require = createRequire(path.join(ROOT, 'app/package.json'))
const { chromium } = require('playwright-core')

const OUT_HTML = path.join(ROOT, 'approvals/src/Packet-3-Senegal-App-Final.html')
const OUT_PDF = path.join(ROOT, 'approvals/Packet-3-Senegal-App-Final.pdf')
const OUT_MD = path.join(ROOT, 'approvals/Packet-3-message.md')

const SITE = 'https://ec391-senegal-app.vercel.app' // top of README.md
const SITE_SHORT = 'ec391-senegal-app.vercel.app'
const DEADLINE = 'Fri Dec 11, 11:59pm ET' // CLAUDE.md, DECISIONS.md C5
const ARGS = process.argv.slice(2)

// Page margins in inches, shared by the @page rule and the fit check.
const M = { top: 0.4, right: 0.5, bottom: 0.38, left: 0.5 }

// ---------------------------------------------------------------- --list-anchors (read-only)

const ROUTES = ['/', '/profile', '/macro', '/trade', '/comparative-advantage', '/value-chains', '/fdi', '/trade-policy', '/case-study', '/methods', '/prompt-log']

if (ARGS.includes('--list-anchors')) {
  const browser = await chromium.launch({ executablePath: CHROME, headless: true })
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } })
    for (const route of ROUTES) {
      const resp = await page.goto(SITE + route, { waitUntil: 'networkidle', timeout: 60000 })
      await page.waitForSelector('h1', { timeout: 30000 })
      const ids = await page.evaluate(() =>
        [...document.querySelectorAll('h2[id], h3[id], section[id], [id="gravity"]')].map((el) => {
          const head = el.matches('section, div') ? el.querySelector('h1, h2, h3') : el
          return `#${el.id}  |  ${(head ? head.textContent : '').trim().slice(0, 80)}`
        }),
      )
      console.log(`\n${route}  (HTTP ${resp ? resp.status() : 'none'})`)
      for (const line of ids) console.log('  ' + line)
    }
  } finally {
    await browser.close()
  }
  process.exit(0)
}

// ---------------------------------------------------------------- numbers and facts, traced

const TRACE = []
const read = (rel) => fs.readFileSync(path.join(ROOT, rel), 'utf8')
const lineAt = (text, index) => text.slice(0, index).split('\n').length

// Find a phrase (string) or a pattern (regex) in a repo file, record file and line, stop if missing.
function source(rel, pattern, what) {
  const text = read(rel)
  let m = null
  if (typeof pattern === 'string') {
    const i = text.indexOf(pattern)
    if (i >= 0) m = Object.assign([pattern], { index: i })
  } else {
    m = text.match(pattern)
  }
  if (!m) {
    throw new Error(
      `Trace failed (${what}): ${rel} no longer contains ${pattern}. ` +
        'Check the packet text against that file, fix the packet or the pattern, then re-run.',
    )
  }
  TRACE.push(`${what}: ${rel}:${lineAt(text, m.index)}`)
  return m
}
const num = (m, i) => Number(m[i])
const fmt = (n) => n.toLocaleString('en-US')

// The final full recheck, Dec 9 to 10.
const VER = source('reviews/verify-report.md', /\*\*Summary: (\d+) checks, (\d+) match, (\d+) mismatch/, 'number checks and mismatches')
const CHECKS = num(VER, 1)
const MISMATCHES = num(VER, 3)
source('reviews/verify-report.md', 'Dates: 2026-12-09 to 2026-12-10', 'recheck ran Dec 9 to 10')
const OLD = source(
  'reviews/verify-report.md',
  /say "Of the (\d+) industries in the table, (\d+) rose by a quarter or more and (\d+) fell by a fifth or more"/,
  'the one mismatch and its old counts',
)
const OLD_ROSE = num(OLD, 2)
const OLD_FELL = num(OLD, 3)
const CLA = source('reviews/claims-report.md', /(\d+) claims checked: (\d+) supported, (\d+) wrong, (\d+) unsupported/, 'claims checked, wrong, unsupported')
const CLAIMS = num(CLA, 1)
const WRONG = num(CLA, 3)
const UNSUPPORTED = num(CLA, 4)
const VISIBLE = num(source('reviews/grade-report.md', /of the (\d+) visible points/, 'share of the grade the site is judged on'), 1)
const GRADE = num(source('reviews/grade-report.md', /call it (\d+) of 100/, 'AI grade estimate'), 1)
const SURVEY = num(source('reviews/grade-report.md', /\| Group management \(confidential survey\) \| (\d+) \| not graded/, 'peer survey share'), 1)
source('reviews/grade-report.md', 'deploy commit f252922 of Dec 9', 'grade ran on the Dec 9 deploy, before the two fixes')
source('queue/run-log.md', 'DEPLOY-1210 (main): dpl_Aq2uLpDTES4HzVw2fJaRc3sSXAf1, production, Ready', 'both fixes live Dec 10')
source('reviews/verify-report.md', '**Flags (wording, citation or footnote, not wrong numbers):**', 'small flags logged, not wrong numbers')
source('reviews/claims-report.md', '## Caveats (supported in substance, but Cayden should know)', 'claim caveats logged, supported in substance')

// The section 4 fix (the one mismatch) and the section 9 fix.
const S4 = source(
  'content/s4.md',
  /Of the (\d+) industries in the table, (\d+) rose by a quarter or more between 2013 and 2023, counting the \d+ new advantages, and (\d+) fell by a fifth or more/,
  'section 4.2 fixed counts (page)',
)
const INDUSTRIES = num(S4, 1)
const ROSE = num(S4, 2)
const FELL = num(S4, 3)
const STABLE = num(source('content/s4.md', /The other (\d+) were stable/, 'section 4.2 stable count'), 1)
source('charts/s4-rca-shift-hs4.json', `${ROSE} rose by a quarter or more`, 'section 4.2 fixed counts (chart)')
source(
  'charts/s9-what-to-watch.json',
  "the IMF and World Bank ratios in the revenue, debt and current account rows are each source's own, on its own GDP",
  'section 9 watch table GDP note',
)

// The packet's story rests on these. If a report changes, rewrite the text before re-running.
if (MISMATCHES !== 1 || WRONG !== 0 || UNSUPPORTED !== 0) throw new Error('The recheck counts changed. Rewrite RECHECK and the message first.')
if (VISIBLE + SURVEY !== 100) throw new Error(`Grade shares do not add up to 100: ${VISIBLE} + ${SURVEY}`)
if (ROSE + FELL + STABLE !== INDUSTRIES) throw new Error('Section 4.2 counts do not add up')

// What changed since Packet 2 (DECISIONS.md Gate 3, D-final, Clearances final, the s7 restore).
source('inbox/processed/done-2026-12-07.md', 'sent, and approved by the group', 'Packet 2 approved by the group (Cayden, Dec 7)')
source('DECISIONS.md', 'Ramondo has not answered the source questions', 'no answer on sources, fallbacks final')
source('reviews/claims-report.md', '0 pending-clearance tags or wording left on the site', 'no pending clearance tags left')
source('app/src/pages/MethodsPage.tsx', '<h3 id="about-our-sources">About our sources</h3>', 'Methods "About our sources" note')
source('DECISIONS.md', 'Fold each "A note on the data" block', 'data notes fold')
source('DECISIONS.md', 'no file paths or internal ids in chart notes', 'plain words in chart notes')
source('queue/run-log.md', 'radar label not clipped at 1280 and 1440 px', '2.4 radar label fix')
source('queue/run-log.md', 's2-bready-topics sources for all 16 series shown', 'business climate chart sources')
source('content/s2.md', 'with $3.00 as the main measure and $2.15 alongside', 'both poverty lines')
source('content/s3.md', /the partner patterns of 3\.4 and 3\.5[^\n]*\n\n## A note on the data/, 'gravity lead-in above the folded note')
source('content/gravity.md', 'Great-circle distance between Dakar and the partner capital, from World Bank coordinates', 'gravity distances')
source('content/gravity.md', 'We did not use the CEPII Gravity dataset', 'CEPII not used')
source('queue/run-log.md', 'heatmap prints true RCA', 'heatmap prints the true RCA')
const WEST_AFRICA = num(source('content/s4.md', /Senegal ranks 1 of (\d+) West African exporters in our HS 4 data/, 'HS 4 ranks among West African economies'), 1)
source('content/s4.md', 'hairpieces (HS 67, RCA', 'HS 67 called hairpieces')
source('content/s6.md', 'the Sub-Saharan lines include Sudan in 2003 to 2011', 'Sudan in the regional line')
source('queue/run-log.md', 'Legend fixed in the chart files', 'one legend entry per country')
source('queue/run-log.md', 'no quoted ratio moved', 'no quoted FDI ratio moved')
const ROO = num(source('content/s7.md', /at least (\d+)% of its ex-factory price before tax is value added inside the bloc/, 'rules of origin in 7.2'), 1)
const TAX = num(source('content/s7.md', /pay a (\d+)% tax on the turnover they make inside Senegal/, 'zone tax'), 1)
source('content/s7.md', "Senegal ratified it on 12 March 2019 (official text, outside the course's approved source list)", 'AfCFTA status, labeled')
source('content/s7.md', "AGOA was extended to 31 December 2028 by Public Law 119-103, signed on 2 September 2026 (official text, outside the course's approved source list)", 'AGOA end date, labeled')
source('content/s7.md', "can have their approval withdrawn if they miss the export threshold (official text, outside the course's approved source list)", 'zone tax, labeled')
source('content/s7.md', 'No computed number, rank or chart series depends on them', 'no number depends on the official texts')
source('content/s9.md', /\*\*The verdict so far:[^\n]*\n\n## What to watch\n/, '"What to watch" right after the opening verdict')
source('content/s9.md', '### Ghana as a rough guide', 'Ghana added as a rough guide')
source('content/home.md', 'First oil from the offshore Sangomar field on 11 June 2024', 'home oil and gas date 1 of 3')
source('content/home.md', 'The first gas well at Grand Tortue Ahmeyim opened on 31 December 2024', 'home oil and gas date 2 of 3')
source('content/home.md', 'first records liquefied natural gas exports', 'home oil and gas date 3 of 3')
source('queue/run-log.md', 'Years added to other home numbers', 'home numbers give their year')
source('app/src/pages/PromptLogPage.tsx', "id: 'ai-checks'", 'AI checks on the Prompt Log page')
const CHART_COUNT = fs.readdirSync(path.join(ROOT, 'charts')).filter((f) => f.endsWith('.json')).length
TRACE.push(`chart count (${CHART_COUNT}): charts/*.json`)

// ---------------------------------------------------------------- the packet text

// [[label|/path#anchor]] becomes a link in the PDF and "label (full URL)" in plain text.
const CHANGES = [
  [
    'Everywhere',
    'The professor never answered our source questions, so the course-approved fallbacks are final and the "pending clearance" tags are gone. ' +
      'Methods explains it in [["About our sources"|/methods#about-our-sources]]. Data notes fold. Chart notes use plain words.',
  ],
  [
    'Sections 1 and 2',
    'The 2.4 radar no longer cuts off a label. The business climate chart names a source for every series. ' +
      'Both poverty lines stay, $3.00 a day as the main line and $2.15 beside it.',
  ],
  ['Section 3 and gravity', 'The lead-in to gravity sits above the folded data note. Distances stay great-circle distances between capitals.'],
  [
    'Section 4',
    "The heatmap prints each cell's true RCA. Two new HS 4 tables show the top five industries and the shift since 2013, " +
      `ranked among ${WEST_AFRICA} West African economies only. HS 67 is now called hairpieces.`,
  ],
  ['Section 6', 'The Sub-Saharan Africa line now includes Sudan for 2003 to 2011, and each country has one legend entry. No quoted ratio moved.'],
  [
    'Section 7',
    `7.2 adds rules of origin (WAEMU's ${ROO}% value-added rule). Three facts come from official texts outside the approved list: ` +
      `Senegal's AfCFTA status, AGOA's end date and the ${TAX}% zone tax. Each is labeled, and no number or chart depends on them. ` +
      'Other facts that rested only on such texts were dropped or moved to an approved source.',
  ],
  [
    'Section 9 and home',
    '"What to watch" now follows the opening verdict. Ghana is added as a rough guide, not a forecast. ' +
      'Home gives three separate oil and gas dates and a year for its numbers.',
  ],
]

const mismatchWord = MISMATCHES === 1 ? 'mismatch' : 'mismatches'
const RECHECK = [
  [
    'Numbers',
    `${fmt(CHECKS)} checks against the raw data found ${MISMATCHES} ${mismatchWord}, a count in section 4.2. Now fixed: of ${INDUSTRIES} industries, ` +
      `${ROSE} rose by a quarter or more and ${FELL} fell by a fifth or more (it said ${OLD_ROSE} and ${OLD_FELL}). The other ${STABLE} were stable.`,
  ],
  ['Claims', `${CLAIMS} facts, dates and rankings checked against their sources. ${WRONG} wrong, ${UNSUPPORTED} unsupported.`],
  ['One more fix', `Section 9's "What to watch" table now says its IMF and World Bank ratios use each source's own GDP, like the other section 9 charts.`],
  ['Live', 'Both fixes went live on Dec 10. A few small wording and citation flags stay logged for Cayden, none of them a wrong number or claim.'],
  [
    'Grade estimate',
    `An AI grader, marking the site as we expect the professor to, gave about ${GRADE} out of 100 on the ${VISIBLE}% of the grade the site covers. ` +
      `It is an AI estimate, not her grade, made before the two fixes. The other ${SURVEY}% is our peer survey.`,
  ],
]

const SUBMIT =
  'The site link, plus our [[prompt log|/prompt-log]] and our [[AI checks|/prompt-log#ai-checks]], where we log the AI mistakes we caught. ' +
  'Both are on the Prompt Log page.'

const STEPS = [
  ['Look over your pages from Packet 2', "on a laptop and a phone, and answer your area's questions. No area yet? Take any one."],
  ['Reply in the group chat', 'with "Approve", or list only what is wrong, broken or misleading, and where. Style ideas can wait.'],
  ['Add one line on what you did', 'for the project, so Cayden can add your row to our contributions log.'],
]

// The five review areas from TEAM.md and Packet 2. Reviewers stay blank: no one's claim is on record.
// Anchors were read from the live site with --list-anchors.
const AREAS = [
  {
    name: 'Country profile and governance',
    sections: 'Sections 1 and 2',
    pages: ['/profile', '/macro'],
    questions: [
      {
        ref: '2.4',
        href: '/macro#2-4-how-well-governed-is-senegal-the-six-wgi-dimensions',
        text: 'The radar used to cut off a label. Can you read all six labels now, on your laptop and on your phone?',
      },
      {
        ref: '2.2',
        href: '/macro#2-2-how-many-people-are-poor-and-how-unequal-is-senegal',
        text: 'Poverty keeps both lines, $3.00 a day as the main one and $2.15 beside it, in separate charts. Is that clear?',
      },
    ],
  },
  {
    name: 'Openness, trade patterns and gravity',
    sections: 'Section 3 + gravity',
    pages: ['/trade', '/trade#gravity'],
    questions: [
      {
        ref: 'Into 3.7',
        href: '/trade#a-note-on-the-data',
        text: 'The paragraph just above the folded "A note on the data" leads into gravity. Does it read smoothly now?',
      },
      {
        ref: '3.7',
        href: '/trade#gravity',
        text: '"Data and limits" at the end of 3.7 says how distance is measured and why we skipped the CEPII data. Is that clear?',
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
        text: "The heatmap now prints each cell's true RCA, and HS 67 is called hairpieces. Do the cells match the text?",
      },
      {
        ref: '4.2',
        href: '/comparative-advantage#4-2-has-comparative-advantage-shifted-over-the-past-decade',
        text: `Does the fixed count (${ROSE} of ${INDUSTRIES} industries rose by a quarter or more, ${FELL} fell by a fifth or more) match the HS 4 table?`,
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
        text: 'With Sudan now in the regional line and one legend entry per country, do the 6.1 charts read cleanly?',
      },
      {
        ref: '7.2',
        href: '/trade-policy#7-2-which-trade-agreements-does-senegal-have',
        text: 'Is the new paragraph on rules of origin clear?',
      },
      {
        ref: '7.2, 7.3, 7.6',
        href: '/trade-policy#7-6-do-special-economic-zones-draw-foreign-investment',
        text: `Three facts end with "(official text, outside the course's approved source list)". Is that label clear?`,
      },
    ],
  },
  {
    name: 'Case study and home page',
    sections: 'Section 9 + home',
    pages: ['/case-study', '/'],
    questions: [
      {
        ref: 'Verdict',
        href: '/case-study#what-to-watch',
        text: '"What to watch" now sits right after the verdict, and Ghana is a new rough guide. Do the charts still back the verdict?',
      },
      {
        ref: 'Home',
        href: '/',
        text: 'The page now has three separate oil and gas dates and a year on its numbers. Do the five findings read clearly?',
      },
    ],
  },
]

const FOOT_BOLD = `Reply by ${REPLY_BY}. No reply by then counts as approval.`
const FOOT_REST =
  `Then the site is frozen, and Cayden uploads it before the deadline, ${DEADLINE}. ` +
  'Your reply and your line go into our contributions log, the record behind the peer survey.'
const FOOT = `${FOOT_BOLD} ${FOOT_REST}`

// ---------------------------------------------------------------- helpers

const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
const url = (p) => SITE + (p === '/' ? '/' : p)
const link = (p, text) => `<a href="${url(p)}">${esc(text)}</a>`
const pageText = (p) => (p === '/' ? '/ (home)' : p)
const LINK_RE = /\[\[([^|\]]+)\|([^\]]+)\]\]/g
function rich(s) {
  let out = ''
  let last = 0
  for (const m of s.matchAll(LINK_RE)) {
    out += esc(s.slice(last, m.index)) + link(m[2], m[1])
    last = m.index + m[0].length
  }
  return out + esc(s.slice(last))
}
const plain = (s) => s.replace(LINK_RE, (_, label, href) => `${label} (${url(href)})`)
const qCounts = AREAS.map((a) => a.questions.length)
const Q_MIN = Math.min(...qCounts)
const Q_MAX = Math.max(...qCounts)
const Q_RANGE = Q_MIN === Q_MAX ? `${Q_MIN}` : `${Q_MIN} or ${Q_MAX}`

// ---------------------------------------------------------------- HTML

function areaHtml(area, i) {
  const pages = area.pages.map((p) => link(p, pageText(p))).join(' and ')
  const qs = area.questions.map((q) => `<li><span class="ref">${link(q.href, q.ref)}.</span> ${esc(q.text)}</li>`).join('\n        ')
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
const listHtml = (rows) => rows.map(([lab, text]) => `<li><span class="lab">${esc(lab)}.</span> ${rich(text)}</li>`).join('\n      ')

const html = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Packet 3 of 3: Senegal Country App final sign-off (EC391, Group 1)</title>
<style>
  @page { size: Letter; margin: ${M.top}in ${M.right}in ${M.bottom}in ${M.left}in; }
  * { box-sizing: border-box; }
  html, body { margin: 0; padding: 0; }
  body { font-family: Helvetica, Arial, sans-serif; font-size: 8.5pt; line-height: 1.27; color: #222; }
  a { color: #17569b; text-decoration: none; }
  h1 { font-size: 16.5pt; color: #1d4d3a; text-align: center; margin: 0 0 1pt; }
  .sub { text-align: center; color: #555; font-size: 9.4pt; margin: 0 0 5pt; }
  .sub b { color: #222; }
  h2 { font-size: 10.4pt; font-style: italic; color: #1d4d3a; margin: 7pt 0 2.5pt; }
  .live { background: #e8f3ec; border: 1px solid #c9ddd0; padding: 4pt 7pt; font-size: 9pt; }
  .live a { font-weight: bold; }
  .cols { display: grid; grid-template-columns: 1.3fr 1fr; gap: 0 11pt; }
  ul.list { list-style: none; margin: 0; padding: 0; }
  ul.list li { margin: 0 0 2.6pt; }
  .lab { font-weight: bold; }
  .box { background: #f4f8f5; border: 1px solid #c9d6ce; padding: 3.5pt 6pt 1pt; }
  .submit { margin: 0; }
  ol.steps { margin: 0; padding-left: 15pt; }
  ol.steps li { margin: 0 0 1pt; }
  .area { border: 1px solid #c9d6ce; margin: 0 0 4.5pt; break-inside: avoid; }
  .area-head { display: flex; gap: 6pt; align-items: baseline; background: #e8f3ec; border-bottom: 1px solid #c9d6ce; padding: 2.5pt 6pt; }
  .area-name { flex: 0 0 auto; font-weight: bold; font-size: 9.1pt; }
  .secs { font-weight: normal; color: #555; font-size: 8.3pt; }
  .area-pages { flex: 1 1 auto; font-size: 8.4pt; }
  .area-pages a { white-space: nowrap; }
  .area-rev { flex: 0 0 auto; font-size: 8.5pt; color: #333; white-space: nowrap; }
  .blank { display: inline-block; width: 54pt; border-bottom: 1px solid #555; height: 9pt; vertical-align: bottom; }
  ol.qs { margin: 2.5pt 0 3pt; padding-left: 17pt; }
  ol.qs li { margin: 0 0 1.3pt; padding-right: 4pt; }
  .ref { font-weight: bold; }
  .foot { margin: 5pt 0 0; padding: 4pt 7pt 0; border-top: 2px solid #1d4d3a; font-size: 8.9pt; }
</style>
</head>
<body>
  <h1>EC391 Country App, Group 1: Senegal</h1>
  <p class="sub">Packet 3 of 3: final sign-off on the finished site. Please reply by <b>${esc(REPLY_BY)}</b>. No reply counts as approval.</p>
  <div class="live">Final site: ${link('/', SITE_SHORT)}. Every section is built, with ${CHART_COUNT} charts made by our own code from raw data.</div>

  <div class="cols">
    <div>
      <h2>What changed since Packet 2</h2>
      <ul class="list">
      ${listHtml(CHANGES)}
      </ul>
    </div>
    <div>
      <h2>What the final recheck found (Dec 9 to 10)</h2>
      <div class="box">
        <ul class="list">
      ${listHtml(RECHECK)}
        </ul>
      </div>
      <h2>What we submit</h2>
      <p class="submit">${rich(SUBMIT)}</p>
    </div>
  </div>

  <h2>What we ask, by ${esc(REPLY_BY)}</h2>
  <ol class="steps">
    ${STEPS.map(([b, rest]) => `<li><b>${esc(b)}</b> ${esc(rest)}</li>`).join('\n    ')}
  </ol>

  <h2>Your area and its questions (click a bold label to open that part of the site)</h2>
  ${AREAS.map(areaHtml).join('\n')}

  <p class="foot"><b>${esc(FOOT_BOLD)}</b> ${esc(FOOT_REST)}</p>
</body>
</html>
`

// ---------------------------------------------------------------- the message (plain text)

const areaPagesPlain = (a) =>
  a.pages
    .filter((p) => !p.includes('#'))
    .map((p) => (p === '/' ? `${SITE}/ (home page)` : url(p)))
    .join(' and ')

const MESSAGE = [
  `Hey everyone, this is the last round. Packet 3 is the final sign-off before we submit: ${SITE}`,
  '',
  'Thanks for approving Packet 2. Since then we finished the fixes, ran a final full recheck of every number and claim, and fixed what it found. ' +
    `The attached one-pager lists what changed on each page, with ${Q_RANGE} short questions for each area.`,
  '',
  'What the final recheck found:',
  `- ${fmt(CHECKS)} number checks against the raw data found ${MISMATCHES} ${mismatchWord}, a count in section 4. It's fixed, along with a missing GDP note in section 9, and both fixes are live.`,
  `- ${CLAIMS} facts and dates checked against their sources: ${WRONG} wrong, ${UNSUPPORTED} unsupported.`,
  '- A few small wording and citation flags are logged for me to look at. None of them is a wrong number or claim.',
  `- An AI grader put the site at about ${GRADE} out of 100 on the ${VISIBLE}% of the grade that comes from the site. ` +
    "That's an AI estimate, not the professor's grade, and it ran before the last two fixes.",
  '',
  'Two things to know:',
  '- The professor never answered our source questions, so we use the course-approved fallbacks, and the "pending clearance" tags are gone. ' +
    `The Methods page explains it under "About our sources": ${SITE}/methods#about-our-sources`,
  "- Three facts in section 7 (AfCFTA status, AGOA's end date and the zone tax) come from official texts outside the course's approved source list. " +
    'Each one is labeled where it appears, and no number or chart depends on them.',
  '',
  `What I need from each of you by ${REPLY_BY}:`,
  "1. A final look at your own pages from Packet 2, on your laptop and your phone. If you didn't have an area, take any one.",
  ...AREAS.map((a, i) => `   Area ${i + 1} (${a.name}): ${areaPagesPlain(a)}`),
  `2. Reply here with "approve", or with blocking problems only (the page and what's wrong). Style ideas can wait.`,
  '3. Tell me in one line what you did on the project, so I can add your row to our contributions log. That log backs up the peer survey, so it protects all of us.',
  '',
  `No reply by ${REPLY_BY} counts as approval. After that we freeze the site and I upload it before the deadline, ${DEADLINE}.`,
  '',
  `We submit the link together with our prompt log and our AI checks. Both are on the site's Prompt Log page: ${SITE}/prompt-log`,
].join('\n')

// The whole packet as plain text, for a second message if the PDF won't attach.
const FALLBACK = [
  `EC391 Country App, Group 1: Senegal. Packet 3 of 3, final sign-off. Reply by ${REPLY_BY}. No reply counts as approval.`,
  '',
  'WHAT CHANGED SINCE PACKET 2',
  ...CHANGES.map(([lab, text]) => `- ${lab}. ${plain(text)}`),
  '',
  'WHAT THE FINAL RECHECK FOUND (DEC 9 TO 10)',
  ...RECHECK.map(([lab, text]) => `- ${lab}. ${plain(text)}`),
  '',
  `WHAT WE SUBMIT: ${plain(SUBMIT)}`,
  '',
  'YOUR AREA AND ITS QUESTIONS',
  ...AREAS.flatMap((a, i) => [
    '',
    `Area ${i + 1}. ${a.name} (${a.sections}). Reviewer: ___`,
    `Pages: ${areaPagesPlain(a)}`,
    ...a.questions.map((q, j) => `${j + 1}. (${q.ref}) ${q.text}`),
  ]),
  '',
  FOOT,
].join('\n')

const md = [
  '# Packet 3: final sign-off (message to paste)',
  '',
  'Generated by `approvals/src/build-packet-3.mjs` from the same text as `approvals/Packet-3-Senegal-App-Final.pdf`. Edit the script, not this file, or the next run overwrites your edit. ' +
    'To change the reply-by time, edit `REPLY_BY` at the top of the script and run `node /Users/caydenkhullar/Projects/ec391-senegal-app/approvals/src/build-packet-3.mjs`. The PDF and this file change together.',
  '',
  '- **Send to:** the group chat, the same one Packets 1 and 2 went to. Cayden sends it. Nothing here has been sent.',
  '- **Attach:** `approvals/Packet-3-Senegal-App-Final.pdf`',
  `- **Reply by:** ${REPLY_BY}. No reply counts as approval.`,
  '',
  '## Message (paste everything between the two lines)',
  '',
  '---',
  '',
  MESSAGE,
  '',
  '---',
  '',
  "## Second message, only if the PDF won't attach",
  '',
  '---',
  '',
  FALLBACK,
  '',
  '---',
  '',
].join('\n')

// ---------------------------------------------------------------- build and check

const BANNED = [
  ['—', 'em dash'],
  ['–', 'en dash'],
  [';', 'semicolon'],
]
// Internal ids and file names must not reach the group (DECISIONS.md D11 and DF10).
const INTERNAL = [
  /\bG[13]\.\d+\b/,
  /\bD(?:F)?\d{1,2}\b/,
  /\b[CR][1-5]\b/,
  /\bF-\d{8}-\d+\b/,
  /\bT\d(?:\.\d)?\b/,
  /\bP[123]-[A-Z]+\b/,
  /\bE12\b/,
  /\bA[1-6]\b/,
  /\bs\d-[a-z0-9-]+\b/,
  /\bgravity-[a-z-]+\b/,
  /\b[\w-]+\.(?:md|json|py|mjs|tsx?|csv|pdf)\b/,
]
function checkText(label, text) {
  const found = BANNED.filter(([ch]) => text.includes(ch)).map(([, name]) => name)
  for (const re of INTERNAL) {
    const m = text.match(re)
    if (m) found.push(`internal id or file name "${m[0]}"`)
  }
  if (found.length) throw new Error(`${label} contains: ${found.join(', ')}`)
}

checkText('chat message', MESSAGE)
checkText('plain-text packet', FALLBACK)
fs.mkdirSync(path.dirname(OUT_HTML), { recursive: true })
fs.writeFileSync(OUT_HTML, html)
fs.writeFileSync(OUT_MD, md)

const browser = await chromium.launch({ executablePath: CHROME, headless: true })
try {
  const widthPx = Math.round((8.5 - M.left - M.right) * 96)
  const page = await browser.newPage({ viewport: { width: widthPx, height: 1000 } })
  await page.goto('file://' + OUT_HTML)
  await page.emulateMedia({ media: 'print' })

  const text = await page.evaluate(() => document.body.innerText)
  checkText('rendered packet text', text)

  const contentPx = await page.evaluate(() => Math.ceil(document.body.getBoundingClientRect().height))
  const printablePx = Math.floor((11 - M.top - M.bottom) * 96)
  console.log(`content height ${contentPx}px of ${printablePx}px printable (${((100 * contentPx) / printablePx).toFixed(1)}%)`)
  if (contentPx > printablePx || ARGS.includes('--measure')) {
    // Where the height goes, to know what to trim: each block, and each column of the two-column part.
    const blocks = await page.evaluate(() => [
      ...[...document.body.children].map(
        (el) => `${el.tagName.toLowerCase()}${el.className ? '.' + el.className : ''} ${Math.round(el.getBoundingClientRect().height)}`,
      ),
      ...[...document.querySelectorAll('.cols > div')].map((el, i) => {
        const kids = [...el.children]
        const h = kids[kids.length - 1].getBoundingClientRect().bottom - kids[0].getBoundingClientRect().top
        return `column ${i + 1} content ${Math.round(h)}`
      }),
    ])
    console.log('block heights (px): ' + blocks.join(', '))
  }
  if (contentPx > printablePx) throw new Error('content is taller than one page')

  await page.pdf({ path: OUT_PDF, printBackground: true, preferCSSPageSize: true })
  const pdf = fs.readFileSync(OUT_PDF).toString('latin1')
  const pages = (pdf.match(/\/Type\s*\/Page(?!s)/g) || []).length
  console.log(`PDF written: ${OUT_PDF} (${fs.statSync(OUT_PDF).size} bytes, ${pages} page${pages === 1 ? '' : 's'})`)
  if (pages !== 1) throw new Error(`PDF has ${pages} pages, expected 1`)
  console.log(`HTML: ${OUT_HTML}`)
  console.log(`Message: ${OUT_MD}`)
  console.log(`Reply by: ${REPLY_BY}`)
  console.log(`Areas: ${AREAS.length}, questions per area: ${qCounts.join(', ')}`)
  console.log(`TRACE (${TRACE.length} items, every number and fact in the packet):`)
  for (const t of TRACE) console.log('  ' + t)

  if (ARGS.includes('--check-links')) {
    const inline = [...CHANGES, ...RECHECK, ['', SUBMIT]].flatMap(([, t]) => [...t.matchAll(LINK_RE)].map((m) => m[2]))
    const hrefs = ['/', ...AREAS.flatMap((a) => [...a.pages, ...a.questions.map((q) => q.href)]), ...inline]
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
