// Read-only: run app/src/lib/noteLead.ts over every chart note and print the leads,
// with flags for leads that look wrong (very short, very long, whole note, odd ending).
// Usage (from anywhere): node /Users/caydenkhullar/Projects/ec391-senegal-app/reviews/fix/scratch/F-20261129-11/note_leads.mjs
import fs from 'node:fs'
import path from 'node:path'
import { splitNoteLead } from '../../../../app/src/lib/noteLead.ts'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const OUT = path.join(ROOT, 'reviews/fix/scratch/F-20261129-11/note_leads.txt')
const files = fs.readdirSync(path.join(ROOT, 'charts')).filter((f) => f.endsWith('.json')).sort()
const lines = []
const lens = []
let whole = 0
const flagged = []
for (const f of files) {
  const c = JSON.parse(fs.readFileSync(path.join(ROOT, 'charts', f), 'utf8'))
  const { lead, rest } = splitNoteLead(c.note)
  lens.push(lead.length)
  if (!rest) whole++
  const flags = []
  if (lead.length < 40) flags.push('SHORT')
  if (lead.length > 300) flags.push('LONG')
  if (!rest) flags.push('WHOLE')
  if (!/[.!?…]["'”’)\]]*$/.test(lead)) flags.push('NO-STOP')
  if (rest && !/^["'“‘([]?[A-Z0-9]/.test(rest)) flags.push('REST-START')
  // Rejoining must give the note back.
  if (`${lead}${rest ? ' ' : ''}${rest}`.replace(/\s+/g, ' ') !== c.note.trim().replace(/\s+/g, ' ')) flags.push('REJOIN')
  if (flags.length) flagged.push(`${c.id}: ${flags.join(',')}`)
  lines.push(`${c.id} [${lead.length}/${c.note.length}] ${flags.join(',')}\n  LEAD: ${lead}\n  NEXT: ${rest.slice(0, 90)}`)
}
lens.sort((a, b) => a - b)
const pct = (p) => lens[Math.min(lens.length - 1, Math.floor(p * lens.length))]
const summary = [
  `${files.length} notes, ${whole} are one sentence`,
  `lead length min ${lens[0]}, median ${pct(0.5)}, p90 ${pct(0.9)}, max ${lens[lens.length - 1]}`,
  `flagged ${flagged.length}:`,
  ...flagged,
]
fs.writeFileSync(OUT, `${summary.join('\n')}\n\n${lines.join('\n')}\n`)
console.log(summary.join('\n'))
console.log(`wrote ${OUT}`)
