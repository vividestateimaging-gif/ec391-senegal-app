// T5.3 grader scratch (Node port): compare repo vs dist vs live, audit chart JSON fields.
// Read-only on the repo. Writes only reviews/wave5/scratch/chart-audit.json.
import fs from 'node:fs'
import path from 'node:path'
import crypto from 'node:crypto'

const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
const DIST = path.join(ROOT, 'app', 'dist', 'data')
const LIVE = 'https://ec391-senegal-app.vercel.app/data'
const OUT = path.join(ROOT, 'reviews', 'wave5', 'scratch')

const sha = (b) => (b ? crypto.createHash('sha256').update(b).digest('hex').slice(0, 12) : 'MISSING')
const read = (p) => (fs.existsSync(p) ? fs.readFileSync(p) : null)
async function fetchBuf(url) {
  try {
    const r = await fetch(url, { headers: { 'User-Agent': 'T5.3-grader' } })
    if (!r.ok) return null
    return Buffer.from(await r.arrayBuffer())
  } catch { return null }
}
const list = (dir, ext) => fs.readdirSync(dir).filter((f) => f.endsWith(ext)).sort()

const contentFiles = list(path.join(ROOT, 'content'), '.md').filter((f) => f.toLowerCase() !== 'readme.md')
const chartFiles = list(path.join(ROOT, 'charts'), '.json')
const configFiles = list(path.join(ROOT, 'config'), '.json')

async function compare(files, repoDir, distDir, liveDir) {
  const rows = []
  for (const f of files) {
    const repo = read(path.join(repoDir, f))
    const dist = read(path.join(distDir, f))
    const live = await fetchBuf(`${liveDir}/${f}`)
    rows.push({ file: f, repo: sha(repo), dist: sha(dist), live: sha(live), dist_same: !!dist && dist.equals(repo), live_same: !!live && live.equals(repo) })
  }
  return rows
}

const summary = {}
const cmpContent = await compare(contentFiles, path.join(ROOT, 'content'), path.join(DIST, 'content'), `${LIVE}/content`)
const cmpCharts = await compare(chartFiles, path.join(ROOT, 'charts'), path.join(DIST, 'charts'), `${LIVE}/charts`)
const cmpConfig = await compare(configFiles, path.join(ROOT, 'config'), path.join(DIST, 'config'), `${LIVE}/config`)
const docs = [['AI-CHECKS.md', path.join(ROOT, 'AI-CHECKS.md')], ['PROMPTS.md', path.join(ROOT, 'prompt-log', 'PROMPTS.md')], ['MANIFEST.csv', path.join(ROOT, 'data', 'MANIFEST.csv')], ['OTHER-TOOLS.md', path.join(ROOT, 'prompt-log', 'OTHER-TOOLS.md')]]
const cmpDocs = []
for (const [name, p] of docs) {
  const repo = read(p)
  const dist = read(path.join(DIST, 'docs', name))
  const live = await fetchBuf(`${LIVE}/docs/${name}`)
  cmpDocs.push({ file: name, repo_bytes: repo?.length ?? null, dist_bytes: dist?.length ?? null, live_bytes: live?.length ?? null, dist_same: !!dist && !!repo && dist.equals(repo), live_same: !!live && !!repo && live.equals(repo) })
}
const liveIndex = await fetchBuf(`${LIVE}/index.json`)
const distIndex = read(path.join(DIST, 'index.json'))
summary.live_index_generated = liveIndex ? JSON.parse(liveIndex.toString()).generated : null
summary.dist_index_generated = distIndex ? JSON.parse(distIndex.toString()).generated : null
summary.live_chart_count = liveIndex ? JSON.parse(liveIndex.toString()).charts.length : null
summary.dist_chart_count = distIndex ? JSON.parse(distIndex.toString()).charts.length : null
summary.repo_chart_count = chartFiles.length
summary.content_dist_diff = cmpContent.filter((r) => !r.dist_same).map((r) => r.file)
summary.content_live_diff = cmpContent.filter((r) => !r.live_same).map((r) => r.file)
summary.charts_dist_diff = cmpCharts.filter((r) => !r.dist_same).map((r) => r.file)
summary.charts_live_diff = cmpCharts.filter((r) => !r.live_same).map((r) => r.file)
summary.config_dist_diff = cmpConfig.filter((r) => !r.dist_same).map((r) => r.file)
summary.config_live_diff = cmpConfig.filter((r) => !r.live_same).map((r) => r.file)
summary.docs = cmpDocs
// live index charts not in repo and vice versa
if (liveIndex) {
  const liveIds = new Set(JSON.parse(liveIndex.toString()).charts.map((c) => c.id))
  const repoIds = new Set(chartFiles.map((f) => f.replace(/\.json$/, '')))
  summary.live_only_charts = [...liveIds].filter((i) => !repoIds.has(i))
  summary.repo_only_charts = [...repoIds].filter((i) => !liveIds.has(i))
}

// ---------- chart field audit ----------
const AX = new Set(['line', 'bar', 'stacked_bar', 'scatter', 'heatmap'])
const unitWords = /(%|percent|USD|US\$|dollar|index|years?|km|tonnes|score|ratio|share|people|number|count|rank|billion|million|FCFA|CFA|points?|0 to|1 =|per |log|elasticity|coefficient|times)/i
const internalId = /\b(G1\.\d+|T\d\.\d+|D\d{1,2}\b|X\d\b|F-2026)/g
const audit = []
for (const f of chartFiles) {
  const c = JSON.parse(read(path.join(ROOT, 'charts', f)).toString())
  const issues = []
  const t = c.type
  if (AX.has(t)) {
    if (!c.x_label) issues.push('no x_label')
    if (!c.y_label) issues.push('no y_label')
    else if (!unitWords.test(c.y_label)) issues.push(`y_label has no unit word: '${c.y_label}'`)
  }
  if (!c.units) issues.push('no units')
  if (!c.note || c.note.length < 20) issues.push('note missing or very short')
  const srcs = c.sources || []
  if (!srcs.length) issues.push('no sources')
  for (const s of srcs) { if (!s.url) issues.push('source without url'); if (!s.retrieved) issues.push('source without retrieved date') }
  if (!c.takeaway) issues.push('no takeaway')
  else if (!/\d/.test(c.takeaway)) issues.push('takeaway has no number')
  let rankInfo = null
  if (c.rank) {
    rankInfo = { global: c.rank.global, global_n: c.rank.global_n, regional: c.rank.regional, regional_n: c.rank.regional_n, year: c.rank.year, index: c.rank.index }
    if (c.rank.global == null) issues.push('rank has no global')
    if (c.rank.regional == null) issues.push('rank has no regional')
  }
  const blob = ['title', 'subtitle', 'note', 'takeaway', 'x_label', 'y_label', 'units'].map((k) => String(c[k] ?? '')).join(' ')
  const ids = blob.match(internalId)
  if (ids) issues.push('internal id in chart text: ' + [...new Set(ids)].join(', '))
  if (blob.includes('—')) issues.push('em dash in chart text')
  if (blob.includes(';')) issues.push('semicolon in chart text')
  let span = null
  try {
    if (['line', 'bar', 'stacked_bar', 'scatter'].includes(t)) {
      const xs = c.data.series.flatMap((s) => (s.x || []).filter((x) => typeof x === 'number'))
      if (xs.length) span = [Math.min(...xs), Math.max(...xs)]
    }
  } catch {}
  const nSeries = c.data?.series?.length ?? null
  const seriesNames = c.data?.series?.map((s) => s.name).slice(0, 12) ?? null
  audit.push({ id: c.id, section: String(c.section), type: t, title: c.title, subtitle: c.subtitle ?? null, x_label: c.x_label ?? null, y_label: c.y_label ?? null, units: c.units, takeaway: c.takeaway, note: c.note, sources: srcs.map((s) => [s.name, s.url, s.retrieved]), rank: rankInfo, rubric_rows: c.rubric_rows, pending: c.pending_clearance ?? null, peer_switcher: !!c.peer_switcher, year_slider: !!c.year_slider, x_span: span, n_series: nSeries, series_names: seriesNames, columns: c.data?.columns ?? null, n_rows: c.data?.rows?.length ?? null, script: c.script, issues })
}

// ---------- placement in page text ----------
const placed = {}
const refMissing = new Set()
const textChecks = {}
const allIds = new Set(audit.map((a) => a.id))
for (const f of contentFiles) {
  const txt = read(path.join(ROOT, 'content', f)).toString()
  for (const m of txt.matchAll(/\[\[chart:([a-z0-9-]+)\]\]/g)) (placed[m[1]] ||= []).push(f)
  for (const m of txt.matchAll(/\(([^()]*)\)/g)) for (const tok of m[1].matchAll(/\b((?:s\d|gravity)-[a-z0-9-]+)\b/g)) if (!allIds.has(tok[1])) refMissing.add(`${f}: ${tok[1]}`)
  textChecks[f] = { em_dash: (txt.match(/—/g) || []).length, semicolon: (txt.match(/;/g) || []).length, pending_clearance: (txt.match(/\(pending clearance\)/g) || []).length, class_links_mentions: (txt.match(/config\/class_links\.json/g) || []).length, internal_ids: [...new Set(txt.match(internalId) || [])], words: txt.split(/\s+/).length, chart_markers: (txt.match(/\[\[chart:/g) || []).length }
}
summary.charts_placed_in_text = [...allIds].filter((i) => placed[i]).length
summary.charts_not_placed = [...allIds].filter((i) => !placed[i]).sort()
summary.placed_but_missing = Object.keys(placed).filter((i) => !allIds.has(i)).sort()
summary.charts_placed_twice = Object.fromEntries(Object.entries(placed).filter(([, v]) => v.length > 1))
summary.referenced_ids_missing = [...refMissing].sort()
summary.text_checks = textChecks
summary.charts_with_rank_field = audit.filter((a) => a.rank).map((a) => a.id).sort()
summary.charts_with_issues = Object.fromEntries(audit.filter((a) => a.issues.length).map((a) => [a.id, a.issues]))
summary.pending_clearance_charts = audit.filter((a) => a.pending).map((a) => a.id).sort()
summary.by_section = {}
for (const a of audit) (summary.by_section[a.section] ||= []).push(a.id)
summary.types = {}
for (const a of audit) summary.types[a.type] = (summary.types[a.type] || 0) + 1

fs.writeFileSync(path.join(OUT, 'chart-audit.json'), JSON.stringify({ summary, charts: audit, compare: { content: cmpContent, charts: cmpCharts, config: cmpConfig } }, null, 1))
console.log(JSON.stringify(summary, null, 1))
