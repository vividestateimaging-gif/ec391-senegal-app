// r2 T5.1 session 3: product shares quoted on the gravity page (BACI HS6 clean parquet).
import { readParquet } from './r2_parquet.mjs';
import { ROOT } from './r2_lib.mjs';
const p = readParquet(`${ROOT}/data/clean/trade_sen_hs6.parquet`, ['year', 'flow', 'partner_iso3', 'hs2', 'hs4', 'value_kusd']);
const C = p.cols;
function share(iso, y0, y1, hs2) { let t = 0, s = 0; for (let i = 0; i < p.numRows; i++) { if (C.flow[i] !== 'export' || C.partner_iso3[i] !== iso || C.year[i] < y0 || C.year[i] > y1) continue; t += C.value_kusd[i]; if (C.hs2[i] === hs2) s += C.value_kusd[i]; } return (s / t * 100).toFixed(2); }
console.log('2020-2024: AUS HS71', share('AUS', 2020, 2024, '71'), '| IND HS28', share('IND', 2020, 2024, '28'), '| ARE HS71', share('ARE', 2020, 2024, '71'), '| CHE HS71', share('CHE', 2020, 2024, '71'));
console.log('2024: CHN HS27', share('CHN', 2024, 2024, '27'), '| IND HS28', share('IND', 2024, 2024, '28'), '| MLI HS27', share('MLI', 2024, 2024, '27'));
const crude = {}; for (let i = 0; i < p.numRows; i++) if (C.flow[i] === 'export' && C.hs4[i] === '2709') crude[C.year[i]] = (crude[C.year[i]] || 0) + C.value_kusd[i];
const pre = Object.entries(crude).filter(([y]) => +y >= 2003 && +y <= 2023).map(([, v]) => v);
console.log(`crude 2024 ${(crude[2024] / 1e3).toFixed(1)} m; max 2003-2023 ${(Math.max(...pre) / 1e3).toFixed(1)} m`);
