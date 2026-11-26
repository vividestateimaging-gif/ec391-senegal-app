// r2 T5.1 session 3: DESTA depth flags for Senegal's base treaties (raw DESTA v2.3 CSVs) + WTO RTA export dates.
import { readCSV, readXlsx } from './r2_lib.mjs';

const list = readCSV('data/raw/desta/desta_list_of_treaties_02_03.csv');
const idx = readCSV('data/raw/desta/desta_indices_version_02_03.csv');
const ver = readCSV('data/raw/desta/desta_version_02_03.csv');
const cols = Object.keys(list[0]).filter((k) => /^c\d+$/.test(k));
const sen = list.filter((r) => cols.some((c) => r[c] === 'Senegal'));
console.log('DESTA treaties listing Senegal:', sen.length, '; base treaties (entry_type base_treaty):', sen.filter((r) => r.entry_type === 'base_treaty').length);
for (const r of sen) {
  const members = cols.map((c) => r[c]).filter((x) => x);
  const ix = idx.find((x) => x.number === r.number);
  console.log(`#${r.number} base ${r.base_treaty} | ${r.name} | ${r.entry_type} | year ${r.year} eif ${r.entryforceyear} | members ${members.length} | depth ${ix ? ix.depth_index : 'NA'} flags fta ${ix?.full_fta} std ${ix?.standards} inv ${ix?.investments} ser ${ix?.services} proc ${ix?.procurement} comp ${ix?.competition} ipr ${ix?.iprs}`);
}
// AfCFTA: compute depth with DESTA's rule from the version coding if no index row
const af = list.filter((r) => /African Continental/i.test(r.name));
for (const r of af) {
  const ix = idx.find((x) => x.number === r.number);
  console.log('AfCFTA rows:', r.number, r.name, r.entry_type, 'index row:', ix ? JSON.stringify(ix) : 'none');
  const v = ver.find((x) => x.number === r.number);
  if (v) {
    const keys = Object.keys(v).filter((k) => v[k] !== '' && v[k] !== '0' && !/^(number|base_treaty|name|entry_type|consolidated|year|entryforceyear|language|typememb|regioncon|wto_listed|wto_name)$/.test(k));
    console.log('  AfCFTA nonzero version codes (first 80):', keys.slice(0, 80).map((k) => `${k}=${v[k]}`).join(' '));
  }
}
// WTO RTA export: dates for WAEMU, ECOWAS, AfCFTA, EPA
const wb = readXlsx('data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx');
for (const [sh, rows] of Object.entries(wb)) {
  const head = rows.find((r) => r && r.some((x) => /RTA Name/i.test(x || '')));
  const hi = rows.indexOf(head);
  console.log(`\nWTO RTA sheet ${sh}: header row ${hi}:`, JSON.stringify(head).slice(0, 600));
  for (const r of rows.slice(hi + 1)) if (r && r.some((x) => /WAEMU|ECOWAS|African Continental|West Africa|Economic Community of West/i.test(x || ''))) console.log(JSON.stringify(r).slice(0, 700));
}
