// Throwaway check of the pure helpers added to app/scripts/test-render.mjs
// (F-20261208-2). Lifts their exact source text from the test file, so what
// runs here is what the render test runs, and tries them on the real files
// plus a few made-up cases.
// Usage (from the repo root): node reviews/fix/scratch/F-20261208-2/check_test_helpers.mjs
import fs from 'node:fs'
import path from 'node:path'

const ROOT = process.cwd()
const test = fs.readFileSync(path.join(ROOT, 'app', 'scripts', 'test-render.mjs'), 'utf8')

function lift(startText) {
  const at = test.indexOf(startText)
  if (at < 0) throw new Error(`not found: ${startText}`)
  const end = test.indexOf('\n}\n', at)
  return test.slice(at, end + 2)
}
const labelLine = test.match(/^const OFFICIAL_LABEL = .*$/m)[0]
const src = [labelLine, lift('function hostListIn('), lift('function labeledSentences('), lift('function labeledStrings(')].join('\n')
const { hostListIn, labeledSentences, labeledStrings, OFFICIAL_LABEL } = new Function(`${src}\nreturn { hostListIn, labeledSentences, labeledStrings, OFFICIAL_LABEL }`)()

let fails = 0
const ok = (name, cond, detail = '') => {
  if (!cond) fails++
  console.log(`${cond ? 'ok  ' : 'FAIL'} ${name}${!cond && detail ? `\n     ${detail}` : ''}`)
}

// Host lists, real files.
const py = fs.readFileSync(path.join(ROOT, 'scripts', 'validate_charts.py'), 'utf8')
const ts = fs.readFileSync(path.join(ROOT, 'app', 'src', 'pages', 'methods', 'manifest.ts'), 'utf8')
const vA = hostListIn(py, 'APPROVED_DOMAINS', /#.*$/, '"')
const vO = hostListIn(py, 'OFFICIAL_TEXT_DOMAINS', /#.*$/, '"')
const aA = hostListIn(ts, 'APPROVED', /\/\/.*$/, "'")
const aO = hostListIn(ts, 'OFFICIAL_TEXT', /\/\/.*$/, "'")
const aN = hostListIn(ts, 'NOT_CLEARED', /\/\/.*$/, "'")
console.log('validator approved', vA.length, vA.join(' '))
console.log('validator official', vO.join(' '))
console.log('app approved', aA.length)
console.log('app official', aO.join(' '))
console.log('app not cleared', aN.join(' '))
ok('approved lists equal (20 hosts)', JSON.stringify(vA) === JSON.stringify(aA) && vA.length === 20)
ok('official lists equal (5 hosts)', JSON.stringify(vO) === JSON.stringify(aO) && vO.length === 5)
ok('not-cleared list is ecowas.int and ustr.gov', JSON.stringify(aN) === JSON.stringify(['ecowas.int', 'ustr.gov']))
// The parser must not be fooled: a host added in a comment does not count, a real addition does.
const tsComment = ts.replace("const OFFICIAL_TEXT = ['congress.gov',", "const OFFICIAL_TEXT = [// 'evil.org'\n'congress.gov',")
ok('a host inside a comment is ignored', JSON.stringify(hostListIn(tsComment, 'OFFICIAL_TEXT', /\/\/.*$/, "'")) === JSON.stringify(aO))
const tsExtra = ts.replace("'faolex.fao.org']", "'faolex.fao.org', 'ecowas.int']")
ok('an added host changes the list (the check would fail)', JSON.stringify(hostListIn(tsExtra, 'OFFICIAL_TEXT', /\/\/.*$/, "'")) !== JSON.stringify(vO))
ok('a missing list gives null', hostListIn(ts, 'NO_SUCH_LIST', /\/\/.*$/, "'") === null)

// Labeled sentences, real page text.
const s7 = fs.readFileSync(path.join(ROOT, 'content', 's7.md'), 'utf8')
const sentences = labeledSentences(s7)
console.log(`\n${sentences.length} labeled sentences in content/s7.md:`)
for (const s of sentences) console.log(`  - ${s}`)
ok('7 labeled sentences, as many as labels in the text', sentences.length === 7 && s7.split(OFFICIAL_LABEL).length - 1 === 7)
ok('each sentence ends with the label', sentences.every((s) => s.endsWith(OFFICIAL_LABEL)))
ok('no sentence starts with a list marker or a chart id', sentences.every((s) => !/^[-*+]\s|^\(s7-/.test(s)))
ok('the zone bullet starts at its date', sentences.some((s) => s.startsWith('January 2017: the companion law on zone incentives')))
ok('the two AfCFTA sentences of 7.2 are separate', sentences.filter((s) => s.startsWith('According to the')).length === 2)
ok('the closing note quotes the label', sentences.some((s) => s.startsWith('Each one is followed by "')))
// Made-up text: a link and emphasis are read as the reader sees them, and a list item never runs into the next.
const fake = `Intro.\n\n- First item [linked text](https://x.org) has **bold** words ${OFFICIAL_LABEL} (s7-a).\n- Second item. Its fact ${OFFICIAL_LABEL}.\n\nPara one\nwrapped line ${OFFICIAL_LABEL}.`
const got = labeledSentences(fake)
ok(
  'made-up text: links, emphasis, list items and wrapped lines',
  JSON.stringify(got) ===
    JSON.stringify([`First item linked text has bold words ${OFFICIAL_LABEL}`, `Its fact ${OFFICIAL_LABEL}`, `Para one wrapped line ${OFFICIAL_LABEL}`]),
  JSON.stringify(got),
)

// Labeled strings, real charts.
for (const id of ['s7-agreements', 's7-integration-stages', 's7-bloc-members', 's7-sez-regime', 's7-tariff-ranks']) {
  const c = JSON.parse(fs.readFileSync(path.join(ROOT, 'charts', `${id}.json`), 'utf8'))
  const strings = labeledStrings(c)
  console.log(`${id}: ${strings.length} labeled strings outside the note and sources`)
}
const agreements = JSON.parse(fs.readFileSync(path.join(ROOT, 'charts', 's7-agreements.json'), 'utf8'))
ok('s7-agreements: 3 labeled strings (two cells and the takeaway), none from the note', labeledStrings(agreements).length === 3)
ok('a chart without the label gives none', labeledStrings(JSON.parse(fs.readFileSync(path.join(ROOT, 'charts', 's7-tariff-ranks.json'), 'utf8'))).length === 0)

console.log(`\n${fails} failure(s)`)
process.exit(fails ? 1 : 0)
