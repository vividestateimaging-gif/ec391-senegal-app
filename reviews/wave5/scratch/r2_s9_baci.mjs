// r2 T5.1 session 3: s9 BACI parts (export mix 2019-2024, oil destinations 2024, HS2711 butane share) from clean BACI parquet.
import { readParquet } from './r2_parquet.mjs';
import { chart, regions, ROOT, close } from './r2_lib.mjs';
const reg = regions();
const p = readParquet(`${ROOT}/data/clean/trade_sen_hs6.parquet`);
const C = p.cols; const n = p.numRows;
const exp = []; for (let i = 0; i < n; i++) if (C.flow[i] === 'export') exp.push(i);
const sumBy = (filter) => { let s = 0; for (const i of exp) if (filter(i)) s += C.value_kusd[i]; return s; };
const mix = {};
for (let y = 2019; y <= 2024; y++) {
  const Y = (i) => C.year[i] === y;
  const tot = sumBy(Y);
  const g = { crude: sumBy((i) => Y(i) && C.hs4[i] === '2709'), gas: sumBy((i) => Y(i) && C.hs4[i] === '2711'), refined: sumBy((i) => Y(i) && C.hs4[i] === '2710'), otherfuel: sumBy((i) => Y(i) && C.hs2[i] === '27' && !['2709', '2710', '2711'].includes(C.hs4[i])), fish: sumBy((i) => Y(i) && C.hs2[i] === '03'), gold: sumBy((i) => Y(i) && C.hs2[i] === '71') };
  g.else = tot - Object.values(g).reduce((a, b) => a + b, 0);
  mix[y] = { tot, ...g };
  const butane = sumBy((i) => Y(i) && C.hs6[i] === '271113'), lng = sumBy((i) => Y(i) && C.hs6[i] === '271111');
  console.log(`${y}: total ${(tot / 1e6).toFixed(4)} bn; crude+gas share ${((g.crude + g.gas) / tot * 100).toFixed(2)}%; crude share ${(g.crude / tot * 100).toFixed(2)}%; HS2711 butane (271113) share of HS2711 ${(butane / g.gas * 100).toFixed(2)}%, LNG 271111 ${lng.toFixed(1)}`);
}
const c = chart('s9-export-mix');
const key = { 'Crude oil (HS 2709)': 'crude', 'Petroleum gas (HS 2711)': 'gas', 'Refined petroleum products (HS 2710)': 'refined', 'Other fuels (rest of HS 27)': 'otherfuel', 'Fish (HS 03)': 'fish', 'Gold and precious metals (HS 71)': 'gold', 'Everything else': 'else' };
let np = 0, bad = 0;
for (const s of c.data.series) s.x.forEach((x, k) => { if (!/^\d{4}$/.test(x)) return; np++; const t = mix[+x][key[s.name]] / 1e6; if (!close(t, s.y[k])) { bad++; console.log(`  BAD ${s.name} ${x}: shown ${s.y[k]} baci ${t.toFixed(5)}`); } });
console.log(`s9-export-mix BACI bars 2019-2024: ${np} points, ${bad} not matching`);
// destinations 2024
const dest = (hsTest) => { const m = new Map(); let tot = 0; for (const i of exp) { if (C.year[i] !== 2024 || !hsTest(i)) continue; const k = C.partner_iso3[i]; m.set(k, (m.get(k) || 0) + C.value_kusd[i]); tot += C.value_kusd[i]; } return { m, tot }; };
const EUR = (iso) => reg.get(iso)?.region === 'Europe & Central Asia';
for (const [label, test] of [['crude 2709', (i) => C.hs4[i] === '2709'], ['fish 03', (i) => C.hs2[i] === '03']]) {
  const { m, tot } = dest(test);
  const top = [...m.entries()].sort((a, b) => b[1] - a[1]);
  let eu = 0, ssa = 0, none = []; for (const [k, v] of m) { const r = reg.get(k); if (!r) none.push(k); if (EUR(k)) eu += v; if (r?.region === 'Sub-Saharan Africa') ssa += v; }
  console.log(`${label} 2024: total ${(tot / 1e3).toFixed(4)} m; Europe & C. Asia ${(eu / tot * 100).toFixed(2)}%; SSA ${(ssa / tot * 100).toFixed(2)}%; partners not in regions.csv: ${none.join(' ')}`);
  console.log('  top:', top.slice(0, 9).map(([k, v]) => `${k} ${(v / 1e3).toFixed(4)} (${(v / tot * 100).toFixed(2)}%)`).join('; '));
}
console.log('chart s9-oil-destinations:', JSON.stringify(chart('s9-oil-destinations').data.series.map((s) => [s.name, s.x, s.y])).slice(0, 900));
console.log('note:', chart('s9-oil-destinations').note.slice(0, 900));
