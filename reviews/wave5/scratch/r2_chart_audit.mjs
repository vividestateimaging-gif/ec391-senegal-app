// T5.3-r2 chart audit (Node port, python is blocked in this session). Reads charts/*.json
// and reports missing labels, units, notes, sources, takeaways and ranks. Read-only on charts/.
import { readdirSync, readFileSync, writeFileSync } from 'node:fs'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const CHARTS = `${ROOT}/charts`
const OUT = `${ROOT}/reviews/wave5/scratch`
const NO_AXES = new Set(['table', 'radar', 'treemap'])
const UNIT = /(%|percent|US\$|USD|dollar|index|score|years?|tonnes|billion|million|ratio|rank|log|km|share|people|count|number|points|FCFA|CFA|elasticity|coefficient|per |of GDP|= 100|0 to|1 =|records|projects|treaties|months?|growth|rate|value)/i
const INDEXY = /(HDI|human development|LPI|logistics|CPI|corruption|WGI|governance|B-READY|doing business|gini|herfindahl|HHI|rank|openness|RCA|capital per worker|participation|forwardness|tariff|debt|inflation|FDI)/i

const files = readdirSync(CHARTS).filter((f) => f.endsWith('.json')).sort()
const rows = [], takeaways = [], notes = [], missing = [], indexNoRank = [], pending = []
const domains = {}, sections = {}, types = {}
let withRank = 0
for (const f of files) {
  const c = JSON.parse(readFileSync(`${CHARTS}/${f}`, 'utf8'))
  const id = c.id, typ = c.type, sec = String(c.section)
  ;(sections[sec] ||= []).push(id)
  types[typ] = (types[typ] || 0) + 1
  const probs = []
  if (id !== f.replace(/\.json$/, '')) probs.push('id!=filename')
  if (!NO_AXES.has(typ)) {
    if (!c.x_label) probs.push('no x_label')
    if (!c.y_label) probs.push('no y_label')
    else if (!UNIT.test(c.y_label)) probs.push(`y_label without unit hint: ${JSON.stringify(c.y_label)}`)
  }
  if (!c.units) probs.push('no units')
  if (!c.note || c.note.trim().length < 20) probs.push('note missing/short')
  const srcs = c.sources || []
  if (!srcs.length) probs.push('no sources')
  for (const s of srcs) {
    if (!s.url || !s.retrieved || !s.name) probs.push('source missing name/url/retrieved')
    let d = ''
    try { d = new URL(s.url).host } catch { d = 'BAD-URL:' + s.url }
    domains[d] = (domains[d] || 0) + 1
  }
  if (!c.takeaway || c.takeaway.trim().length < 20) probs.push('takeaway missing/short')
  if (!c.rubric_rows || !c.rubric_rows.length) probs.push('no rubric_rows')
  if (!c.script) probs.push('no script')
  const rk = c.rank
  const hasRank = !!(rk && rk.global != null && rk.regional != null)
  if (hasRank) withRank++
  const isIndexy = INDEXY.test((c.title || '') + ' ' + id)
  if (isIndexy && !hasRank) {
    const txt = (c.takeaway || '') + ' ' + (c.note || '')
    const n = (txt.match(/\b\d+ of \d+\b/g) || []).length
    indexNoRank.push([id, typ, n, rk ? JSON.stringify(rk) : '-'])
  }
  if (c.pending_clearance && c.pending_clearance.length) pending.push([id, c.pending_clearance.join(',')])
  rows.push([id, sec, typ, hasRank, srcs.length, probs])
  if (probs.length) missing.push([id, probs])
  takeaways.push(`${id} [${typ}, s${sec}] TITLE: ${c.title}\n   X: ${c.x_label} | Y: ${c.y_label} | UNITS: ${c.units}\n   RANK: ${rk ? JSON.stringify(rk) : '-'}\n   TAKEAWAY: ${c.takeaway}\n`)
  notes.push(`### ${id}\nTITLE: ${c.title}\nSUBTITLE: ${c.subtitle}\nNOTE: ${c.note}\nSOURCES: ${JSON.stringify(srcs)}\nRUBRIC: ${JSON.stringify(c.rubric_rows)}  SCRIPT: ${c.script}  PENDING: ${JSON.stringify(c.pending_clearance)}\n`)
}
console.log(`charts: ${rows.length}`)
console.log('by section:', Object.fromEntries(Object.entries(sections).map(([k, v]) => [k, v.length])))
console.log('by type:', types)
console.log(`charts with rank field (global+regional): ${withRank}`)
console.log('\n== SCHEMA PROBLEMS ==')
for (const [id, p] of missing) console.log(id, '->', p.join('; '))
console.log(`(${missing.length} charts with at least one problem)`)
console.log('\n== INDEX-LIKE CHARTS WITHOUT A FULL rank FIELD (n = count of "x of N" strings in takeaway+note) ==')
for (const [id, typ, n, rk] of indexNoRank) console.log(`${id} [${typ}] n_of_N_in_text=${n} rank=${rk}`)
console.log('\n== PENDING CLEARANCE ==')
for (const [id, p] of pending) console.log(id, p)
console.log('\n== SOURCE DOMAINS ==')
for (const [d, n] of Object.entries(domains).sort((a, b) => b[1] - a[1])) console.log(String(n).padStart(4), ' ', d)
writeFileSync(`${OUT}/r2_chart_takeaways.txt`, takeaways.join('\n'))
writeFileSync(`${OUT}/r2_chart_notes.txt`, notes.join('\n'))
console.log('\nwrote r2_chart_takeaways.txt and r2_chart_notes.txt')
