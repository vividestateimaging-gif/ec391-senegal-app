// r2 T5.1 session 3: home-page / s3 / s4 BACI numbers from clean parquet: group shares, broad-group RCA, HS28 RCA rank, top exports.
import { readParquet } from './r2_parquet.mjs';
import { regions, readCSV, chart, ROOT } from './r2_lib.mjs';
const reg = regions();
const groups = new Map(readCSV('config/product_groups.csv').map((r) => [r.hs2, r.broad_group]));
const sen = readParquet(`${ROOT}/data/clean/trade_sen_hs6.parquet`, ['year', 'flow', 'hs2', 'hs4', 'hs6', 'value_kusd']);
const S = sen.cols;
function senBy(year, keyFn, flow = 'export') { const m = new Map(); let t = 0; for (let i = 0; i < sen.numRows; i++) { if (S.flow[i] !== flow || S.year[i] !== year) continue; const k = keyFn(i); m.set(k, (m.get(k) || 0) + S.value_kusd[i]); t += S.value_kusd[i]; } return { m, t }; }
for (const y of [2003, 2023, 2024]) { const { m, t } = senBy(y, (i) => groups.get(S.hs2[i])); console.log(`SEN ${y} group shares:`, [...m.entries()].map(([g, v]) => `${g} ${(v / t * 100).toFixed(2)}%`).join('; '), `| total ${(t / 1e6).toFixed(4)} bn`); }
{ const { m, t } = senBy(2024, (i) => S.hs4[i]); const top = [...m.entries()].sort((a, b) => b[1] - a[1]).slice(0, 10); console.log('SEN 2024 top HS4 exports:', top.map(([k, v]) => `${k} ${(v / t * 100).toFixed(2)}%`).join('; ')); }
{ const { m, t } = senBy(2024, (i) => S.hs4[i], 'import'); const top = [...m.entries()].sort((a, b) => b[1] - a[1]).slice(0, 10); console.log('SEN 2024 top HS4 imports:', top.map(([k, v]) => `${k} ${(v / t * 100).toFixed(2)}%`).join('; ')); }
// world hs2
const w = readParquet(`${ROOT}/data/clean/trade_world_hs2.parquet`);
const W = w.cols;
console.log('is_world_total values:', [...new Set(W.is_world_total)].join(','), '| exporters flagged world:', [...new Set(W.exporter_iso3.filter((_, i) => W.is_world_total[i] === true || W.is_world_total[i] === 'True' || W.is_world_total[i] === 1))].slice(0, 5).join(' '));
function rca(year, hs2set, iso) {
  const byC = new Map(); let wk = 0, wt = 0;
  for (let i = 0; i < w.numRows; i++) { if (W.year[i] !== year) continue; const isW = W.is_world_total[i] === true; const v = W.export_value_kusd[i]; const inK = hs2set.has(W.hs2[i]);
    if (isW) { wt += v; if (inK) wk += v; continue; }
    const c = W.exporter_iso3[i]; if (!byC.has(c)) byC.set(c, [0, 0]); const a = byC.get(c); a[1] += v; if (inK) a[0] += v; }
  const shareW = wk / wt; const vals = new Map(); for (const [c, [k, t]] of byC) if (t > 0) vals.set(c, (k / t) / shareW);
  return { vals, shareW, nW: byC.size };
}
const hs2OfGroup = (g) => new Set([...groups.entries()].filter(([, b]) => b === g).map(([h]) => h));
for (const g of ['Agriculture and food', 'Fish', 'Fuels and mining', 'Chemicals', 'Manufacturing', 'Other']) { const { vals } = rca(2023, hs2OfGroup(g)); console.log(`RCA 2023 ${g}: SEN ${vals.get('SEN')?.toFixed(3)}`); }
for (const h of ['61', '62', '64']) { const { vals } = rca(2023, new Set([h])); console.log(`RCA 2023 HS${h}: SEN ${vals.get('SEN')?.toFixed(3)}`); }
{ const { vals, nW } = rca(2024, new Set(['28'])); const s = vals.get('SEN'); let r = 1, n = 0, rs = 1, ns = 0, nreg = 0; for (const [c, v] of vals) { n++; if (v > s) r++; const R = reg.get(c); if (R && R.is_aggregate === '0') nreg++; if (R?.region === 'Sub-Saharan Africa') { ns++; if (v > s) rs++; } } console.log(`HS28 RCA 2024: SEN ${s.toFixed(3)}; rank ${r} of ${n} exporters (${nreg} in regions.csv); SSA ${rs} of ${ns}; exporters in file ${nW}`); }
console.log('s4-top5-rca:', JSON.stringify(chart('s4-top5-rca').data).slice(0, 1200));
