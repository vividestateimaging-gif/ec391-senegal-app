// r2 T5.1 session 3: DESTA depth rule inputs for AfCFTA vs WAEMU / ECOWAS (raw desta_version_02_03.csv + indices).
import { readCSV } from './r2_lib.mjs';
const ver = readCSV('data/raw/desta/desta_version_02_03.csv');
const idx = readCSV('data/raw/desta/desta_indices_version_02_03.csv');
const keys = ['mar_typedepth', 'sps_prov', 'tbt_prov', 'inv_chapter', 'inv_reference_service', 'inv_reference_bit', 'ser_specific', 'proc_prov', 'comp_chap', 'ipr_nt', 'ipr_mfn', 'ipr_scope_substantial_dummy', 'ipr_specific_enforcement_dummy', 'ipr_specific_prov'];
console.log('missing columns:', keys.filter((k) => !(k in ver[0])).join(' ') || 'none');
for (const n of ['988', '688', '367', '253', '586']) {
  const v = ver.find((x) => x.number === n);
  const ix = idx.find((x) => x.number === n);
  console.log(n, v ? v.name : 'no version row', '|', keys.map((k) => `${k}=${v ? v[k] : ''}`).join(' '), '| official index:', ix ? `fta ${ix.full_fta} std ${ix.standards} inv ${ix.investments} ser ${ix.services} proc ${ix.procurement} comp ${ix.competition} ipr ${ix.iprs} depth ${ix.depth_index}` : 'none');
}
// calibrate: for all treaties with an index row, check how full_fta relates to mar_typedepth and competition to comp_chap
const cal = {};
for (const ix of idx) {
  const v = ver.find((x) => x.number === ix.number); if (!v) continue;
  const k1 = `typedepth=${v.mar_typedepth} -> full_fta=${ix.full_fta}`; cal[k1] = (cal[k1] || 0) + 1;
  const k2 = `comp_chap=${v.comp_chap} -> competition=${ix.competition}`; cal[k2] = (cal[k2] || 0) + 1;
  const k3 = `proc_prov=${v.proc_prov} -> procurement=${ix.procurement}`; cal[k3] = (cal[k3] || 0) + 1;
}
console.log(JSON.stringify(cal, null, 0));
