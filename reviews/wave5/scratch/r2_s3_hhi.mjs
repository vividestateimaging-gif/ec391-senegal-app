// r2 T5.1 session 3: partner HHI (exports and imports) and ranks of 208 from the BACI bilateral totals parquet.
import { readParquet } from './r2_parquet.mjs';
import { regions, chart, ROOT } from './r2_lib.mjs';
const reg = regions(); const wb = (c) => reg.get(c)?.is_aggregate === '0' && reg.get(c).region !== '';
const bt = readParquet(`${ROOT}/data/clean/trade_bilateral_totals.parquet`, ['year', 'exporter_iso3', 'importer_iso3', 'value_kusd']); const B = bt.cols;
function hhi(year, side) {
  const m = new Map();
  for (let i = 0; i < bt.numRows; i++) { if (B.year[i] !== year) continue; const own = side === 'X' ? B.exporter_iso3[i] : B.importer_iso3[i]; const par = side === 'X' ? B.importer_iso3[i] : B.exporter_iso3[i]; if (!m.has(own)) m.set(own, new Map()); const p = m.get(own); p.set(par, (p.get(par) || 0) + B.value_kusd[i]); }
  const out = new Map(); for (const [c, p] of m) { const t = [...p.values()].reduce((a, b) => a + b, 0); if (t <= 0) continue; out.set(c, [...p.values()].reduce((a, v) => a + (v / t) ** 2, 0)); }
  return out;
}
const med = (a) => { const s = [...a].sort((x, y) => x - y); const n = s.length; return n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2; };
for (const side of ['X', 'M']) for (const y of [2013, 2023, 2024]) {
  const h = hhi(y, side); const s = h.get('SEN'); let r = 1, n = 0, rs = 1, ns = 0; const vals = [];
  for (const [c, v] of h) { if (!wb(c)) continue; n++; vals.push(v); if (v < s) r++; if (reg.get(c).region === 'Sub-Saharan Africa') { ns++; if (v < s) rs++; } }
  console.log(`${side} ${y}: SEN HHI ${s.toFixed(4)}; rank (1 = least concentrated) ${r} of ${n}; SSA ${rs} of ${ns}; median ${med(vals).toFixed(4)} | peers CIV ${h.get('CIV')?.toFixed(3)} GHA ${h.get('GHA')?.toFixed(3)} MLI ${h.get('MLI')?.toFixed(3)}`);
}
for (const id of ['s3-partner-hhi-exports', 's3-partner-hhi-imports']) { const c = chart(id); console.log(id, '| rank', JSON.stringify(c.rank), '| takeaway:', c.takeaway.slice(0, 400)); }
