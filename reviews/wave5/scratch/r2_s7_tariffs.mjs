// r2 T5.1 session 3: s7 tariff ranks, ties and medians from the WTO World Tariff Profiles 2026 summary xlsx (raw zips).
import fs from 'fs';
import { unzip, readXlsx, readCSV, regions, chart, ROOT } from './r2_lib.mjs';

const reg = regions();
const m2i = new Map();
for (const r of readCSV('data/clean/fdi_flows_stocks.csv')) if (r.iso3 && r.row_type === 'economy') m2i.set(r.unctad_code, r.iso3);
const extra = { '490': 'TWN', '158': 'TWN', '918': 'EU', '344': 'HKG', '446': 'MAC', '251': 'FRA', '757': 'CHE', '842': 'USA', '528': 'NLD', '699': 'IND', '579': 'NOR' };
for (const [k, v] of Object.entries(extra)) if (!m2i.has(k)) m2i.set(k, v);

function sheet(zip, name) {
  const files = unzip(fs.readFileSync(`${ROOT}/data/raw/wto_tariff_profiles/${zip}`));
  return Object.values(readXlsx(files.get(name)))[0];
}
const num = (x) => { const s = (x || '').trim(); return s === '' || isNaN(+s) ? null : +s; };
function load(zip, name) {
  const rows = sheet(zip, name);
  const out = [];
  for (const r of rows.slice(6)) {
    if (!r || !/^\d{3}$/.test((r[0] || '').trim())) continue;
    const code = r[0].trim();
    out.push({ code, name: r[1].trim(), iso: m2i.get(code) || null, r });
  }
  return out;
}
const all = load('TariffProfilesSummary_E.zip', 'Summ_all_EN_WTP26.xlsx');
const ag = load('TariffProfilesSummary_E.zip', 'Summ_ag_EN_WTP26.xlsx');
const nonag = load('TariffProfilesSummary_E.zip', 'Summ_nonag_EN_WTP26.xlsx');
const trade = load('TradeSummary_E.zip', 'Summ_Trade_EN_WTP26.xlsx');
console.log('economy rows: all', all.length, 'ag', ag.length, 'nonag', nonag.length, 'trade', trade.length);
const unm = all.filter((e) => !e.iso).map((e) => e.code + ' ' + e.name);
console.log('unmapped codes:', unm.join('; '));
const euMembers = new Set('AUT BEL BGR HRV CYP CZE DNK EST FIN FRA DEU GRC HUN IRL ITA LVA LTU LUX MLT NLD POL PRT ROU SVK SVN ESP SWE'.split(' '));
console.log('EU member states present as separate rows:', all.filter((e) => euMembers.has(e.iso)).map((e) => e.iso).join(' ') || 'none');

const isSSA = (iso) => reg.get(iso)?.region === 'Sub-Saharan Africa' && reg.get(iso)?.is_aggregate === '0';
const median = (a) => { const s = [...a].sort((x, y) => x - y); const n = s.length; return n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2; };
function rk(list, col, lowBest, label, yearCol = null) {
  const vals = list.map((e) => ({ iso: e.iso, code: e.code, name: e.name, v: num(e.r[col]), y: yearCol === null ? null : (e.r[yearCol] || '').trim() })).filter((x) => x.v !== null);
  const sen = vals.find((x) => x.iso === 'SEN');
  const better = (x) => (lowBest ? x.v < sen.v : x.v > sen.v);
  const ssa = vals.filter((x) => isSSA(x.iso));
  const tieW = vals.filter((x) => x.v === sen.v).length, tieS = ssa.filter((x) => x.v === sen.v).length;
  console.log(`${label}: SEN ${sen.v} (${sen.y}); world ${1 + vals.filter(better).length} of ${vals.length} (tie ${tieW}), median ${median(vals.map((x) => x.v)).toFixed(2)}; SSA ${1 + ssa.filter(better).length} of ${ssa.length} (tie ${tieS}), median ${median(ssa.map((x) => x.v)).toFixed(2)}`);
  return { vals, ssa };
}
const r1 = rk(all, 5, true, 'MFN simple avg, all (1 = lowest)', 2);
rk(ag, 5, true, 'MFN simple avg, ag (1 = lowest)', 2);
rk(nonag, 5, true, 'MFN simple avg, non-ag (1 = lowest)', 2);
rk(all, 11, true, 'share > 15% applied (1 = fewest)', 2);
rk(all, 3, false, 'binding coverage (1 = most)');
rk(trade, 6, true, 'trade-weighted MFN all (1 = lowest)', 2);
console.log('tie group at 12.0:', r1.vals.filter((x) => x.v === 12).map((x) => x.iso || x.name).join(' '));
const ssaMissing = [...reg.values()].filter((r) => r.region === 'Sub-Saharan Africa' && r.is_aggregate === '0' && !r1.ssa.find((x) => x.iso === r.iso3)).map((r) => r.iso3);
console.log('SSA without applied average:', ssaMissing.length, ssaMissing.join(' '));
// peers and bloc table
const W = ['SEN', 'CIV', 'GHA', 'MLI', 'BEN', 'BFA', 'CPV', 'GMB', 'GIN', 'GNB', 'LBR', 'NER', 'NGA', 'SLE', 'TGO'];
for (const iso of W) {
  const a = all.find((e) => e.iso === iso), t = trade.find((e) => e.iso === iso);
  console.log(`${iso}: year ${a && a.r[2]}, binding ${a && a.r[3]?.trim()}, applied ${a && a.r[5]?.trim()}, peaks ${a && a.r[11]?.trim()}, max ${a && a.r[16]?.trim()}; trade year ${t && t.r[2]}, weighted ${t && t.r[6]}, tariff faced all/ag/nonag ${t && [t.r[18], t.r[19], t.r[20]].join('/')}`);
}
// chart dump
for (const id of ['s7-tariff-ranks', 's7-tariff-peers', 's7-bound-applied', 's7-bloc-members']) {
  const c = chart(id);
  console.log(`\n${id}:`, JSON.stringify(c.data).slice(0, 3000));
}
