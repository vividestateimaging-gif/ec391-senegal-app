// r2 T5.1 session 3: s9 ANSD monthly charts vs data/clean/ansd_bmsce_monthly.csv, plus the text numbers.
import { readCSV, chart, close } from './r2_lib.mjs';
const rows = readCSV('data/clean/ansd_bmsce_monthly.csv');
const series = [...new Set(rows.map((r) => r.series))];
console.log('series:', series.join(' '));
const key = (r) => `${r.period}|${r.series}|${r.measure}`;
const dup = {}; for (const r of rows) dup[key(r)] = (dup[key(r)] || 0) + 1;
console.log('duplicate period-series-measure keys:', Object.values(dup).filter((n) => n > 1).length);
const V = new Map(); for (const r of rows) V.set(key(r), r);
const val = (p, s, m) => { const r = V.get(`${p}|${s}|${m}`); return r ? +r.value_std : null; };
const measures = [...new Set(rows.map((r) => r.measure))]; console.log('measures:', measures.join(' '), '| units:', [...new Set(rows.map((r) => r.unit_std))].join(' '));
const months = (y0, m0, y1, m1) => { const o = []; for (let y = y0; y <= y1; y++) for (let m = (y === y0 ? m0 : 1); m <= (y === y1 ? m1 : 12); m++) o.push(`${y}-${String(m).padStart(2, '0')}`); return o; };
const sum = (ps, s, m) => ps.reduce((a, p) => a + (val(p, s, m) || 0), 0);
const crude = series.find((s) => /crude/.test(s) && /export/.test(s)), lng = series.find((s) => /lng|natural_gas/i.test(s) && /export/.test(s));
const tot = series.find((s) => /total/.test(s) && /export/.test(s)), crim = series.find((s) => /crude/.test(s) && /import/.test(s));
console.log('using', crude, lng, tot, crim);
const vm = measures.find((m) => /value/.test(m)), wm = measures.find((m) => /weight|tonne/.test(m));
console.log(`Sep 2024 crude value ${val('2024-09', crude, vm)} tonnes ${val('2024-09', crude, wm)}; share of total ${(val('2024-09', crude, vm) / val('2024-09', tot, vm) * 100).toFixed(2)}%`);
for (const p of months(2023, 1, 2024, 12)) { const c = val(p, crude, vm), t = val(p, tot, vm); if (c && t && c / t > 0.1) { console.log('first month crude > 10% of exports:', p, (c / t * 100).toFixed(1)); break; } }
const l25 = months(2025, 1, 2025, 12).map((p) => [p, val(p, lng, vm), val(p, lng, wm)]).filter((x) => x[1]); console.log('first LNG month:', JSON.stringify(l25[0]));
const c25 = months(2025, 1, 2025, 12).map((p) => val(p, crude, vm)); console.log(`2025 monthly crude value range ${Math.min(...c25)} to ${Math.max(...c25)}`);
const share = (ps) => (sum(ps, crude, vm) + sum(ps, lng, vm)) / sum(ps, tot, vm) * 100;
console.log(`crude+LNG share of exports 2025 ${share(months(2025, 1, 2025, 12)).toFixed(2)}%, Jan-Sep 2026 ${share(months(2026, 1, 2026, 9)).toFixed(2)}%`);
const t25 = sum(months(2025, 1, 2025, 12), crude, wm), t26 = sum(months(2026, 1, 2026, 9), crude, wm), t25s = sum(months(2025, 1, 2025, 9), crude, wm);
console.log(`crude tonnes 2025 ${t25.toFixed(0)}; Jan-Sep 2026 ${t26.toFixed(0)}; Jan-Sep 2025 ${t25s.toFixed(0)}; change ${((t26 / t25s - 1) * 100).toFixed(2)}%`);
console.log(`refinery crude imports 2025 tonnes ${sum(months(2025, 1, 2025, 12), crim, wm).toFixed(0)}`);
console.log(`pre-oil crude value Jun-Dec 2023 ${sum(months(2023, 6, 2023, 12), crude, vm).toFixed(2)}; Jan-May 2024 ${sum(months(2024, 1, 2024, 5), crude, vm).toFixed(2)}`);
console.log('Sep 2024 row source:', JSON.stringify(['bulletin_file', 'pdf_page', 'table', 'value', 'unit'].map((k) => V.get(`2024-09|${crude}|${vm}`)[k])));
console.log('May 2025 LNG row source:', JSON.stringify(['bulletin_file', 'pdf_page', 'table', 'value', 'unit'].map((k) => V.get(`2025-05|${lng}|${vm}`)[k])), JSON.stringify(['bulletin_file', 'pdf_page', 'value', 'unit'].map((k) => V.get(`2025-05|${lng}|${wm}`)[k])));
// chart vs clean
const other = series.find((s) => /other|petroleum_products|refined/i.test(s) && /export/.test(s));
const cmap = { 's9-monthly-ramp': { 'Crude oil': [crude, vm], 'Liquefied natural gas': [lng, vm], 'Other petroleum products': [other, vm] }, 's9-monthly-tonnes': { 'Crude oil exports': [crude, wm], 'LNG exports': [lng, wm], 'Crude oil imports (refinery)': [crim, wm] } };
for (const [id, mm] of Object.entries(cmap)) {
  const c = chart(id); console.log(id, 'units:', c.units);
  for (const s of c.data.series) {
    const [se, me] = mm[s.name] || []; let n = 0, bad = 0, scale = null;
    s.x.forEach((p, k) => { const y = s.y[k]; if (y == null) return; n++; let t = val(p, se, me); if (t === null) t = 0; if (scale === null && t && y) scale = y / t; const tt = t * (scale && Math.abs(scale - 1) > 0.01 ? Math.round(scale * 1e6) / 1e6 : 1); if (!close(tt, y)) { bad++; if (bad < 4) console.log(`  BAD ${s.name} ${p}: shown ${y} clean ${t}`); } });
    console.log(`${id} | ${s.name} (${se}/${me}, scale ${scale && scale.toFixed(6)}): ${n} points, ${bad} not matching`);
  }
}
