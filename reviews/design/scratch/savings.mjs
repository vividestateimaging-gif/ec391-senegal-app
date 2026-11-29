// D-AUDIT: estimates how much page height each candidate change would save,
// from the per-chart part heights in reviews/design/scratch/measure.json.
// Usage: node reviews/design/scratch/savings.mjs
import fs from 'node:fs'

const REPORT = '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/design/scratch/measure.json'
const rep = JSON.parse(fs.readFileSync(REPORT, 'utf8'))
const order = ['home', 's1', 's2', 's3', 's4', 's5', 's6', 's7', 's9']
const pct = (a, b) => `${Math.round((100 * a) / b)}%`

// The ten cross-check charts the grader named as first candidates for "More detail".
const SECONDARY = [
  's3-baci-vs-wdi', 's3-structure-2025-comtrade', 's3-fuel-exports-comtrade', 's3-services-balance-peers',
  'gravity-distance-elasticity-by-year', 'gravity-peer-distance-elasticity',
  's6-stock-source-mirror', 's6-rank-exclusions', 's5-eora-gap-check', 's5-export-coverage',
]

// A folded "About this chart" row (summary line, one line of text) is about this tall.
const TOGGLE = { 1440: 44, 390: 48 }
// A folded "More detail" chart becomes one summary row about this tall.
const FOLDED_CHART = { 1440: 64, 390: 84 }

for (const size of ['1440', '390']) {
  console.log(`\n=== ${size} ===`)
  console.log('page | height | charts | A: fold units+note+sources+table toggle+file line | B: + rank merged into takeaway area | C: fold 10 named cross-check charts | A+C | new height A+C | screens now -> after')
  let totNow = 0
  let totAfter = 0
  for (const n of order) {
    const d = rep[n]?.[size]
    if (!d) continue
    const charts = d.charts
    let a = 0
    let b = 0
    let c = 0
    for (const ch of charts) {
      const fold = ch.units + ch.note + ch.sources + ch.tableView + ch.meta
      const isSecondary = SECONDARY.includes(ch.id)
      if (isSecondary) {
        c += ch.height + 28 - FOLDED_CHART[size]
      } else {
        a += Math.max(0, fold - TOGGLE[size])
        b += ch.rank > 0 ? Math.round(ch.rank * 0.6) : 0
      }
    }
    const after = d.docHeight - a - c
    totNow += d.docHeight
    totAfter += after
    const vh = size === '1440' ? 900 : 844
    console.log([n, d.docHeight, charts.length, `${a} (${pct(a, d.docHeight)})`, `${b} (${pct(b, d.docHeight)})`, `${c} (${pct(c, d.docHeight)})`,
      `${a + c} (${pct(a + c, d.docHeight)})`, after, `${(d.docHeight / vh).toFixed(1)} -> ${(after / vh).toFixed(1)}`].join(' | '))
  }
  console.log(`all section pages and home: ${totNow} -> ${totAfter} (${pct(totNow - totAfter, totNow)} shorter)`)
}

console.log('\n=== tallest chart cards at 390 ===')
const all390 = []
for (const n of order) for (const ch of rep[n]?.['390']?.charts ?? []) all390.push({ page: n, ...ch })
all390.sort((x, y) => y.height - x.height)
for (const ch of all390.slice(0, 16)) {
  console.log(`${ch.height} | ${ch.page} | ${ch.id} | ${ch.type} | plot ${ch.plot} | note ${ch.note} | sources ${ch.sources} (${ch.sourceCount}) | takeaway ${ch.takeaway}`)
}

console.log('\n=== takeaway length (characters) ===')
const tk = []
for (const n of order) for (const ch of rep[n]?.['1440']?.charts ?? []) tk.push(ch.takeawayChars)
tk.sort((x, y) => x - y)
const q = (p) => tk[Math.min(tk.length - 1, Math.floor(p * tk.length))]
console.log(`n ${tk.length}, min ${tk[0]}, median ${q(0.5)}, p90 ${q(0.9)}, max ${tk[tk.length - 1]}`)

console.log('\n=== note length (characters) ===')
const nt = []
for (const n of order) for (const ch of rep[n]?.['1440']?.charts ?? []) nt.push(ch.noteChars)
nt.sort((x, y) => x - y)
const qn = (p) => nt[Math.min(nt.length - 1, Math.floor(p * nt.length))]
console.log(`n ${nt.length}, min ${nt[0]}, median ${qn(0.5)}, p90 ${qn(0.9)}, max ${nt[nt.length - 1]}`)

console.log('\n=== source count per chart ===')
const sc = []
for (const n of order) for (const ch of rep[n]?.['1440']?.charts ?? []) sc.push([ch.sourceCount, ch.id])
sc.sort((x, y) => y[0] - x[0])
console.log(sc.slice(0, 12).map(([k, id]) => `${id} ${k}`).join(', '))

console.log('\n=== secondary charts found ===')
for (const n of order) for (const ch of rep[n]?.['1440']?.charts ?? []) if (SECONDARY.includes(ch.id)) console.log(n, ch.id, ch.height, 'at 1440')
