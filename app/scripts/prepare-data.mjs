#!/usr/bin/env node
// Runs before every `npm run dev` and `npm run build` (the "predev" and
// "prebuild" scripts in package.json).
//
// 1. Runs python3 ../scripts/validate_charts.py and stops if any chart fails.
// 2. Copies ../charts/*.json, ../config/*.json, ../content/*.md,
//    ../prompt-log/PROMPTS.md, ../prompt-log/OTHER-TOOLS.md, ../AI-CHECKS.md
//    and ../data/MANIFEST.csv into app/public/data/ (wiped first). Stops if a
//    file in ../charts/ is a mock or test chart, or still has the retired
//    "pending_clearance" field (charts/SCHEMA.md, DECISIONS.md C1 to C4).
// 3. Writes app/public/data/index.json, the list the pages load charts from,
//    plus "official_texts": the web addresses of the official texts outside the
//    approved list that real charts cite (sources marked
//    "outside_approved_list", DECISIONS.md R3), for the Methods data dictionary.
//
// Flags (never used by `npm run build`):
//   --mock      also add the 3 mock charts in app/mock/ (npm run dev:mock)
//   --fixtures  also add the test charts in app/tests/fixtures/charts/ (render test)
// Env: PYTHON=/path/to/python3 if python3 is not on PATH.

import { spawnSync } from 'node:child_process'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const ROOT = path.resolve(APP, '..')
const OUT = path.join(APP, 'public', 'data')

const args = new Set(process.argv.slice(2))
const withFixtures = args.has('--fixtures')
const withMock = withFixtures || args.has('--mock')

const rel = (p) => path.relative(ROOT, p).split(path.sep).join('/')
const log = (msg) => console.log(`[prepare-data] ${msg}`)
function fail(msg) {
  console.error(`\n[prepare-data] STOP: ${msg}\n`)
  process.exit(1)
}

// 1. Validate every chart in ../charts with the project's validator.
const validator = path.join(ROOT, 'scripts', 'validate_charts.py')
if (!fs.existsSync(validator)) {
  fail(`${validator} not found. The app must sit in app/ inside the project repo.`)
}
const python = process.env.PYTHON || 'python3'
log(`Running ${python} scripts/validate_charts.py`)
const res = spawnSync(python, [validator], { cwd: ROOT, encoding: 'utf8' })
if (res.error) fail(`could not run ${python} (${res.error.message}). Install Python 3 or set PYTHON to its path.`)
if (res.stdout) process.stdout.write(res.stdout)
if (res.stderr) process.stderr.write(res.stderr)
if (res.status !== 0) fail('chart validation failed. Fix the chart files listed above, then build again.')

// 2. Start from an empty public/data so nothing stale (like mock charts) survives.
fs.rmSync(OUT, { recursive: true, force: true })
for (const d of ['charts', 'config', 'content', 'docs']) fs.mkdirSync(path.join(OUT, d), { recursive: true })

const listFiles = (dir, ext) =>
  fs.existsSync(dir)
    ? fs
        .readdirSync(dir)
        .filter((f) => f.endsWith(ext) && !f.startsWith('.'))
        .sort((a, b) => a.localeCompare(b, 'en', { numeric: true }))
    : []

function readJson(file) {
  try {
    return JSON.parse(fs.readFileSync(file, 'utf8'))
  } catch (e) {
    fail(`${rel(file)} is not valid JSON (${e.message})`)
  }
}

const charts = []
const seen = new Map()
// Official texts outside the approved list that real charts cite. The validator
// allows them only on sources marked this way, with the label in the chart.
const officialTexts = new Set()

function addChart(file, kind) {
  const c = readJson(file)
  const id = path.basename(file, '.json')
  const isTest = c?.mock === true || id.startsWith('mock-') || id.startsWith('fixture-')
  if (kind === 'real' && isTest) {
    fail(`${rel(file)} is a mock or test chart. Mock charts live in app/mock/ and must never be in charts/.`)
  }
  // The fallbacks became final on Tue Dec 8 2026, so the site no longer shows
  // this field. A chart that still has it may rest on a source that was never
  // cleared, so the build stops instead of hiding it. Test fixtures keep it on
  // purpose: the render test checks that it shows nothing.
  if (kind === 'real' && c && typeof c === 'object' && 'pending_clearance' in c) {
    fail(
      `${rel(file)} still has the retired "pending_clearance" field. The fallbacks are final (DECISIONS.md C1 to C4, charts/SCHEMA.md), ` +
        'so no chart may carry it. Check the chart rests only on approved sources, then rebuild it with its section script.',
    )
  }
  if (seen.has(id)) fail(`two chart files share the id '${id}': ${seen.get(id)} and ${rel(file)}`)
  seen.set(id, rel(file))
  fs.copyFileSync(file, path.join(OUT, 'charts', `${id}.json`))
  if (kind === 'real' && Array.isArray(c?.sources)) {
    for (const s of c.sources) {
      if (s && s.outside_approved_list === true && typeof s.url === 'string') officialTexts.add(s.url)
    }
  }
  const strings = (v) => (Array.isArray(v) ? v.filter((x) => typeof x === 'string' && x.trim()) : [])
  charts.push({
    id,
    file: `charts/${id}.json`,
    source: rel(file),
    section: c && c.section !== undefined && c.section !== null ? String(c.section) : null,
    title: typeof c?.title === 'string' ? c.title : null,
    type: typeof c?.type === 'string' ? c.type : null,
    peer_switcher: c?.peer_switcher === true,
    year_slider: c?.year_slider === true,
    // Copied as written, so a page knows which questions a chart answers and
    // its rank line before the chart file loads.
    rubric_rows: strings(c?.rubric_rows),
    rank: c?.rank && typeof c.rank === 'object' && !Array.isArray(c.rank) ? c.rank : null,
    mock: kind !== 'real',
    fixture: kind === 'fixture',
  })
}

for (const f of listFiles(path.join(ROOT, 'charts'), '.json')) addChart(path.join(ROOT, 'charts', f), 'real')
if (withMock) {
  for (const f of listFiles(path.join(APP, 'mock'), '.json')) addChart(path.join(APP, 'mock', f), 'mock')
}
if (withFixtures) {
  const dir = path.join(APP, 'tests', 'fixtures', 'charts')
  for (const f of listFiles(dir, '.json')) addChart(path.join(dir, f), 'fixture')
}

const config = []
for (const f of listFiles(path.join(ROOT, 'config'), '.json')) {
  const src = path.join(ROOT, 'config', f)
  readJson(src)
  fs.copyFileSync(src, path.join(OUT, 'config', f))
  config.push(path.basename(f, '.json'))
}

const content = []
for (const f of listFiles(path.join(ROOT, 'content'), '.md')) {
  if (f.toLowerCase() === 'readme.md') continue
  fs.copyFileSync(path.join(ROOT, 'content', f), path.join(OUT, 'content', f))
  content.push(path.basename(f, '.md'))
}

const docs = { prompts: null, other_tools: null, ai_checks: null, manifest: null }
function copyDoc(key, src, name) {
  if (!fs.existsSync(src)) {
    log(`note: ${rel(src)} not found, skipped`)
    return
  }
  fs.copyFileSync(src, path.join(OUT, 'docs', name))
  docs[key] = `docs/${name}`
}
copyDoc('prompts', path.join(ROOT, 'prompt-log', 'PROMPTS.md'), 'PROMPTS.md')
copyDoc('other_tools', path.join(ROOT, 'prompt-log', 'OTHER-TOOLS.md'), 'OTHER-TOOLS.md')
copyDoc('ai_checks', path.join(ROOT, 'AI-CHECKS.md'), 'AI-CHECKS.md')
copyDoc('manifest', path.join(ROOT, 'data', 'MANIFEST.csv'), 'MANIFEST.csv')

// 3. The index the pages read.
const index = {
  generated: new Date().toISOString(),
  mode: withMock ? 'mock' : 'production',
  charts,
  content,
  config,
  official_texts: [...officialTexts].sort(),
  docs,
}
fs.writeFileSync(path.join(OUT, 'index.json'), `${JSON.stringify(index, null, 2)}\n`)

const mockCount = charts.filter((c) => c.mock).length
log(
  `Wrote public/data/index.json: ${charts.length} chart file(s)${mockCount ? ` (${mockCount} mock or test)` : ''}, ` +
    `${content.length} page text file(s), config: ${config.join(', ') || 'none'}, ` +
    `${officialTexts.size} official text(s) outside the approved list cited with a label.`,
)
if (withMock) log('MOCK MODE: mock charts are included. Do not deploy this output.')
