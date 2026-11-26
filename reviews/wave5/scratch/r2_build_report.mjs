// r2 T5.1 session 3: build reviews/verify-report.md from the r2_results_*.csv files (with later-session corrections) + narrative.
import fs from 'fs';
import { readCSV, SCRATCH, ROOT } from './r2_lib.mjs';

const order = ['home', 's1', 's2_macro', 's2_gov', 's3', 's4', 's5', 's6', 's7', 's9', 'gravity'];
const S3 = 'session 3 (node, parquet reader)';
const overrides = [
  { f: 's2_gov', w: 's2-lpi', set: { match: 'match', derived: 'session 2 redo with iso2 ids equals the shown values', note: 'Session 1 MISMATCH was my script: the raw LPI JSON leaves iso3 blank for CD, RS, TL, TW and YE. Counting them (Taiwan above Senegal in every edition) gives the shown ranks and N, which equal the official LPI (141 of 160 in 2018)' } },
  { f: 's3', w: 's3-top-exports', set: { match: 'match (vs clean)', derived: `40 table cells and the top-10 list re-derived, ${S3}; 7108 = 12.05; top 10 = 67.04`, note: 'BACI raw zip not on Mac' } },
  { f: 's3', w: 's3-top-imports', set: { match: 'match (vs clean)', derived: `40 table cells and the top-10 list re-derived, ${S3}; top 10 = 40.31`, note: '' } },
  { f: 's3', w: 's3-export-structure', set: { match: 'match (vs clean)', derived: `132 points re-derived, ${S3}; 2003 fuels and mining 12.95`, note: '' } },
  { f: 's3', w: 's3-import-structure', set: { match: 'match (vs clean)', derived: `132 points re-derived, ${S3}`, note: '' } },
  { f: 's3', w: 's3-partner-hhi-exports', set: { match: 'match (vs clean)', derived: `0.0870; 62 of 208; 8 of 48; 2013 21 of 208; 2023 78 of 208 13 of 48; median 0.1256, ${S3}`, note: 'N = World Bank economies with a region; 1 = most diversified' } },
  { f: 's3', w: 's3-partner-hhi-imports', set: { match: 'match (vs clean)', derived: `0.0600; 19 of 208; 1 of 48; 2023 18 of 208 2 of 48; median 0.1252; Ghana 2024 0.247, ${S3}`, note: 'Ghana 2024 0.247 reflects BACI import partners falling from 206 to 113 (incomplete year), not flagged on the chart' } },
  { f: 's3', w: 's3-commodity-shift', set: { match: 'partial', derived: `SEN 40.635 (2003) to 20.421 (2024) match, ${S3}; peer series and Mali HS52 not re-derived`, note: '' } },
  { f: 's4', w: 's4-top5-rca', set: { match: 'match (vs clean)', derived: `all 5 rows x 7 columns re-derived (RCA 2024/2023/2014, share, ranks of 208 and 48), ${S3}`, note: 'N = World Bank economies with a region' } },
  { f: 's4', w: 's4-rca-broad-groups', set: { match: 'match (vs clean)', derived: `96 points (Senegal, 14 West African economies, SSA as one exporter) re-derived, ${S3}`, note: '' } },
];
let rows = [];
for (const key of order) {
  const f = `${SCRATCH}/r2_results_${key}.csv`; if (!fs.existsSync(f)) { console.log('missing', f); continue; }
  for (const r of readCSV(f)) { const o = overrides.find((x) => x.f === key && r.where.startsWith(x.w)); if (o) Object.assign(r, o.set); rows.push({ sec: key, ...r }); }
}
const cls = (m) => { m = (m || '').toLowerCase(); if (m.startsWith('match')) return 'match'; if (m.includes('mismatch')) return 'mismatch'; if (m.includes('untrace')) return 'untraceable'; return 'not re-derived'; };
const tally = rows.reduce((a, r) => ((a[cls(r.match)] = (a[cls(r.match)] || 0) + 1), a), {});
const pts = rows.reduce((a, r) => { const m = /(\d[\d,]*) (?:plotted )?points/.exec(`${r.what} ${r.shown} ${r.derived}`); return a + (m ? +m[1].replace(/,/g, '') : 0); }, 0);
const esc = (s) => String(s || '').replace(/\|/g, '/').replace(/\n/g, ' ');
const head = fs.readFileSync(`${SCRATCH}/r2_report_head.md`, 'utf8')
  .replace('{{N}}', rows.length).replace('{{MATCH}}', tally.match || 0).replace('{{MISMATCH}}', tally.mismatch || 0)
  .replace('{{UNTRACE}}', tally.untraceable || 0).replace('{{NOTRE}}', tally['not re-derived'] || 0).replace('{{PTS}}', pts.toLocaleString('en-US'));
let out = head + '\n';
const label = { home: 'Home page', s1: 'Section 1', s2_macro: 'Section 2 (macro)', s2_gov: 'Section 2 (governance, indices)', s3: 'Section 3', s4: 'Section 4', s5: 'Section 5', s6: 'Section 6', s7: 'Section 7', s9: 'Section 9', gravity: 'Gravity page' };
for (const key of order) {
  const rs = rows.filter((r) => r.sec === key); if (!rs.length) continue;
  out += `\n### ${label[key]} (${rs.length} rows)\n\n| Where (page, chart id) | What | Value shown | Value re-derived | Raw file | Match | Note |\n|---|---|---|---|---|---|---|\n`;
  for (const r of rs) out += `| ${esc(r.where)} | ${esc(r.what)} | ${esc(r.shown)} | ${esc(r.derived)} | ${esc(r.raw)} | ${esc(r.match)} | ${esc(r.note)} |\n`;
}
fs.writeFileSync(`${ROOT}/reviews/verify-report.md`, out);
console.log('rows', rows.length, JSON.stringify(tally), 'points named', pts, '-> reviews/verify-report.md', out.length, 'chars');
