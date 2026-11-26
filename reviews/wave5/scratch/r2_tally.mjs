// r2 T5.1 session 3: tally the results files (rows = checked claims; also sum plotted points named in the rows).
import fs from 'fs';
import { readCSV, SCRATCH } from './r2_lib.mjs';
const files = fs.readdirSync(SCRATCH).filter((f) => /^r2_results_.*\.csv$/.test(f)).sort();
let all = [];
for (const f of files) {
  const rows = readCSV(`${SCRATCH}/${f}`);
  const cnt = {}; for (const r of rows) { const m = (r.match || '').toLowerCase(); const k = m.startsWith('match') ? 'match' : m.includes('mismatch') ? 'mismatch' : m.includes('untrace') ? 'untraceable' : m.includes('not') ? 'not re-derived' : m || 'blank'; cnt[k] = (cnt[k] || 0) + 1; }
  console.log(f, rows.length, JSON.stringify(cnt));
  all = all.concat(rows.map((r) => ({ ...r, file: f })));
}
const pts = all.reduce((a, r) => { const m = /(\d[\d,]*) (?:plotted )?points/.exec(`${r.what} ${r.shown}`); return a + (m ? +m[1].replace(/,/g, '') : 0); }, 0);
console.log('total rows', all.length, '| plotted points named in rows', pts);
for (const r of all) { const m = (r.match || '').toLowerCase(); if (!m.startsWith('match')) console.log(`NON-MATCH [${r.file}] ${r.where} | ${r.what} | shown ${r.shown} | derived ${r.derived} | ${r.match} | ${r.note}`); }
