// r2 T5.1 session 3: which BACI importers drop out of the gravity sample, and their share of Senegal's exports 2003-2024.
import { readParquet } from './r2_parquet.mjs';
import { regions, wdi, ROOT } from './r2_lib.mjs';
const reg = regions(); const gdp = wdi('NY.GDP.MKTP.CD');
const bt = readParquet(`${ROOT}/data/clean/trade_bilateral_totals.parquet`, ['year', 'exporter_iso3', 'importer_iso3', 'importer_name', 'value_kusd']);
const B = bt.cols; const imp = new Map(); const sen = new Map(); let tot = 0;
for (let i = 0; i < bt.numRows; i++) { const y = B.year[i]; if (y < 2003 || y > 2024) continue; imp.set(B.importer_iso3[i], B.importer_name[i]); if (B.exporter_iso3[i] === 'SEN' && B.importer_iso3[i] !== 'SEN') { sen.set(`${B.importer_iso3[i]}|${y}`, (sen.get(`${B.importer_iso3[i]}|${y}`) || 0) + B.value_kusd[i]); tot += B.value_kusd[i]; } }
const noCoord = [...imp.keys()].filter((p) => { const r = reg.get(p); return !r || r.capital_lat === '' || r.capital_lon === ''; }).filter((p) => p !== 'SEN');
const shareOf = (pred) => { let s = 0; for (const [k, v] of sen) { const [p, y] = k.split('|'); if (pred(p, +y)) s += v; } return s / tot * 100; };
console.log(`importers without coordinates: ${noCoord.length} (${noCoord.join(' ')}); their share of SEN exports ${shareOf((p) => noCoord.includes(p)).toFixed(3)}%`);
const notInRegions = noCoord.filter((p) => !reg.get(p)); console.log(`of which not in regions.csv at all: ${notInRegions.length}; in regions.csv with blank coords: ${noCoord.length - notInRegions.length} (${noCoord.filter((p) => reg.get(p)).join(' ')})`);
const noCoordSen = noCoord.filter((p) => [...sen.keys()].some((k) => k.startsWith(p + '|')));
console.log(`... of which Senegal exported to: ${noCoordSen.length}`);
{ // exports + imports with partners lacking coordinates
  const t = new Map(); let tt = 0;
  for (let i = 0; i < bt.numRows; i++) { const y = B.year[i]; if (y < 2003 || y > 2024) continue; let p = null; if (B.exporter_iso3[i] === 'SEN') p = B.importer_iso3[i]; else if (B.importer_iso3[i] === 'SEN') p = B.exporter_iso3[i]; if (!p || p === 'SEN') continue; t.set(p, (t.get(p) || 0) + B.value_kusd[i]); tt += B.value_kusd[i]; }
  const nc = [...t.keys()].filter((p) => { const r = reg.get(p); return !r || r.capital_lat === '' || r.capital_lon === ''; });
  console.log(`partners in SEN exports or imports without coordinates: ${nc.length} (${nc.join(' ')}); share of SEN trade (X+M) ${(nc.reduce((a, p) => a + t.get(p), 0) / tt * 100).toFixed(3)}%`);
  for (const y0 of [2003]) { const ncx = nc.filter((p) => [...sen.keys()].some((k) => k.startsWith(p + '|'))); console.log(`  ... with positive SEN exports at some point: ${ncx.length}`); }
}
const per = new Map(); for (const [k, v] of sen) { const [p, y] = k.split('|'); const r = reg.get(p); const c = r && r.capital_lat !== '' && r.capital_lon !== ''; const g = gdp.get(p)?.get(+y); if (!c || !g) per.set(p, (per.get(p) || 0) + v); }
console.log('largest dropped (share of SEN exports 2003-2024):', [...per.entries()].sort((a, b) => b[1] - a[1]).slice(0, 6).map(([p, v]) => `${p} ${imp.get(p)} ${(v / tot * 100).toFixed(3)}%`).join('; '));
