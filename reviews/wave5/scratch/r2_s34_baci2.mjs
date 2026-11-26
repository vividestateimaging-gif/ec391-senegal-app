// r2 T5.1 session 3: manufactures share (commodity_or_manufacture column) and N for the RCA ranks of 208.
import { readParquet } from './r2_parquet.mjs';
import { regions, readCSV, ROOT } from './r2_lib.mjs';
const reg = regions();
const cm = new Map(readCSV('config/product_groups.csv').map((r) => [r.hs2, r.commodity_or_manufacture]));
const sen = readParquet(`${ROOT}/data/clean/trade_sen_hs6.parquet`, ['year', 'flow', 'hs2', 'value_kusd']);
const S = sen.cols;
for (const y of [2003, 2024]) { let t = 0, m = 0; for (let i = 0; i < sen.numRows; i++) { if (S.flow[i] !== 'export' || S.year[i] !== y) continue; t += S.value_kusd[i]; if (cm.get(S.hs2[i]) === 'Manufactures') m += S.value_kusd[i]; } console.log(`SEN ${y} manufactures (commodity_or_manufacture) ${(m / t * 100).toFixed(3)}%`); }
const w = readParquet(`${ROOT}/data/clean/trade_world_hs2.parquet`); const W = w.cols;
const byC = new Map(); let wk = 0, wt = 0;
for (let i = 0; i < w.numRows; i++) { if (W.year[i] !== 2024) continue; const v = W.export_value_kusd[i]; const k = W.hs2[i] === '28'; if (W.is_world_total[i] === true) { wt += v; if (k) wk += v; continue; } const c = W.exporter_iso3[i]; if (!byC.has(c)) byC.set(c, [0, 0]); const a = byC.get(c); a[1] += v; if (k) a[0] += v; }
const rcaV = new Map([...byC].map(([c, [k, t]]) => [c, (k / t) / (wk / wt)]));
const s = rcaV.get('SEN');
const variants = {
  'all exporters': () => true,
  'in regions.csv, not aggregate': (c) => reg.get(c)?.is_aggregate === '0',
  'WB economies (region non-empty)': (c) => reg.get(c)?.is_aggregate === '0' && reg.get(c).region !== '',
  'WB economies with HS28 > 0': (c) => reg.get(c)?.is_aggregate === '0' && reg.get(c).region !== '' && byC.get(c)[0] > 0,
};
for (const [lab, f] of Object.entries(variants)) { let r = 1, n = 0; for (const [c, v] of rcaV) { if (!f(c)) continue; n++; if (v > s) r++; } console.log(`HS28 RCA 2024 rank, ${lab}: ${r} of ${n}`); }
// every row of s4-top5-rca: RCA 2024 / 2023 / 2014, share 2024, ranks of 208 and SSA
const wb = (c) => reg.get(c)?.is_aggregate === '0' && reg.get(c).region !== '';
function rcaYear(y, hs) { const by = new Map(); let k = 0, t = 0; for (let i = 0; i < w.numRows; i++) { if (W.year[i] !== y) continue; const v = W.export_value_kusd[i]; const inK = W.hs2[i] === hs; if (W.is_world_total[i] === true) { t += v; if (inK) k += v; continue; } const c = W.exporter_iso3[i]; if (!by.has(c)) by.set(c, [0, 0]); const a = by.get(c); a[1] += v; if (inK) a[0] += v; } return { r: new Map([...by].map(([c, [a, b]]) => [c, (a / b) / (k / t)])), share: by.get('SEN')[0] / by.get('SEN')[1] * 100 }; }
for (const hs of ['67', '25', '03', '28', '12']) {
  const a = rcaYear(2024, hs), b = rcaYear(2023, hs), c = rcaYear(2014, hs); const s = a.r.get('SEN');
  let rk = 1, n = 0, rs = 1, ns = 0; for (const [cc, v] of a.r) { if (!wb(cc)) continue; n++; if (v > s) rk++; if (reg.get(cc).region === 'Sub-Saharan Africa') { ns++; if (v > s) rs++; } }
  console.log(`HS${hs}: RCA 2024 ${s.toFixed(2)} 2023 ${b.r.get('SEN').toFixed(2)} 2014 ${c.r.get('SEN').toFixed(2)} share 2024 ${a.share.toFixed(1)} | rank ${rk} of ${n}, SSA ${rs} of ${ns}`);
}
const notReg =[...byC.keys()].filter((c) => !reg.get(c)); console.log('exporters not in regions.csv:', notReg.join(' '));
const noRegion = [...byC.keys()].filter((c) => reg.get(c) && reg.get(c).region === '' && reg.get(c).is_aggregate === '0'); console.log('in regions.csv without WB region:', noRegion.join(' '));
