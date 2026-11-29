// D-AUDIT: prints a compact summary of reviews/design/scratch/measure.json.
// Usage: node reviews/design/scratch/summarize.mjs [pages|charts <name> <size>|sections|tap|text]
import fs from 'node:fs'

const REPORT = '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/design/scratch/measure.json'
const rep = JSON.parse(fs.readFileSync(REPORT, 'utf8'))
const mode = process.argv[2] || 'pages'
const order = ['home', 's1', 's2', 's3', 's4', 's5', 's6', 's7', 's9', 'methods', 'prompt-log', 'charts', '404']

if (mode === 'pages') {
  console.log('name | h1440 | screens1440 | h390 | screens390 | charts | chartsH1440 | proseWords | paras | paraMax | para>100 | toc | fromClass | notesTotal | noteMax | note>400 | pending | pendingMentions | overflowX390 | emDash | semi')
  for (const n of order) {
    const d = rep[n]?.['1440']
    const m = rep[n]?.['390']
    if (!d) { console.log(n, 'missing'); continue }
    console.log([
      n, d.docHeight, (d.docHeight / 900).toFixed(1), m?.docHeight, m ? (m.docHeight / 844).toFixed(1) : '-',
      d.chartCount, d.chartsTotalH, d.proseWords, d.paragraphs, d.paraWordsMax, d.paraOver100, d.tocItems,
      JSON.stringify(d.fromClass), d.noteChars.total, d.noteChars.max, d.noteChars.over400, d.pendingLines, d.pendingMentions,
      m?.overflowX, d.emDashes, d.semicolons,
    ].join(' | '))
  }
  console.log('\nparts of chart cards (sum of heights, px, 1440):')
  for (const n of order) {
    const d = rep[n]?.['1440']
    if (!d || !d.chartCount) continue
    const p = d.parts
    const tot = d.chartsTotalH || 1
    const pct = (k) => `${k}=${p[k]} (${Math.round((100 * p[k]) / tot)}%)`
    console.log(n, Object.keys(p).filter((k) => p[k] > 0).map(pct).join(', '))
  }
  console.log('\nparts of chart cards (sum of heights, px, 390):')
  for (const n of order) {
    const d = rep[n]?.['390']
    if (!d || !d.chartCount) continue
    const p = d.parts
    const tot = d.chartsTotalH || 1
    const pct = (k) => `${k}=${p[k]} (${Math.round((100 * p[k]) / tot)}%)`
    console.log(n, 'total', tot, Object.keys(p).filter((k) => p[k] > 0).map(pct).join(', '))
  }
  console.log('\nother:')
  for (const n of order) {
    for (const s of ['1440', '390']) {
      const d = rep[n]?.[s]
      if (!d) continue
      console.log(n, s, 'header', d.headerH, 'pageBox', JSON.stringify(d.pageBox), 'proseW', d.proseWidth, 'intro', d.introHeight,
        'tocH', d.tocH, 'textBoxes', d.textBoxes, 'h3', d.h3count, 'proseTables', d.proseTables, 'types', JSON.stringify(d.chartTypes),
        'errors', JSON.stringify(d.chartErrors), 'console', d.console.length, d.console.slice(0, 3).join(' || '),
        d.gravityBlock ? 'gravity ' + JSON.stringify(d.gravityBlock) : '')
    }
  }
}

if (mode === 'sections') {
  for (const n of order) {
    const d = rep[n]?.['1440']
    const m = rep[n]?.['390']
    if (!d) continue
    console.log(`\n${n} (${d.docHeight}px at 1440, ${m?.docHeight}px at 390)`)
    d.h2.forEach((s, i) => {
      const s390 = m?.h2?.[i]
      console.log(`  ${s.height}px / ${s390?.height ?? '-'}px | charts ${s.charts} | words ${s.words} | ${s.text}${s.id ? ' #' + s.id : ''}`)
    })
  }
}

if (mode === 'charts') {
  const n = process.argv[3]
  const s = process.argv[4] || '1440'
  const d = rep[n]?.[s]
  if (!d) { console.log('missing'); process.exit(0) }
  console.log('id | type | h | head | sw | slider | legend | plot | key | take | rank | units | note | pending | sources | tableView | meta | noteChars | takeChars | srcCount | inText')
  for (const c of d.charts) {
    console.log([c.id, c.type, c.height, c.head, c.switcher, c.slider, c.legend, c.plot, c.key, c.takeaway, c.rank, c.units, c.note, c.pending,
      c.sources, c.tableView, c.meta, c.noteChars, c.takeawayChars, c.sourceCount, c.placedInText].join(' | '))
  }
}

if (mode === 'tap') {
  for (const n of order) {
    const m = rep[n]?.['390']
    if (!m) continue
    console.log(`\n${n} 390: counted ${m.tap.counted}, under24 ${m.tap.under24}, under44 ${m.tap.under44}`)
    for (const k of m.tap.kinds.slice(0, 12)) console.log(`  ${k.count} (u24 ${k.under24}) h ${k.minH}-${k.maxH} | ${k.kind} | ${k.example}`)
  }
}

if (mode === 'fromclass') {
  for (const n of order) {
    const a = rep[n]?.['1440']
    const b = rep[n]?.['390']
    if (!a) continue
    console.log(n, 'intro to first h2', a.introHeight, '/', b?.introHeight, '| toc', a.tocH, '/', b?.tocH, '| from class', JSON.stringify(a.fromClass), '/', JSON.stringify(b?.fromClass))
  }
}

if (mode === 'text') {
  for (const n of order) {
    for (const s of ['1440', '390']) {
      const d = rep[n]?.[s]
      if (!d) continue
      console.log(n, s, 'html text px:chars', JSON.stringify(d.textSizes), 'svg text px:count', JSON.stringify(d.svgTextSizes))
    }
  }
}
