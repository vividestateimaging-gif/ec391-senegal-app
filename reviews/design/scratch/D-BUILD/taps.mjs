// D-BUILD helper: which controls are under 24 px or 44 px at 390 on one page (after/measure.json).
// Usage: node reviews/design/scratch/D-BUILD/taps.mjs s2
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const which = process.argv[3] || 'after'
const m = JSON.parse(fs.readFileSync(path.join(HERE, which, 'measure.json'), 'utf8'))
const page = process.argv[2] || 's2'
for (const k of m[page]?.['390']?.tap?.kinds ?? []) {
  console.log(`${k.kind}: ${k.count} (under 24: ${k.under24}, height ${k.minH} to ${k.maxH}) e.g. "${k.example}"`)
}
