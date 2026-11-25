// T5.3 grader scratch: compare the live site's data files with the local build (app/dist/data).
// Usage: node live_diff.mjs [liveBase] [distDir]
// Prints files that differ, are missing on live, and the index.html comparison. Writes nothing.
import fs from 'node:fs'
import path from 'node:path'

const live = (process.argv[2] || 'https://ec391-senegal-app.vercel.app').replace(/\/$/, '')
const dist = process.argv[3] || '/Users/caydenkhullar/Projects/ec391-senegal-app/app/dist'

function walk(dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name)
    if (e.isDirectory()) walk(p, out)
    else out.push(p)
  }
  return out
}

async function fetchText(url) {
  const r = await fetch(url, { headers: { 'cache-control': 'no-cache' } })
  if (!r.ok) return { status: r.status, text: null }
  return { status: r.status, text: await r.text() }
}

const files = walk(path.join(dist, 'data')).map((p) => path.relative(dist, p)).sort()
const same = []
const differ = []
const missing = []
let i = 0
for (const rel of files) {
  const url = `${live}/${rel.split(path.sep).join('/')}`
  const local = fs.readFileSync(path.join(dist, rel), 'utf8')
  const { status, text } = await fetchText(url)
  if (text === null) missing.push(`${rel} (HTTP ${status})`)
  else if (text === local) same.push(rel)
  else {
    // Size hint helps tell a small wording edit from a rebuilt chart.
    differ.push(`${rel} (local ${local.length} chars, live ${text.length} chars)`)
  }
  i++
}
const idxLocal = fs.readFileSync(path.join(dist, 'index.html'), 'utf8')
const { text: idxLive } = await fetchText(`${live}/index.html`)
const bundle = (s) => (s ? [...s.matchAll(/\/assets\/[^"']+/g)].map((m) => m[0]) : [])
console.log(`checked ${i} data files: ${same.length} identical, ${differ.length} differ, ${missing.length} missing on live`)
if (differ.length) {
  console.log('\nDIFFER:')
  for (const d of differ) console.log('  ' + d)
}
if (missing.length) {
  console.log('\nMISSING ON LIVE:')
  for (const m of missing) console.log('  ' + m)
}
console.log('\nindex.html bundles local:', bundle(idxLocal).join(', '))
console.log('index.html bundles live: ', bundle(idxLive).join(', '))
console.log('index.html identical:', idxLocal === idxLive)
