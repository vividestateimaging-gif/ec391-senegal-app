// T5.3-r3: wait for the background r3_shots2.mjs job by polling its output
// file (argv[2]) every 10 s, up to argv[3] seconds (default 540). Exits 0 when
// the output contains "done;" or an error line, else exits 2 on timeout.
// Prints the output lines seen so far so the caller can see progress.
import fs from 'node:fs'

const file = process.argv[2]
const maxSec = Number(process.argv[3] || 540)
const start = Date.now()

function read() { try { return fs.readFileSync(file, 'utf8') } catch { return '' } }

while (true) {
  const out = read()
  const lines = out.trim().split('\n')
  const last = lines[lines.length - 1] || ''
  // Finished when the script prints its final line, or a Node error (a line
  // that starts with an Error class name) ends it. "errors=0" in a progress
  // line must not match, which the earlier regex got wrong.
  if (/done; report at/.test(out) || /^(\w*Error|Error):/m.test(out) || /^\s+at .*\(.*\)$/m.test(out)) {
    console.log(out.trim())
    console.log('STATUS: finished')
    process.exit(0)
  }
  if ((Date.now() - start) / 1000 > maxSec) {
    console.log(out.trim())
    console.log('STATUS: still running after timeout')
    process.exit(2)
  }
  await new Promise((r) => setTimeout(r, 10000))
}
