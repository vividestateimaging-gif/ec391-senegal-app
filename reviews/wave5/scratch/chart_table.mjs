// Print a compact table of every chart's grading-relevant fields from chart-audit.json.
import fs from 'node:fs'
const a = JSON.parse(fs.readFileSync('/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch/chart-audit.json', 'utf8'))
const cut = (s, n) => (s ? String(s).replace(/\s+/g, ' ').slice(0, n) : '-')
for (const c of a.charts) {
  const r = c.rank ? `G${c.rank.global ?? '-'}/${c.rank.global_n ?? '-'} R${c.rank.regional ?? '-'}/${c.rank.regional_n ?? '-'} ${c.rank.year ?? ''}` : '-'
  console.log(`${c.id} | ${c.type} | x=${cut(c.x_label, 40)} | y=${cut(c.y_label, 60)} | u=${cut(c.units, 30)} | rank=${r} | span=${c.x_span ? c.x_span.join('-') : '-'} | ser=${c.n_series ?? (c.columns ? 'cols:' + c.columns.length + ' rows:' + c.n_rows : '-')} | src=${c.sources.map((s) => cut(s[0], 35)).join(' ; ')} | pend=${c.pending ? c.pending.join(',') : '-'} | rows=${(c.rubric_rows || []).join(',')}`)
  console.log(`    TAKE: ${cut(c.takeaway, 260)}`)
}
