// T5.3 grader scratch: compact summary of a dom-<label>.json written by shoot.mjs.
// Usage: node dom_summary.mjs <path-to-dom.json>
import fs from 'node:fs'

const file = process.argv[2]
const data = JSON.parse(fs.readFileSync(file, 'utf8'))

for (const [key, d] of Object.entries(data)) {
  const figs = d.figures || []
  const plots = figs.filter((f) => f.hasPlot)
  const tables = figs.filter((f) => !f.hasPlot && f.tableRows > 0)
  const noX = plots.filter((f) => f.xTitles.length === 0).map((f) => f.id)
  const noY = plots.filter((f) => f.yTitles.length === 0).map((f) => f.id)
  const noTake = figs.filter((f) => !f.takeaway).map((f) => f.id)
  const noSrc = figs.filter((f) => !f.sources || f.sources.length === 0).map((f) => f.id)
  const noUnits = figs.filter((f) => !f.units).map((f) => f.id)
  const noNote = figs.filter((f) => !f.noteLen).map((f) => f.id)
  const errs = figs.filter((f) => f.state !== 'ready' || f.error).map((f) => `${f.id}:${f.state}:${f.error || ''}`)
  const ranks = figs.filter((f) => f.rank).map((f) => `${f.id} => ${f.rank}`)
  const pend = figs.filter((f) => f.pending).map((f) => f.id)
  const noPeer = figs.filter((f) => f.hasPlot && !f.peerSwitcher).length
  const sliders = figs.filter((f) => f.yearSlider).map((f) => f.id)
  const other = figs.filter((f) => !f.hasPlot && !f.tableRows).map((f) => `${f.id}:${f.state}`)
  console.log(`\n=== ${key} | ${d.h1} | ${d.words} words | h=${d.scrollHeight} | overflow=${d.scrollWidth > d.innerWidth} (${d.scrollWidth}/${d.innerWidth}) | load ${d.loadMs}ms`)
  console.log(`figs=${figs.length} plots=${plots.length} tables=${tables.length} other=${other.length} ready=${d.nReady} err=${d.nError}`)
  if (other.length) console.log(`  other (no svg, no table): ${other.join(', ')}`)
  console.log(`fromClass boxes=${d.fromClass.length} ` + d.fromClass.map((b) => `[${b.title || 'untitled'} items=${b.items} concepts=${b.concepts.length}]`).join(' '))
  console.log(`text flags: pendingClearance=${d.pendingClearanceInText} classLinksPath=${d.classLinksPathInText} chartIdRefs=${d.chartIdRefsInText} emDash=${d.emDash} semicolons=${d.semicolons}`)
  console.log(`h2s (${d.h2s.length}): ${d.h2s.join(' | ')}`)
  if (noX.length) console.log(`  plots with NO x-axis title (${noX.length}): ${noX.join(', ')}`)
  if (noY.length) console.log(`  plots with NO y-axis title (${noY.length}): ${noY.join(', ')}`)
  if (noTake.length) console.log(`  NO takeaway: ${noTake.join(', ')}`)
  if (noSrc.length) console.log(`  NO sources: ${noSrc.join(', ')}`)
  if (noUnits.length) console.log(`  NO units: ${noUnits.join(', ')}`)
  if (noNote.length) console.log(`  NO note: ${noNote.join(', ')}`)
  if (errs.length) console.log(`  NOT READY / ERROR: ${errs.join(' ; ')}`)
  if (pend.length) console.log(`  pending-clearance boxes (${pend.length}): ${pend.join(', ')}`)
  console.log(`  peer switcher on ${plots.length - noPeer}/${plots.length} plots; year sliders: ${sliders.length ? sliders.join(', ') : 'none'}`)
  console.log(`  rank lines (${ranks.length}):`)
  for (const r of ranks) console.log(`    ${r}`)
  if (d.consoleErrors?.length) console.log(`  console: ${d.consoleErrors.slice(0, 5).join(' || ')}`)
  if (d.failedRequests?.length) console.log(`  failed requests: ${d.failedRequests.slice(0, 5).join(' || ')}`)
  if (d.siteError) console.log(`  SITE ERROR: ${d.siteError}`)
  if (d.placeholder) console.log(`  placeholder: ${d.placeholder}`)
  if (d.buildStamp) console.log(`  build stamp: ${d.buildStamp}`)
}
