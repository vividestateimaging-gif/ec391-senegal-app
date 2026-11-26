// r2 T5.1 session 3: s6 IMF DIP checks (inward/outward, official/derived) and WIR xlsx layout peek.
import { readCSV, regions, chart, readXlsx, ROOT } from './r2_lib.mjs';
import fs from 'fs';

const dip = readCSV('data/raw/imf/imf_dip_SEN_all_indicators.csv');
const reg = regions();
const peers = JSON.parse(fs.readFileSync(`${ROOT}/config/peers.json`, 'utf8'));
const waemu = new Set(peers.bloc_facts.WAEMU.members);
const ecowas2022 = new Set([...peers.bloc_facts.ECOWAS.members, 'BFA', 'MLI', 'NER']);

function view(dv, ind, year) {
  const rows = dip.filter((r) => r.COUNTRY === 'SEN' && r.DV_TYPE === dv && r.INDICATOR === ind && r.TIME_PERIOD === String(year));
  const tot = rows.find((r) => r.COUNTERPART_COUNTRY === 'G001');
  const isos = rows.filter((r) => /^[A-Z]{3}$/.test(r.COUNTERPART_COUNTRY));
  const conf = isos.filter((r) => r.STATUS === 'C').map((r) => r.COUNTERPART_COUNTRY);
  const vals = isos.filter((r) => r.OBS_VALUE !== '').map((r) => [r.COUNTERPART_COUNTRY, r.OBS_VALUE / 1e6]).sort((a, b) => b[1] - a[1]);
  const other = rows.filter((r) => !/^[A-Z]{3}$/.test(r.COUNTERPART_COUNTRY) && r.OBS_VALUE !== '').map((r) => [r.COUNTERPART_COUNTRY, (r.OBS_VALUE / 1e6).toFixed(1)]);
  return { total: tot ? tot.OBS_VALUE / 1e6 : null, totStatus: tot ? tot.STATUS : null, vals, conf, other };
}

for (const [dv, ind, y] of [['O', 'INWD_D_NETLA_FALL_ALL', 2022], ['SCC', 'INWD_D_NETLA_FALL_ALL', 2024], ['O', 'OTWD_D_NETAL_FALL_ALL', 2022], ['SCC', 'OTWD_D_NETAL_FALL_ALL', 2024], ['SCC', 'OTWD_D_NETAL_FALL_ALL', 2022]]) {
  const v = view(dv, ind, y);
  console.log(`\n== ${dv} ${ind} ${y}: total ${v.total && v.total.toFixed(1)} [${v.totStatus}]`);
  console.log('top 12:', v.vals.slice(0, 12).map(([c, x]) => `${c}=${x.toFixed(4)}`).join(' '));
  console.log('confidential:', v.conf.join(' '));
  console.log('non-ISO codes:', v.other.map((x) => x.join('=')).join(' '));
  if (ind.startsWith('OTWD') && dv === 'O') {
    let ssa = 0, bloc = 0, alloc = 0;
    for (const [c, x] of v.vals) {
      alloc += x;
      const r = reg.get(c);
      if (r && r.region === 'Sub-Saharan Africa') ssa += x;
      if (waemu.has(c) || ecowas2022.has(c)) bloc += x;
    }
    console.log(`SSA ${ssa.toFixed(1)} = ${(ssa / v.total * 100).toFixed(2)}% of total, ${(ssa / alloc * 100).toFixed(2)}% of allocated; WAEMU/ECOWAS ${bloc.toFixed(1)} = ${(bloc / v.total * 100).toFixed(2)}% of total (${(bloc / alloc * 100).toFixed(2)}% of allocated); allocated sum ${alloc.toFixed(1)}`);
  }
}

// chart bars vs raw, outward destinations
const name2iso = { 'Burkina Faso': 'BFA', Seychelles: 'SYC', 'Cabo Verde': 'CPV', "Côte d'Ivoire": 'CIV', Mali: 'MLI', Guinea: 'GIN', Ghana: 'GHA', Mauritania: 'MRT', France: 'FRA', Niger: 'NER', Portugal: 'PRT', Zambia: 'ZMB', Mauritius: 'MUS', 'Not specified, incl. confidential': 'TX983' };
const c = chart('s6-outward-destinations');
const srcs = [['O', 2022], ['SCC', 2024]];
c.data.series.forEach((s, k) => {
  const [dv, y] = srcs[k];
  const rows = dip.filter((r) => r.COUNTRY === 'SEN' && r.DV_TYPE === dv && r.INDICATOR === 'OTWD_D_NETAL_FALL_ALL' && r.TIME_PERIOD === String(y));
  let bad = 0, n = 0;
  s.x.forEach((nm, j) => {
    const iso = name2iso[nm]; const r = rows.find((z) => z.COUNTERPART_COUNTRY === iso);
    const shown = s.y[j];
    const truth = r && r.OBS_VALUE !== '' ? r.OBS_VALUE / 1e6 : null;
    n++;
    const ok = shown === null ? truth === null : truth !== null && Math.abs(truth - shown) < 0.00051;
    if (!ok) { bad++; console.log(`BAD outward ${dv} ${y} ${nm}: shown ${shown}, raw ${truth} [${r ? r.STATUS : 'no row'}]`); }
  });
  console.log(`s6-outward-destinations ${s.name}: ${n} bars, ${bad} not matching`);
});

// WIR xlsx layouts
for (const t of ['05', '06', '07', '08', '13', '14', '16', '17']) {
  const wb = readXlsx(`data/raw/unctad_wir/wir26_tab${t}.xlsx`);
  for (const [nm, rows] of Object.entries(wb)) {
    console.log(`\n-- tab${t} sheet "${nm}": ${rows.length} rows`);
    for (let k = 0; k < Math.min(rows.length, 8); k++) if (rows[k]) console.log(k, JSON.stringify(rows[k]).slice(0, 300));
    const sen = rows.findIndex((r) => r && r.some((x) => /^\s*Senegal\s*$/.test(x || '')));
    if (sen >= 0) console.log('Senegal row', sen, JSON.stringify(rows[sen]));
  }
}
