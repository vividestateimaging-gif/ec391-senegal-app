// D-AUDIT: prints the parts of reviews/design/scratch/measure2.json the audit needs.
// Usage: node reviews/design/scratch/summarize2.mjs
import fs from 'node:fs'

const rep = JSON.parse(fs.readFileSync('/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/design/scratch/measure2.json', 'utf8'))
const order = ['home', 's1', 's2', 's3', 's4', 's5', 's6', 's7', 's9', 'methods', 'prompt-log', 'charts']

console.log('=== small text (11 and 12 px), 390 ===')
for (const n of order) {
  const m = rep[n]?.['390']
  if (!m) continue
  const items = Object.entries(m.small).sort((a, b) => b[1] - a[1]).slice(0, 6)
  if (items.length) console.log(n, items.map(([k, v]) => `${k}: ${v}`).join(' || '))
}

console.log('\n=== table charts (1440 / 390): card, table, rows x cols, scrolls sideways ===')
for (const n of order) {
  const a = rep[n]?.['1440']
  const b = rep[n]?.['390']
  if (!a || !a.tables.length) continue
  for (let i = 0; i < a.tables.length; i++) {
    const t = a.tables[i]
    const u = b?.tables.find((x) => x.id === t.id)
    console.log(`${n} | ${t.id} | ${t.card}/${u?.card} | table ${t.table}/${u?.table} | ${t.rows}x${t.cols} | scrollX ${t.scrollsX}/${u?.scrollsX} hint ${t.hint}/${u?.hint}`)
  }
}

console.log('\n=== prose tables ===')
for (const n of order) {
  const a = rep[n]?.['1440']
  const b = rep[n]?.['390']
  if (!a || !a.proseTables.length) continue
  console.log(n, JSON.stringify(a.proseTables), JSON.stringify(b?.proseTables))
}

console.log('\n=== paragraphs over 150 words (1440) ===')
for (const n of order) {
  const a = rep[n]?.['1440']
  if (!a || !a.longParas.length) continue
  console.log(n, a.longParas.length, a.longParas.slice(0, 4).map((p) => `${p.words}w "${p.start}"`).join(' || '))
}

console.log('\n=== numbered question headings and "Answers question" counts ===')
for (const n of order) {
  const a = rep[n]?.['1440']
  if (!a) continue
  if (a.qHeads.length || Object.keys(a.answers).length) console.log(n, '| headings:', a.qHeads.map((h) => h.slice(0, 4)).join(' '), '| answers:', JSON.stringify(a.answers))
}

console.log('\n=== chart refs ===')
let total = 0
for (const n of order) {
  const a = rep[n]?.['1440']
  if (!a) continue
  total += a.refs
  console.log(n, `refs ${a.refs}, chars ${a.refChars} of ${a.proseChars} (${a.proseChars ? Math.round((100 * a.refChars) / a.proseChars) : 0}%), in cards ${a.refsInCards}, max ${a.maxRefs} in "${a.maxRefsText}"`)
}
console.log('total refs in running text', total)
