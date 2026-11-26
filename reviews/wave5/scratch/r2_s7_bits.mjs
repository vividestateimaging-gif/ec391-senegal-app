// r2 T5.1 session 3: s7 BIT counts, timing and FDI-source coverage from the UNCTAD IIA Navigator raw CSVs + IMF DIP raw.
import { readCSV, regions, chart } from './r2_lib.mjs';

const reg = regions();
const bits = readCSV('data/raw/unctad_iia/senegal_iia_navigator_bits.csv');
const tips = readCSV('data/raw/unctad_iia/tips/senegal_iia_navigator_tips.csv');
const iso = { 'United Arab Emirates': 'ARE', Canada: 'CAN', Türkiye: 'TUR', Turkey: 'TUR', Spain: 'ESP', 'South Africa': 'ZAF', France: 'FRA', Argentina: 'ARG', India: 'IND', Mauritius: 'MUS', Qatar: 'QAT', Italy: 'ITA', Malaysia: 'MYS', 'Taiwan Province of China': 'TWN', 'United States of America': 'USA', 'Korea, Republic of': 'KOR', Tunisia: 'TUN', Romania: 'ROU', 'United Kingdom': 'GBR', Netherlands: 'NLD', 'Netherlands (Kingdom of the)': 'NLD', Sweden: 'SWE', Germany: 'DEU', Switzerland: 'CHE', 'Syrian Arab Republic': 'SYR', Egypt: 'EGY', Morocco: 'MAR', Mali: 'MLI', Kuwait: 'KWT', Portugal: 'PRT', 'United Kingdom of Great Britain and Northern Ireland': 'GBR' };
const d = (s) => { if (!s) return null; const [dd, mm, yy] = s.split('/').map(Number); return new Date(Date.UTC(yy, mm - 1, dd)); };
console.log('BIT rows', bits.length, 'statuses:', JSON.stringify(bits.reduce((a, r) => ((a[r.Status] = (a[r.Status] || 0) + 1), a), {})));
const partners = new Set(bits.map((r) => r.Parties));
console.log('distinct partners', partners.size);
const unm = [...partners].filter((p) => !iso[p]); if (unm.length) console.log('UNMAPPED partners:', unm.join('; '));
const inForce = bits.filter((r) => r.Status === 'In force');
const order = [...inForce].sort((a, b) => d(a['Date of entry into force']) - d(b['Date of entry into force']));
console.log('in force, in entry order:', order.map((r) => `${r.Parties} (${r['Date of entry into force'].slice(-4)})`).join(', '));
console.log('signed not in force:', bits.filter((r) => r.Status !== 'In force').map((r) => `${r.Parties} [${r.Status}] ${r['Date of signature']}`).join('; '));
const eca = inForce.filter((r) => reg.get(iso[r.Parties])?.region === 'Europe & Central Asia');
console.log('in force with ECA partners:', eca.length, eca.map((r) => r.Parties).join(', '));
console.log('regions of in-force partners:', JSON.stringify(inForce.reduce((a, r) => { const g = reg.get(iso[r.Parties])?.region || 'none (' + r.Parties + ')'; a[g] = (a[g] || 0) + 1; return a; }, {})));
const sy = (r) => d(r['Date of signature']).getUTCFullYear();
console.log('in force, signed 1997 or earlier:', inForce.filter((r) => sy(r) <= 1997).length);
const dec = {}; for (const r of bits) { const k = Math.floor(sy(r) / 10) * 10; dec[k] = (dec[k] || 0) + 1; } console.log('signed by decade (all 29):', JSON.stringify(dec));
console.log('latest signature:', bits.map((r) => r['Date of signature']).sort((a, b) => d(b) - d(a))[0], '; latest entry into force:', order[order.length - 1].Parties, order[order.length - 1]['Date of entry into force']);
const lags = inForce.map((r) => (d(r['Date of entry into force']) - d(r['Date of signature'])) / (365.25 * 864e5)).sort((a, b) => a - b);
const med = lags.length % 2 ? lags[(lags.length - 1) / 2] : (lags[lags.length / 2 - 1] + lags[lags.length / 2]) / 2;
console.log('median signature-to-force lag (years):', med.toFixed(3), '(n', lags.length + ')');
console.log('entries into force after 2016:', inForce.filter((r) => d(r['Date of entry into force']).getUTCFullYear() > 2016).length);
console.log('\nTIPs rows', tips.length, 'statuses:', JSON.stringify(tips.reduce((a, r) => ((a[r.Status] = (a[r.Status] || 0) + 1), a), {})));
for (const r of tips) console.log('  TIP:', r['Short title'], '|', r.Status, '|', r['Date of signature'], '|', r['Date of entry into force']);
const afcfta = inForce.filter((r) => ['MUS', 'ZAF', 'TUN', 'EGY', 'MAR', 'MLI'].includes(iso[r.Parties]));
console.log('BITs in force with African partners:', afcfta.map((r) => r.Parties).join(', '));

// FDI source coverage (IMF DIP, Senegal official 2022)
const dip = readCSV('data/raw/imf/imf_dip_SEN_all_indicators.csv').filter((r) => r.COUNTRY === 'SEN' && r.DV_TYPE === 'O' && r.INDICATOR === 'INWD_D_NETLA_FALL_ALL' && r.TIME_PERIOD === '2022');
const tot = +dip.find((r) => r.COUNTERPART_COUNTRY === 'G001').OBS_VALUE;
const top = dip.filter((r) => /^[A-Z]{3}$/.test(r.COUNTERPART_COUNTRY) && r.OBS_VALUE !== '').map((r) => [r.COUNTERPART_COUNTRY, +r.OBS_VALUE]).sort((a, b) => b[1] - a[1]).slice(0, 10);
const bitIso = new Set(inForce.map((r) => iso[r.Parties]));
let cov = 0, n = 0;
for (const [c, v] of top) { const has = bitIso.has(c); if (has) { cov += v; n++; } console.log(`  ${c} ${(v / 1e6).toFixed(1)} m (${(v / tot * 100).toFixed(2)}%) BIT in force: ${has}`); }
console.log(`top 10 with BIT in force: ${n}, holding ${(cov / tot * 100).toFixed(2)}% of the stock`);
for (const id of ['s7-bits-fdi-sources', 's7-bits-timeline', 's7-investment-provisions']) console.log(`\n${id}:`, JSON.stringify(chart(id).data).slice(0, 2500));
