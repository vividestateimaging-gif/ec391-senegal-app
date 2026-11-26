// r2 T5.1 session 3: s3-top-exports / s3-top-imports tables vs clean BACI parquet.
import { readParquet } from './r2_parquet.mjs';
import { chart, ROOT, close } from './r2_lib.mjs';
const sen = readParquet(`${ROOT}/data/clean/trade_sen_hs6.parquet`, ['year', 'flow', 'hs4', 'value_kusd']); const S = sen.cols;
const tab = new Map(); const tot = new Map();
for (let i = 0; i < sen.numRows; i++) { const k = `${S.flow[i]}|${S.year[i]}`; tot.set(k, (tot.get(k) || 0) + S.value_kusd[i]); const kk = `${k}|${S.hs4[i]}`; tab.set(kk, (tab.get(kk) || 0) + S.value_kusd[i]); }
for (const [id, flow] of [['s3-top-exports', 'export'], ['s3-top-imports', 'import']]) {
  const c = chart(id); const cols = c.data.columns; console.log(id, 'columns:', cols.slice(3).join(' | '));
  let n = 0, bad = 0;
  for (const r of c.data.rows) {
    cols.forEach((col, j) => {
      if (j < 3) return; const y = r[j]; if (y === null || y === '' || typeof y !== 'number') return;
      const m = /(\d{4})/.exec(col); if (!m) return; const yr = +m[1];
      const v = (tab.get(`${flow}|${yr}|${r[0]}`) || 0); const t = tot.get(`${flow}|${yr}`);
      const truth = /million/i.test(col) ? v / 1e3 : v / t * 100; n++;
      if (!close(truth, y)) { bad++; console.log(`  BAD ${id} ${r[0]} ${col}: shown ${y} derived ${truth.toFixed(3)}`); }
    });
  }
  // is the HS4 list the true top 10 of 2024?
  const top = [...tab.entries()].filter(([k]) => k.startsWith(`${flow}|2024|`)).sort((a, b) => b[1] - a[1]).slice(0, c.data.rows.length).map(([k]) => k.split('|')[2]);
  console.log(`${id}: ${n} cells, ${bad} not matching; listed HS4 = true top ${c.data.rows.length} of 2024: ${JSON.stringify(top) === JSON.stringify(c.data.rows.map((r) => r[0]))} (${c.data.rows.map((r) => r[0]).join(' ')})`);
}
