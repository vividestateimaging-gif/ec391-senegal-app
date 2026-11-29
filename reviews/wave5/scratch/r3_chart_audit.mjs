// T5.3-r3 chart audit. Reads charts/*.json and writes a compact audit to
// reviews/wave5/scratch/r3_chart_audit.md so the grader can read it in a few passes.
// Read-only on the project; writes only inside reviews/.
import fs from 'node:fs'
import path from 'node:path'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const DIR = path.join(ROOT, 'charts')
const OUT = path.join(ROOT, 'reviews/wave5/scratch/r3_chart_audit.md')

const APPROVED = [
  'worldbank.org', 'transparency.org', 'transparencycdn.org', 'undp.org', 'imf.org', 'oecd.org',
  'unctad.org', 'wto.org', 'designoftradeagreements.org', 'un.org', 'cepii.fr', 'oec.world',
  'rug.nl', 'dataverse.nl', 'wiod.org', 'worldmrio.com', 'fdimarkets.com', 'ansd.sn', 'bceao.int',
]
const PENDING = ['ecowas.int', 'au.int', 'au-afcfta.org', 'ustr.gov', 'govinfo.gov', 'fao.org']

function host(url) {
  try { return new URL(url).hostname.toLowerCase() } catch { return '' }
}
function classify(url) {
  const h = host(url)
  if (!h) return 'BAD-URL'
  if (APPROVED.some((d) => h === d || h.endsWith('.' + d))) return 'ok'
  if (PENDING.some((d) => h === d || h.endsWith('.' + d))) return 'pending-source'
  return 'UNAPPROVED'
}

const UNIT_CUE = /(%|percent|US\$|USD|dollar|\$|index|year|score|rank|ratio|km|tonne|FCFA|CFA|million|billion|share|log|point|per |number|count|elasticit|coefficient|HHI|RCA|years|of GDP|=|level|value)/i

const files = fs.readdirSync(DIR).filter((f) => f.endsWith('.json')).sort()
const lines = []
const summary = { total: 0, noUnitCueX: [], noUnitCueY: [], takeawayNoNumber: [], shortNote: [], unapproved: [], pendingSrc: [], noRank: [], rankObj: [], pendingClearance: [], internalIds: [], emDash: [], semicolon: [] }

lines.push('# r3 chart audit (generated)', '', `Charts: ${files.length}`, '')
for (const f of files) {
  const c = JSON.parse(fs.readFileSync(path.join(DIR, f), 'utf8'))
  summary.total++
  const axisType = !['table', 'radar', 'treemap'].includes(c.type)
  const text = [c.title, c.subtitle, c.note, c.takeaway].filter(Boolean).join(' ')
  const srcFlags = (c.sources || []).map((s) => `${classify(s.url)}:${host(s.url)}:${s.retrieved || 'NO-DATE'}`)
  const bad = srcFlags.filter((s) => s.startsWith('UNAPPROVED') || s.startsWith('BAD'))
  const pend = srcFlags.filter((s) => s.startsWith('pending'))
  if (bad.length) summary.unapproved.push(`${c.id}: ${bad.join(', ')}`)
  if (pend.length) summary.pendingSrc.push(`${c.id}: ${pend.join(', ')}`)
  if (axisType && !(c.x_label && UNIT_CUE.test(c.x_label))) summary.noUnitCueX.push(`${c.id}: "${c.x_label}"`)
  if (axisType && !(c.y_label && UNIT_CUE.test(c.y_label))) summary.noUnitCueY.push(`${c.id}: "${c.y_label}"`)
  if (!/\d/.test(c.takeaway || '')) summary.takeawayNoNumber.push(c.id)
  if (!c.note || c.note.length < 60) summary.shortNote.push(`${c.id} (${(c.note || '').length})`)
  const mentionsRank = /\brank/i.test(text)
  if (c.rank) summary.rankObj.push(`${c.id}: ${JSON.stringify(c.rank)}`)
  else if (mentionsRank) summary.noRank.push(c.id)
  if (c.pending_clearance && c.pending_clearance.length) summary.pendingClearance.push(`${c.id}: ${c.pending_clearance.join(',')}`)
  if (/\b(G1\.\d+|T\d\.\d+|D\d{1,2}\b|F-2026)/.test(text)) summary.internalIds.push(c.id)
  if (/—|–/.test(text)) summary.emDash.push(c.id)
  if (/;/.test(text)) summary.semicolon.push(c.id)

  let shape = ''
  if (c.type === 'table') shape = `cols=${(c.data.columns || []).length} rows=${(c.data.rows || []).length} | columns: ${(c.data.columns || []).join(' | ')}`
  else if (c.type === 'heatmap') shape = `x=${(c.data.x || []).length} y=${(c.data.y || []).length} frames=${Object.keys(c.data.frames || {}).join(',')}`
  else if (c.type === 'radar') shape = `axes=${(c.data.axes || []).join(' | ')} series=${(c.data.series || []).map((s) => s.name).join(', ')}`
  else if (c.data && c.data.series) shape = `series(${c.data.series.length})=${c.data.series.map((s) => `${s.name}${s.iso3 ? '[' + s.iso3 + ']' : ''}(${(s.x || []).length})`).join(', ')}`

  lines.push(`## ${c.id}  [s${c.section}, ${c.type}]`)
  lines.push(`- title: ${c.title}${c.subtitle ? ' | sub: ' + c.subtitle : ''}`)
  if (axisType) lines.push(`- x: "${c.x_label}" | y: "${c.y_label}"${c.x_scale || c.y_scale ? ` | scale x=${c.x_scale || 'lin'} y=${c.y_scale || 'lin'}` : ''}`)
  lines.push(`- units: ${c.units}`)
  lines.push(`- shape: ${shape}`)
  lines.push(`- takeaway: ${c.takeaway}`)
  lines.push(`- note (${(c.note || '').length} chars): ${c.note}`)
  lines.push(`- sources: ${(c.sources || []).map((s) => `${s.name} <${s.url}> ${s.retrieved}`).join(' || ')}`)
  lines.push(`- source flags: ${srcFlags.join(', ')}`)
  if (c.rank) lines.push(`- rank: ${JSON.stringify(c.rank)}`)
  if (c.pending_clearance) lines.push(`- pending_clearance: ${c.pending_clearance.join(', ')}`)
  lines.push(`- rubric_rows: ${(c.rubric_rows || []).join(', ')} | script: ${c.script} | switcher=${!!c.peer_switcher} slider=${!!c.year_slider}`)
  if (c.type === 'table') {
    const rows = c.data.rows || []
    const show = rows.slice(0, 40)
    for (const r of show) lines.push(`    | ${r.map((v) => String(v).replace(/\n/g, ' ')).join(' | ')}`)
    if (rows.length > 40) lines.push(`    ... ${rows.length - 40} more rows`)
  }
  lines.push('')
}

lines.unshift(
  '# SUMMARY',
  '',
  `Total charts: ${summary.total}`,
  '',
  `## Axis labels without a unit cue (x): ${summary.noUnitCueX.length}`, ...summary.noUnitCueX.map((s) => '- ' + s), '',
  `## Axis labels without a unit cue (y): ${summary.noUnitCueY.length}`, ...summary.noUnitCueY.map((s) => '- ' + s), '',
  `## Takeaway without any number: ${summary.takeawayNoNumber.length}`, ...summary.takeawayNoNumber.map((s) => '- ' + s), '',
  `## Note shorter than 60 chars: ${summary.shortNote.length}`, ...summary.shortNote.map((s) => '- ' + s), '',
  `## Unapproved or bad source URLs: ${summary.unapproved.length}`, ...summary.unapproved.map((s) => '- ' + s), '',
  `## Sources from pending-clearance hosts: ${summary.pendingSrc.length}`, ...summary.pendingSrc.map((s) => '- ' + s), '',
  `## Charts with a rank object: ${summary.rankObj.length}`, ...summary.rankObj.map((s) => '- ' + s), '',
  `## Charts mentioning "rank" with no rank object: ${summary.noRank.length}`, ...summary.noRank.map((s) => '- ' + s), '',
  `## pending_clearance set: ${summary.pendingClearance.length}`, ...summary.pendingClearance.map((s) => '- ' + s), '',
  `## Internal ids in chart text (D11): ${summary.internalIds.length}`, ...summary.internalIds.map((s) => '- ' + s), '',
  `## Em or en dashes in chart text: ${summary.emDash.length}`, ...summary.emDash.map((s) => '- ' + s), '',
  `## Semicolons in chart text: ${summary.semicolon.length}`, ...summary.semicolon.map((s) => '- ' + s), '',
  '---', '',
)

fs.writeFileSync(OUT, lines.join('\n'))
console.log(`wrote ${OUT} (${lines.length} lines)`)
