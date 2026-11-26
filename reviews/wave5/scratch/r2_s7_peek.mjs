// r2 T5.1 session 3: peek at WTO tariff profile summary xlsx layouts (inside the raw zips).
import fs from 'fs';
import { unzip, readXlsx, ROOT } from './r2_lib.mjs';

for (const z of ['TariffProfilesSummary_E.zip', 'TradeSummary_E.zip']) {
  const files = unzip(fs.readFileSync(`${ROOT}/data/raw/wto_tariff_profiles/${z}`));
  for (const [name, buf] of files) {
    const wb = readXlsx(buf);
    for (const [sh, rows] of Object.entries(wb)) {
      console.log(`\n== ${z} / ${name} / ${sh}: ${rows.length} rows`);
      for (let k = 0; k < Math.min(rows.length, 7); k++) if (rows[k]) console.log(k, JSON.stringify(rows[k]).slice(0, 700));
      for (let k = 0; k < rows.length; k++) if (rows[k] && rows[k].some((x) => /Senegal|European Union|Cabo Verde/.test(x || ''))) console.log('row', k, JSON.stringify(rows[k]).slice(0, 700));
    }
  }
}
