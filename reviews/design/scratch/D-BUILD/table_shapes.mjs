// D-BUILD helper: lists every table chart with its column count, row count and
// whether it has a long text column (a cell over 60 characters, the rule
// DataTable uses for "wide" columns). Also prints the heatmap sizes.
// Usage: node reviews/design/scratch/D-BUILD/table_shapes.mjs
import fs from 'node:fs'
import path from 'node:path'

const CHARTS = '/Users/caydenkhullar/Projects/ec391-senegal-app/.worktrees/design/charts'
for (const f of fs.readdirSync(CHARTS).filter((n) => n.endsWith('.json')).sort()) {
  const c = JSON.parse(fs.readFileSync(path.join(CHARTS, f), 'utf8'))
  if (c.type === 'table') {
    const cols = c.data.columns
    const wide = cols.map((_, j) => c.data.rows.some((r) => typeof r[j] === 'string' && r[j].length > 60))
    const stack = cols.length <= 5 && wide.some(Boolean)
    console.log(`${stack ? 'STACK' : '     '} ${c.id}: ${cols.length} cols, ${c.data.rows.length} rows, wide cols ${wide.map((w, j) => (w ? j : null)).filter((x) => x !== null).join(',') || 'none'}`)
  }
  if (c.type === 'heatmap') {
    console.log(`HEAT  ${c.id}: ${c.data.x.length} x ${c.data.y.length}, frames ${Object.keys(c.data.frames ?? {}).length}, longest row name ${Math.max(...c.data.y.map((y) => String(y).length))}`)
  }
}
