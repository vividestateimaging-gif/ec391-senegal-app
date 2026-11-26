// r2 T5.1 session 3: DESTA member counts per Senegal treaty, WTO RTA AfCFTA signatories, s7-cet-bands data.
import { readCSV, readXlsx, chart } from './r2_lib.mjs';
const list = readCSV('data/raw/desta/desta_list_of_treaties_02_03.csv');
const cols = Object.keys(list[0]).filter((k) => /^c\d+$/.test(k));
const mem = (r) => cols.map((c) => r[c]).filter((x) => x && x.trim() !== '');
// Senegal = M49 686 in DESTA member columns
const bases = new Set(list.filter((r) => mem(r).includes('686')).map((r) => r.base_treaty));
console.log('DESTA base treaties with Senegal (686) in any entry:', bases.size);
for (const b of bases) {
  const rows = list.filter((r) => r.base_treaty === b);
  const base = rows.find((r) => r.entry_type === 'base_treaty') || rows[0];
  const maxM = Math.max(...rows.map((r) => mem(r).length));
  console.log(`base ${b} | ${base.name} | year ${base.year} eif ${base.entryforceyear} | members at base ${mem(base).length} | largest list ${maxM} (others ${maxM - 1}) | entries ${rows.map((r) => r.entry_type).join(',')}`);
}
const wb = readXlsx('data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx');
const rows = wb.AllRTAs;
const af = rows.find((r) => r && r[1] === 'African Continental Free Trade Area (AfCFTA)');
const sig = af[18].split(';').map((s) => s.trim()).filter((s) => s);
console.log('WTO RTA AfCFTA current signatories:', sig.length, 'includes Senegal:', sig.includes('Senegal'));
console.log('\ns7-cet-bands:', JSON.stringify(chart('s7-cet-bands').data).slice(0, 2500));
console.log('note:', chart('s7-cet-bands').note);
