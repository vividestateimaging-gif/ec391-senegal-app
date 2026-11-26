// r2 T5.1 session 3: s6 greenfield / M&A peers and greenfield % of GDP ranks from WIR 2026 xlsx + WDI raw.
import { readCSV, regions, chart, readXlsx, wdi } from './r2_lib.mjs';

const reg = regions();
const gdp = wdi('NY.GDP.MKTP.CD');
const pop = wdi('SP.POP.TOTL');
// UNCTAD economy name -> ISO3 from the clean UNCTADstat file (lookup only; the values come from the WIR xlsx)
const name2iso = new Map();
for (const r of readCSV('data/clean/fdi_flows_stocks.csv')) if (r.iso3 && r.row_type === 'economy') name2iso.set(r.economy.trim(), r.iso3);
const extra = { Netherlands: 'NLD', Andorra: 'AND', Liechtenstein: 'LIE', Monaco: 'MCO', Greenland: 'GRL', 'United States': 'USA', 'Congo, Democratic Republic of': 'COD', 'São Tomé and Principe': 'STP', "Côte d'Ivoire": 'CIV', 'Hong Kong, China': 'HKG', 'Democratic People’s Republic of Korea': 'PRK', 'Macao, China': 'MAC', 'Taiwan Province of China': 'TWN', "Lao People's Democratic Republic": 'LAO', 'Iran, Islamic Republic of': 'IRN', 'Türkiye': 'TUR', 'Bolivia, Plurinational State of': 'BOL', 'Venezuela, Bolivarian Republic of': 'VEN', 'Bahamas (the)': 'BHS', 'Micronesia, Federated States of': 'FSM' };
for (const [k, v] of Object.entries(extra)) name2iso.set(k, v);
const FC = new Set('AIA ATG ABW BHS BRB VGB CYM CUW DMA GRD MSR KNA LCA VCT SXM TCA NLD LUX HKG SGP MUS CYP CHE IRL'.split(' '));

function table(t) {
  const rows = Object.values(readXlsx(`data/raw/unctad_wir/wir26_tab${t}.xlsx`))[0];
  const head = rows[2];
  const out = new Map(); const unmatched = [];
  for (const r of rows.slice(3)) {
    if (!r || !r[0]) continue;
    const nm = r[0].trim();
    const iso = name2iso.get(nm);
    const m = new Map();
    head.forEach((h, k) => { if (/^\d{4}$/.test(h) && r[k] !== '' && r[k] !== undefined && !isNaN(+r[k])) m.set(+h, +r[k]); });
    if (iso) out.set(iso, m); else unmatched.push(nm);
  }
  return { out, unmatched };
}
const gfv = table('14'), gfn = table('17'), mav = table('05'), man = table('07');
console.log('tab14 names not mapped to ISO3 (aggregates expected):', gfv.unmatched.length, gfv.unmatched.join(' | ').slice(0, 1500));

const sum = (m, y0, y1) => { let s = 0, c = 0; for (let y = y0; y <= y1; y++) if (m && m.has(y)) { s += m.get(y); c++; } return [s, c]; };
for (const iso of ['SEN', 'CIV', 'GHA', 'MLI']) {
  const [v] = sum(gfv.out.get(iso), 2016, 2025), [n] = sum(gfn.out.get(iso), 2016, 2025);
  const [mv] = sum(mav.out.get(iso), 2016, 2025), [mn] = sum(man.out.get(iso), 2016, 2025);
  let sg = 0, gy = 0, ratios = [];
  for (let y = 2016; y <= 2025; y++) { const g = gdp.get(iso)?.get(y); if (g) { sg += g; gy++; ratios.push((gfv.out.get(iso)?.get(y) || 0) * 1e8 / g); } }
  const avg = ratios.reduce((a, b) => a + b, 0) / ratios.length;
  console.log(`${iso}: greenfield 2016-2025 value ${v.toFixed(1)} m, projects ${n}, net M&A value ${mv.toFixed(1)} m, deals ${mn}; value/sum GDP ${(v * 1e8 / sg).toFixed(3)}% (GDP years ${gy}); mean of yearly ratios ${avg.toFixed(3)}%`);
}

{
  let n = 0, pv = 0, pn = 0, mv = 0, mn = 0;
  for (const [iso, r] of reg) {
    if (r.region !== 'Sub-Saharan Africa' || r.is_aggregate !== '0') continue;
    n++;
    pv += sum(gfv.out.get(iso), 2016, 2025)[0]; pn += sum(gfn.out.get(iso), 2016, 2025)[0];
    mv += sum(mav.out.get(iso), 2016, 2025)[0]; mn += sum(man.out.get(iso), 2016, 2025)[0];
    if (!gfv.out.has(iso)) console.log('SSA economy without WIR greenfield row:', iso);
  }
  console.log(`SSA (${n} economies): projects ${pn}, value ${pv.toFixed(1)}, net deals ${mn}, net M&A value ${mv.toFixed(1)}, projects per deal ${(pn / mn).toFixed(2)}`);
}
// ranks: greenfield value % GDP over 2016-2025, two definitions
for (const def of ['sum/sum', 'mean of yearly']) {
  for (const needAll of [true, false]) {
    const vals = new Map();
    for (const [iso, m] of gfv.out) {
      const r = reg.get(iso); if (!r || r.is_aggregate !== '0') continue;
      const g = gdp.get(iso); if (!g) continue;
      let sv = 0, sg = 0, c = 0, rs = 0;
      for (let y = 2016; y <= 2025; y++) { if (g.has(y) && m.has(y)) { sv += m.get(y); sg += g.get(y); rs += m.get(y) * 1e8 / g.get(y); c++; } }
      if (c === 0 || (needAll && c < 10)) continue;
      vals.set(iso, def === 'sum/sum' ? sv * 1e8 / sg : rs / c);
    }
    const sen = vals.get('SEN');
    const ok = (iso) => !FC.has(iso) && (pop.get(iso)?.get(2025) ?? 0) >= 1e6;
    const ok24 = (iso) => !FC.has(iso) && (pop.get(iso)?.get(2024) ?? 0) >= 1e6;
    const rank = (filter) => { let r = 1, n = 0; for (const [iso, x] of vals) if (filter(iso)) { n++; if (x > sen) r++; } return `${r} of ${n}`; };
    const ssa = (iso) => reg.get(iso).region === 'Sub-Saharan Africa';
    console.log(`[${def}, all 10 years required=${needAll}] SEN ${sen?.toFixed(3)}: rule(pop2025) ${rank(ok)}, SSA rule ${rank((i) => ok(i) && ssa(i))}; rule(pop2024) ${rank(ok24)}, SSA ${rank((i) => ok24(i) && ssa(i))}; all ${rank(() => true)}, SSA all ${rank(ssa)}`);
  }
}

// peers table chart
const c = chart('s6-greenfield-ma-peers');
console.log('\ns6-greenfield-ma-peers:', JSON.stringify(c.data).slice(0, 1500));
const c2 = chart('s6-greenfield-ma');
console.log('\ns6-greenfield-ma:', JSON.stringify(c2.data).slice(0, 2500));
console.log('note:', c2.note);
