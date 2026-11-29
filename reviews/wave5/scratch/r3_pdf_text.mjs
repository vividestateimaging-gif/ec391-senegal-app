// Best-effort text extraction from Ramondo's guidelines PDF using only Node
// (zlib inflate of FlateDecode streams + Tj/TJ operators). Read-only on the PDF.
// Writes reviews/wave5/scratch/r3_guidelines_text.txt
import fs from 'node:fs'
import zlib from 'node:zlib'

const PDF = '/Users/caydenkhullar/Library/Mobile Documents/com~apple~CloudDocs/School (Jun sem 1) working icloud/EC391 - International Trade/materials/Guidelines Country Team App (UPDATED)/GUIDELINES_country_app_F26_v2.pdf'
const OUT = '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch/r3_guidelines_text.txt'

const buf = fs.readFileSync(PDF)
const latin = buf.toString('latin1')
const out = []
let idx = 0
let n = 0
while (true) {
  const s = latin.indexOf('stream', idx)
  if (s < 0) break
  let start = s + 6
  if (latin[start] === '\r') start++
  if (latin[start] === '\n') start++
  const e = latin.indexOf('endstream', start)
  if (e < 0) break
  const dictStart = latin.lastIndexOf('<<', s)
  const dict = latin.slice(dictStart, s)
  const raw = buf.subarray(start, e)
  let data = null
  if (/FlateDecode/.test(dict)) {
    try { data = zlib.inflateSync(raw) } catch { try { data = zlib.inflateSync(raw.subarray(0, raw.length - 1)) } catch { data = null } }
  } else if (!/Filter/.test(dict)) {
    data = raw
  }
  if (data) {
    const txt = data.toString('latin1')
    if (/\b(Tj|TJ)\b/.test(txt) && /BT/.test(txt)) {
      n++
      const parts = []
      const re = /\[(.*?)\]\s*TJ|\((.*?)(?<!\\)\)\s*Tj|T\*|'\s|Td|TD|Tm/gs
      let m
      while ((m = re.exec(txt))) {
        if (m[1] !== undefined) {
          const inner = m[1]
          const strs = inner.match(/\((?:\\.|[^\\)])*\)|<[0-9A-Fa-f]+>/g) || []
          parts.push(strs.map(decode).join(''))
        } else if (m[2] !== undefined) {
          parts.push(decode('(' + m[2] + ')'))
        } else {
          parts.push('\n')
        }
      }
      out.push(parts.join('').replace(/\n{2,}/g, '\n'))
    }
  }
  idx = e + 9
}
function decode(s) {
  if (s.startsWith('<')) {
    const hex = s.slice(1, -1)
    let r = ''
    for (let i = 0; i + 1 < hex.length; i += 2) {
      const code = parseInt(hex.slice(i, i + 2), 16)
      r += code >= 32 && code < 127 ? String.fromCharCode(code) : (hex.length % 4 === 0 && i % 4 === 2 ? '' : '?')
    }
    return r
  }
  return s.slice(1, -1).replace(/\\\((.)/g, '($1').replace(/\\([nrtbf()\\])/g, (_, c) => ({ n: '\n', r: '', t: ' ', b: '', f: '' })[c] ?? c).replace(/\\(\d{3})/g, (_, o) => String.fromCharCode(parseInt(o, 8)))
}
fs.writeFileSync(OUT, out.join('\n\n===== stream =====\n\n'))
console.log(`text streams: ${n}, wrote ${OUT} (${out.join('').length} chars)`)
