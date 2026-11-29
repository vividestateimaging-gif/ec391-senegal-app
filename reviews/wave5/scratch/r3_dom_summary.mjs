// Summarize reviews/wave5/scratch/r3_dom_report.json into a compact markdown file.
import fs from 'node:fs'

const IN = '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch/r3_dom_report.json'
const OUT = '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch/r3_dom_summary.md'

const rep = JSON.parse(fs.readFileSync(IN, 'utf8'))
const out = ['# r3 DOM summary (generated)', '']
for (const [page, sizes] of Object.entries(rep)) {
  for (const [size, d] of Object.entries(sizes)) {
    out.push(`## ${page} / ${size}`)
    out.push(`- title: ${d.title} | h1: ${(d.h1 || []).join(' | ')}`)
    out.push(`- height: ${d.docHeight}px | charts: ${d.chartCount} ready: ${d.ready} errors: ${d.errors.length} | fromClass boxes: ${d.fromClass.length} ${JSON.stringify(d.fromClass)}`)
    out.push(`- h2 (${(d.h2 || []).length}): ${(d.h2 || []).join(' || ')}`)
    if (d.errors.length) out.push(`- ERRORS: ${JSON.stringify(d.errors)}`)
    out.push(`- charts with no x-axis title (non-table, ready): ${d.noAxisX.length} ${d.noAxisX.join(', ')}`)
    out.push(`- charts with no y-axis title (non-table, ready): ${d.noAxisY.length} ${d.noAxisY.join(', ')}`)
    const rankish = (d.charts || []).filter((c) => !c.hasRankLine && /\brank/i.test(c.title || '')).map((c) => c.id)
    out.push(`- charts without a rank line: ${d.noRankLine.length} of ${d.chartCount}; of those with "rank" in the title: ${rankish.join(', ') || 'none'}`)
    out.push(`- pending clearance boxes: ${d.pendingBoxes.length} (${d.pendingBoxes.map((p) => p.id).join(', ')}) | "pending clearance" mentions in body: ${d.pendingClearanceMentions}`)
    out.push(`- internal ids in body: ${JSON.stringify(d.internalIds)} | em/en dashes: ${d.emDashes} | semicolons: ${d.semicolons} | body chars: ${d.bodyLength}`)
    const missing = (d.charts || []).filter((c) => !c.hasTakeaway || !c.hasUnits || !c.hasNote || (c.sources || []).length === 0).map((c) => `${c.id}(${!c.hasTakeaway ? 'no-takeaway ' : ''}${!c.hasUnits ? 'no-units ' : ''}${!c.hasNote ? 'no-note ' : ''}${(c.sources || []).length === 0 ? 'no-sources' : ''})`)
    out.push(`- charts missing takeaway/units/note/sources in DOM: ${missing.length} ${missing.join(', ')}`)
    const tall = (d.charts || []).filter((c) => c.height > 1400).map((c) => `${c.id}:${c.height}px`)
    out.push(`- very tall chart cards (>1400px): ${tall.length} ${tall.join(', ')}`)
    if (d.fullPageError) out.push(`- fullPage screenshot error: ${d.fullPageError}`)
    const ce = (d.consoleErrors || []).filter((e) => !/favicon/i.test(e))
    out.push(`- console errors/warnings (${ce.length}): ${ce.slice(0, 8).join(' | ')}`)
    if (size === 'laptop') {
      out.push('- chart list (id | type | state | rank line | axis titles x/y):')
      for (const c of d.charts || []) out.push(`    ${c.id} | ${c.type} | ${c.state} | ${c.hasRankLine ? 'rank' : '-'} | ${c.isTable ? 'table' : `${c.axisX.join('/') || '-'} / ${c.axisY.join('/') || '-'}`}`)
    }
    out.push('')
  }
}
fs.writeFileSync(OUT, out.join('\n'))
console.log(`wrote ${OUT} (${out.length} lines)`)
