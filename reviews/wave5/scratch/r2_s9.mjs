// r2 T5.1 session 3: s9 checks against raw IMF DataMapper JSON, WDI JSON, and chart files.
import fs from 'fs';
import { regions, chart, ROOT, close } from './r2_lib.mjs';

const reg = regions();
const dm = (code) => JSON.parse(fs.readFileSync(`${ROOT}/data/raw/imf/datamapper/imf_datamapper_${code}.json`, 'utf8')).values[code];
const IMFMAP = { UVK: 'XKX', WBG: 'PSE' };
const wbEco = (iso) => { const r = reg.get(iso); return r && r.is_aggregate === '0' && r.region !== ''; };
function rank(code, year, higherBetter, label) {
  const v = dm(code); const vals = new Map();
  for (const [c, ys] of Object.entries(v)) { const iso = IMFMAP[c] || c; if (!wbEco(iso)) continue; const x = ys[String(year)]; if (x === undefined || x === null) continue; vals.set(iso, +x); }
  const s = vals.get('SEN');
  const better = (x) => (higherBetter ? x > s : x < s);
  let r = 1, n = 0, rs = 1, ns = 0;
  for (const [iso, x] of vals) { n++; if (better(x)) r++; if (reg.get(iso).region === 'Sub-Saharan Africa') { ns++; if (better(x)) rs++; } }
  console.log(`${label} ${year}: SEN ${s.toFixed(4)}; world ${r} of ${n}; SSA ${rs} of ${ns}`);
  return vals;
}
rank('PCPIPCH', 2025, false, 'inflation (1 = lowest)');
rank('PCPIPCH', 2024, false, 'inflation (1 = lowest)');
rank('NGDP_RPCH', 2025, true, 'real growth (1 = fastest)');
rank('NGDPXO_RPCH', 2025, true, 'non-oil growth (1 = fastest)');
rank('GGXWDG_NGDP', 2025, false, 'debt (1 = lowest)');
rank('GGXWDG_NGDP', 2023, false, 'debt (1 = lowest)');
rank('BCA_NGDPD', 2025, true, 'current account (1 = largest surplus)');
rank('BCA_NGDPD', 2023, true, 'current account (1 = largest surplus)');
{ // REER change 2022-2025, 1 = smallest rise
  const v = dm('EREER'); const ch = new Map();
  for (const [c, ys] of Object.entries(v)) { const iso = IMFMAP[c] || c; if (!wbEco(iso)) continue; const a = ys['2022'], b = ys['2025']; if (a == null || b == null) continue; ch.set(iso, (b / a - 1) * 100); }
  const s = ch.get('SEN'); let r = 1, n = 0; for (const [iso, x] of ch) { if (reg.get(iso).region !== 'Sub-Saharan Africa') continue; n++; if (x < s) r++; }
  const ne = dm('ENEER').SEN;
  console.log(`REER change 2022-2025: SEN ${s.toFixed(3)}%; SSA ${r} of ${n}; NEER change ${((ne['2025'] / ne['2022'] - 1) * 100).toFixed(3)}%; REER 2025 ${v.SEN['2025'].toFixed(2)}`);
}
const S = (code, y, c = 'SEN') => dm(code)[c]?.[String(y)];
const f = (x, d = 2) => (x === undefined || x === null ? 'NA' : (+x).toFixed(d));
console.log('IMF values: growth 2024', f(S('NGDP_RPCH', 2024)), '| non-oil 2024', f(S('NGDPXO_RPCH', 2024)), '2025', f(S('NGDPXO_RPCH', 2025)), 'avg 2015-2019', f([2015, 2016, 2017, 2018, 2019].reduce((a, y) => a + S('NGDPXO_RPCH', y), 0) / 5, 3));
console.log('debt 2019', f(S('GGXWDG_NGDP', 2019)), '2023', f(S('GGXWDG_NGDP', 2023)), '2024', f(S('GGXWDG_NGDP', 2024)), '2025', f(S('GGXWDG_NGDP', 2025)), 'rise 2019-2025', f(S('GGXWDG_NGDP', 2025) - S('GGXWDG_NGDP', 2019)), '| peers 2025 CIV', f(S('GGXWDG_NGDP', 2025, 'CIV')), 'GHA', f(S('GGXWDG_NGDP', 2025, 'GHA')), 'MLI', f(S('GGXWDG_NGDP', 2025, 'MLI')));
console.log('CA 2023', f(S('BCA_NGDPD', 2023)), '2024', f(S('BCA_NGDPD', 2024)), '2025', f(S('BCA_NGDPD', 2025)), '| BX_GDP 2023', f(S('BX_GDP', 2023)), '2025', f(S('BX_GDP', 2025)), '| TTT 2022', f(S('TTT', 2022)), '2025', f(S('TTT', 2025)), '| BFD_GDP 2023', f(S('BFD_GDP', 2023)), '2025', f(S('BFD_GDP', 2025)));
console.log('revenue ex grants 2023', f(S('GGRXG_GDP', 2023)), '2025', f(S('GGRXG_GDP', 2025)), '| net lending 2024', f(S('GGXCNL_NGDP', 2024)), '2025', f(S('GGXCNL_NGDP', 2025)));

// WDI JSON
function wdiJ(code) {
  const j = JSON.parse(fs.readFileSync(`${ROOT}/data/raw/worldbank/wdi_${code}_2000-2025.json`, 'utf8'));
  const rows = Array.isArray(j) && Array.isArray(j[1]) ? j[1] : (Array.isArray(j) ? j.flatMap((p) => (Array.isArray(p) ? p : [])) : j.data || []);
  const m = new Map();
  for (const r of rows) { if (!r || r.value === null || r.value === undefined) continue; const c = r.countryiso3code || r.country?.id; if (!m.has(c)) m.set(c, new Map()); m.get(c).set(+r.date, +r.value); }
  return m;
}
const inf = wdiJ('FP.CPI.TOTL.ZG'), cpi = wdiJ('FP.CPI.TOTL');
console.log('WDI JSON countries for inflation:', [...inf.keys()].join(' '));
const gap = (c, y) => inf.get(c).get(y) - inf.get('EMU').get(y);
console.log(`WDI inflation SEN 2025 ${f(inf.get('SEN').get(2025))} EMU ${f(inf.get('EMU').get(2025))}; gap 2024 ${f(gap('SEN', 2024))} 2025 ${f(gap('SEN', 2025))}`);
// bilateral RER vs euro area from chained inflation, 2010 = 100
const lvl = (c) => { const m = new Map([[2010, 100]]); for (let y = 2011; y <= 2025; y++) m.set(y, m.get(y - 1) * (1 + inf.get(c).get(y) / 100)); for (let y = 2009; y >= 2000; y--) { if (!inf.get(c).has(y + 1)) break; m.set(y, m.get(y + 1) / (1 + inf.get(c).get(y + 1) / 100)); } return m; };
const ps = lvl('SEN'), pe = lvl('EMU');
const rer = (y) => ps.get(y) / pe.get(y) * 100;
console.log(`bilateral RER vs EA: 2022 ${f(rer(2022))} 2023 ${f(rer(2023))} 2025 ${f(rer(2025))}; change 2023-2025 ${f((rer(2025) / rer(2023) - 1) * 100)}%`);
const rf = (y) => cpi.get('SEN').get(y) / cpi.get('FRA').get(y) * 100;
console.log(`bilateral vs France (WDI CPI 2010=100): 2022 ${f(rf(2022))} 2025 ${f(rf(2025))} change ${f((rf(2025) / rf(2022) - 1) * 100)}%`);
const man = wdiJ('NV.IND.MANF.ZS'), agr = wdiJ('NV.AGR.TOTL.ZS'), srv = wdiJ('NV.SRV.TOTL.ZS');
for (const y of [2015, 2023, 2025]) console.log(`sector shares ${y}: manuf ${f(man.get('SEN').get(y))} agri ${f(agr.get('SEN').get(y))} services ${f(srv.get('SEN').get(y))}`);

// chart comparisons
const map = {
  's9-current-account': { 'Current account (IMF WEO)': ['BCA_NGDPD', 'SEN'], 'Trade balance, goods and services (IMF Africa REO)': ['BT_GDP', 'SEN'], "Côte d'Ivoire current account (IMF WEO)": ['BCA_NGDPD', 'CIV'], 'Ghana current account (IMF WEO)': ['BCA_NGDPD', 'GHA'], 'Mali current account (IMF WEO)': ['BCA_NGDPD', 'MLI'] },
  's9-debt': { 'Senegal (IMF WEO, general government)': ['GGXWDG_NGDP', 'SEN'], "Côte d'Ivoire": ['GGXWDG_NGDP', 'CIV'], Ghana: ['GGXWDG_NGDP', 'GHA'], Mali: ['GGXWDG_NGDP', 'MLI'], 'Sub-Saharan Africa (IMF aggregate)': ['GGXWDG_NGDP', 'SSA'] },
  's9-fiscal-balance': { 'Revenue excluding grants (IMF Africa REO)': ['GGRXG_GDP', 'SEN'], 'Overall fiscal balance (IMF WEO)': ['GGXCNL_NGDP', 'SEN'] },
  's9-growth-split': { 'Real GDP growth (IMF)': ['NGDP_RPCH', 'SEN'], 'Non-oil real GDP growth (IMF)': ['NGDPXO_RPCH', 'SEN'] },
  's9-rer-under-peg': { 'Real effective exchange rate (IMF)': ['EREER', 'SEN'], 'Nominal effective exchange rate (IMF)': ['ENEER', 'SEN'] },
};
for (const [id, mm] of Object.entries(map)) {
  const c = chart(id);
  for (const s of c.data.series) {
    const m = mm[s.name]; if (!m) continue;
    let v = dm(m[0]); let row = v[m[1]];
    if (!row && m[1] === 'SSA') { const k = Object.keys(v).find((z) => /SSQ|SSA|AFR|SSF/.test(z)); row = v[k]; console.log('  SSA aggregate key used:', k, 'keys like', Object.keys(v).filter((z) => z.length > 3).slice(0, 12).join(' ')); }
    let n = 0, bad = 0;
    s.x.forEach((x, k) => { const y = s.y[k]; if (y === null || y === undefined) return; n++; const t = row ? row[String(x)] : undefined; if (!close(t, y)) { bad++; if (bad < 4) console.log(`  BAD ${id} | ${s.name} | ${x}: shown ${y}, raw ${t}`); } });
    console.log(`${id} | ${s.name}: ${n} points, ${bad} not matching`);
  }
}
{ const c = chart('s9-inflation-gap'); for (const s of c.data.series) { let n = 0, bad = 0; s.x.forEach((x, k) => { const y = s.y[k]; if (y == null) return; n++; const t = gap(s.iso3, +x); if (!close(t, y)) { bad++; if (bad < 4) console.log(`  BAD gap ${s.iso3} ${x}: shown ${y} raw ${t}`); } }); console.log(`s9-inflation-gap | ${s.name}: ${n} points, ${bad} not matching`); } }
{ const c = chart('s9-rer-under-peg'); for (const s of c.data.series) { if (!/Bilateral/.test(s.name)) continue; const fn = /France/.test(s.name) ? rf : rer; let n = 0, bad = 0; s.x.forEach((x, k) => { const y = s.y[k]; if (y == null) return; n++; const t = fn(+x); if (!close(t, y)) { bad++; if (bad < 4) console.log(`  BAD ${s.name} ${x}: shown ${y} raw ${t.toFixed(4)}`); } }); console.log(`s9-rer-under-peg | ${s.name}: ${n} points, ${bad} not matching`); } }
{ const c = chart('s9-sector-shares'); const W = { Manufacturing: man, 'Agriculture, forestry and fishing': agr, Services: srv }; for (const s of c.data.series) { let n = 0, bad = 0; s.x.forEach((x, k) => { const y = s.y[k]; if (y == null) return; n++; const t = W[s.name].get('SEN').get(+x); if (!close(t, y)) { bad++; if (bad < 4) console.log(`  BAD ${s.name} ${x}: shown ${y} raw ${t}`); } }); console.log(`s9-sector-shares | ${s.name}: ${n} points, ${bad} not matching`); } }
