// D-BUILD helper: before and after page heights, plus the rendered em dash,
// en dash and semicolon counts and the touch targets under 24 px and 44 px,
// from heights.mjs measure.json files.
// Usage: node reviews/design/scratch/D-BUILD/compare.mjs
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const before = JSON.parse(fs.readFileSync(path.join(HERE, 'before', 'measure.json'), 'utf8'))
const after = JSON.parse(fs.readFileSync(path.join(HERE, 'after', 'measure.json'), 'utf8'))
const pct = (a, b) => (a && b ? `${(((b - a) / a) * 100).toFixed(1)}%` : 'new')
console.log('page | 1440 before -> after (change) | 390 before -> after (change) | dashes/semicolons after (1440, 390) | taps under 24 / 44 at 390 before -> after')
for (const name of Object.keys(after)) {
  const b = before[name] ?? {}
  const a = after[name]
  const h = (m, s) => m?.[s]?.docHeight ?? null
  const marks = (s) => `${a[s]?.emDashes ?? '?'}/${a[s]?.semicolons ?? '?'}`
  const taps = (m) => (m?.['390']?.tap ? `${m['390'].tap.under24}/${m['390'].tap.under44}` : '-')
  console.log(
    `${name} | ${h(b, '1440') ?? '-'} -> ${h(a, '1440')} (${pct(h(b, '1440'), h(a, '1440'))}) | ${h(b, '390') ?? '-'} -> ${h(a, '390')} (${pct(h(b, '390'), h(a, '390'))}) | ${marks('1440')}, ${marks('390')} | ${taps(b)} -> ${taps(a)}`,
  )
}
