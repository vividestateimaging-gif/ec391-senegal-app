// r2 T5.1 session 3: compare remaining s3/s4 BACI charts with the clean parquet (top exports/imports, structure, broad-group RCA).
import { readParquet } from './r2_parquet.mjs';
import { regions, readCSV, chart, ROOT, close } from './r2_lib.mjs';
const reg = regions();
const groups = new Map(readCSV('config/product_groups.csv').map((r) => [r.hs2, r.broad_group]));
for (const id of ['s3-top-exports', 's3-top-imports', 's3-export-structure', 's3-import-structure', 's4-rca-broad-groups']) {
  const c = chart(id); const d = c.data;
  console.log(`\n${id} | units ${c.units} | series ${(d.series || []).map((s) => `${s.name}[${s.iso3 || ''}] n${s.x.length} x0=${s.x[0]} y0=${s.y[0]}`).join(' ; ').slice(0, 700)} | cols ${JSON.stringify(d.columns || '').slice(0, 200)} | row0 ${JSON.stringify((d.rows || [])[0] || '').slice(0, 200)}`);
}
const sen = readParquet(`${ROOT}/data/clean/trade_sen_hs6.parquet`, ['year', 'flow', 'hs2', 'hs4', 'value_kusd']); const S = sen.cols;
const agg = (flow, year, key) => { const m = new Map(); let t = 0; for (let i = 0; i < sen.numRows; i++) { if (S.flow[i] !== flow || S.year[i] !== year) continue; const k = key(i); m.set(k, (m.get(k) || 0) + S.value_kusd[i]); t += S.value_kusd[i]; } return { m, t }; };
// structure charts: series = groups, x = years, y = share or value
for (const [id, flow] of [['s3-export-structure', 'export'], ['s3-import-structure', 'import']]) {
  const c = chart(id); let n = 0, bad = 0;
  const cache = new Map();
  for (const s of c.data.series) s.x.forEach((x, k) => { const y = s.y[k]; if (y == null) return; n++; if (!cache.has(x)) cache.set(x, agg(flow, +x, (i) => groups.get(S.hs2[i]))); const { m, t } = cache.get(x); const v = m.get(s.name) || 0; const share = v / t * 100, bn = v / 1e6; if (!(close(share, y) || close(bn, y))) { bad++; if (bad < 4) console.log(`  BAD ${id} ${s.name} ${x}: shown ${y}, share ${share.toFixed(4)}, bn ${bn.toFixed(4)}`); } });
  console.log(`${id}: ${n} points, ${bad} not matching (share or US$ bn)`);
}
// broad-group RCA, all series (SSA treated as one economy)
const w = readParquet(`${ROOT}/data/clean/trade_world_hs2.parquet`); const W = w.cols;
const c = chart('s4-rca-broad-groups');
const yr = 2023; const by = new Map(); const wg = new Map(); let wt = 0;
for (let i = 0; i < w.numRows; i++) { if (W.year[i] !== yr) continue; const g = groups.get(W.hs2[i]); const v = W.export_value_kusd[i]; if (W.is_world_total[i] === true) { wt += v; wg.set(g, (wg.get(g) || 0) + v); continue; } const e = W.exporter_iso3[i]; const keys = [e]; if (reg.get(e)?.region === 'Sub-Saharan Africa') keys.push('SSA'); for (const k of keys) { if (!by.has(k)) by.set(k, { t: 0, g: new Map() }); const o = by.get(k); o.t += v; o.g.set(g, (o.g.get(g) || 0) + v); } }
let n = 0, bad = 0;
for (const s of c.data.series) { const key = s.iso3 && by.has(s.iso3) ? s.iso3 : (/Sub-Saharan/.test(s.name) ? 'SSA' : s.iso3); const o = by.get(key); s.x.forEach((g, k) => { const y = s.y[k]; if (y == null) return; n++; const r = ((o.g.get(g) || 0) / o.t) / ((wg.get(g) || 0) / wt); if (!close(r, y)) { bad++; console.log(`  BAD rca ${s.name} ${g}: shown ${y} derived ${r.toFixed(4)}`); } }); }
console.log(`s4-rca-broad-groups: ${n} points, ${bad} not matching`);
