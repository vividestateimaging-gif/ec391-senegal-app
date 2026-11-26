// r2 T5.1 session 3: independent re-estimation of the gravity page (BACI bilateral totals parquet + WDI GDP raw + regions.csv coords).
import { readParquet } from './r2_parquet.mjs';
import { regions, wdi, ROOT } from './r2_lib.mjs';

const reg = regions(); const gdp = wdi('NY.GDP.MKTP.CD');
const bt = readParquet(`${ROOT}/data/clean/trade_bilateral_totals.parquet`, ['year', 'exporter_iso3', 'importer_iso3', 'value_kusd']);
const B = bt.cols; const NR = bt.numRows;
const importers = new Map(); const flow = new Map();
for (let i = 0; i < NR; i++) {
  const y = B.year[i]; if (y < 2003 || y > 2024) continue;
  if (!importers.has(y)) importers.set(y, new Set()); importers.get(y).add(B.importer_iso3[i]);
  const k = `${B.exporter_iso3[i]}|${B.importer_iso3[i]}|${y}`; flow.set(k, (flow.get(k) || 0) + B.value_kusd[i]);
}
const rad = (d) => d * Math.PI / 180;
const coord = (iso) => { const r = reg.get(iso); if (!r || r.capital_lat === '' || r.capital_lon === '') return null; return [+r.capital_lat, +r.capital_lon]; };
const dist = (a, b) => { const [la1, lo1] = a, [la2, lo2] = b; const h = Math.sin(rad(la2 - la1) / 2) ** 2 + Math.cos(rad(la1)) * Math.cos(rad(la2)) * Math.sin(rad(lo2 - lo1) / 2) ** 2; return 2 * 6371 * Math.asin(Math.sqrt(h)); };
const BORDER = new Set(['MRT', 'MLI', 'GIN', 'GNB', 'GMB']);
const ECOWAS = new Set(['BEN', 'BFA', 'CPV', 'CIV', 'GMB', 'GHA', 'GIN', 'GNB', 'LBR', 'MLI', 'NER', 'NGA', 'SLE', 'TGO']);
const WAEMU = new Set(['BEN', 'BFA', 'CIV', 'GNB', 'MLI', 'NER', 'TGO']);

function sample(E) {
  const home = coord(E); const rows = []; let droppedVal = 0, totVal = 0; const noCoord = new Set();
  for (let y = 2003; y <= 2024; y++) for (const p of importers.get(y)) {
    if (p === E) continue;
    const v = flow.get(`${E}|${p}|${y}`) || 0; totVal += v;
    const c = coord(p); const g = gdp.get(p)?.get(y);
    if (!c) noCoord.add(p);
    if (!c || !g) { droppedVal += v; continue; }
    rows.push({ p, y, v, lg: Math.log(g), ld: Math.log(dist(home, c)), border: BORDER.has(p) ? 1 : 0, fra: p === 'FRA' ? 1 : 0, eco: ECOWAS.has(p) ? 1 : 0, wae: WAEMU.has(p) ? 1 : 0 });
  }
  return { rows, droppedShare: droppedVal / totVal * 100, noCoord };
}
// ---------- linear algebra ----------
function chol(A) { const n = A.length; const L = A.map(() => new Array(n).fill(0)); for (let i = 0; i < n; i++) for (let j = 0; j <= i; j++) { let s = A[i][j]; for (let k = 0; k < j; k++) s -= L[i][k] * L[j][k]; if (i === j) { if (s <= 0) throw new Error('not PD at ' + i); L[i][i] = Math.sqrt(s); } else L[i][j] = s / L[j][j]; } return L; }
function solveL(L, b) { const n = L.length; const y = new Array(n); for (let i = 0; i < n; i++) { let s = b[i]; for (let k = 0; k < i; k++) s -= L[i][k] * y[k]; y[i] = s / L[i][i]; } const x = new Array(n); for (let i = n - 1; i >= 0; i--) { let s = y[i]; for (let k = i + 1; k < n; k++) s -= L[k][i] * x[k]; x[i] = s / L[i][i]; } return x; }
function inv(A) { const L = chol(A); const n = A.length; const cols = []; for (let j = 0; j < n; j++) { const e = new Array(n).fill(0); e[j] = 1; cols.push(solveL(L, e)); } return A.map((_, i) => cols.map((c) => c[i])); }
function design(rows, spec, years) {
  const names = ['const', 'lgdp', 'ldist'];
  if (spec === 'full') names.push('border', 'fra', 'eco', 'wae');
  const yrs = years ? years.slice(1) : [];
  const X = rows.map((r) => { const x = [1, r.lg, r.ld]; if (spec === 'full') x.push(r.border, r.fra, r.eco, r.wae); for (const y of yrs) x.push(r.y === y ? 1 : 0); return x; });
  return { X, names: names.concat(yrs.map((y) => 'y' + y)) };
}
function xtwx(X, w) { const K = X[0].length; const A = Array.from({ length: K }, () => new Array(K).fill(0)); X.forEach((x, i) => { const wi = w ? w[i] : 1; for (let a = 0; a < K; a++) { const xa = x[a] * wi; if (xa === 0) continue; for (let b = 0; b <= a; b++) A[a][b] += xa * x[b]; } }); for (let a = 0; a < K; a++) for (let b = a + 1; b < K; b++) A[a][b] = A[b][a]; return A; }
function ols(rows, spec, years, clusterKey = 'p') {
  const { X, names } = design(rows, spec, years); const yv = rows.map((r) => Math.log(r.v)); const N = X.length, K = X[0].length;
  const XtX = xtwx(X); const Xty = new Array(K).fill(0); X.forEach((x, i) => { for (let a = 0; a < K; a++) Xty[a] += x[a] * yv[i]; });
  const b = solveL(chol(XtX), Xty); const fit = X.map((x) => x.reduce((s, xi, a) => s + xi * b[a], 0)); const u = yv.map((y, i) => y - fit[i]);
  const ym = yv.reduce((a, c) => a + c, 0) / N; const r2 = 1 - u.reduce((a, c) => a + c * c, 0) / yv.reduce((a, c) => a + (c - ym) ** 2, 0);
  const Ainv = inv(XtX);
  // cluster
  const G = new Map(); X.forEach((x, i) => { const g = rows[i][clusterKey]; if (!G.has(g)) G.set(g, new Array(K).fill(0)); const s = G.get(g); for (let a = 0; a < K; a++) s[a] += x[a] * u[i]; });
  const M = Array.from({ length: K }, () => new Array(K).fill(0)); for (const s of G.values()) for (let a = 0; a < K; a++) for (let c = 0; c < K; c++) M[a][c] += s[a] * s[c];
  const nG = G.size; const cc = nG / (nG - 1) * (N - 1) / (N - K);
  const sand = (Mm, c) => { const T = Ainv.map((row) => Mm[0].map((_, j) => row.reduce((s, v, k) => s + v * Mm[k][j], 0))); return T.map((row, i) => Ainv[0].map((_, j) => row.reduce((s, v, k) => s + v * Ainv[k][j], 0) * c)); };
  const Vc = sand(M, cc);
  const H = Array.from({ length: K }, () => new Array(K).fill(0)); X.forEach((x, i) => { const u2 = u[i] * u[i]; for (let a = 0; a < K; a++) for (let c = 0; c < K; c++) H[a][c] += x[a] * x[c] * u2; });
  const Vh = sand(H, N / (N - K));
  return { b, names, se: Vc.map((r, i) => Math.sqrt(r[i])), seHC1: Vh.map((r, i) => Math.sqrt(r[i])), r2, N, nG, fit, u };
}
function ppml(rows, spec, years) {
  const { X, names } = design(rows, spec, years); const yv = rows.map((r) => r.v); const N = X.length, K = X[0].length;
  const ym = yv.reduce((a, c) => a + c, 0) / N; let mu = yv.map((y) => (y + ym) / 2); let eta = mu.map(Math.log); let b = null;
  for (let it = 0; it < 200; it++) {
    const z = eta.map((e, i) => e + (yv[i] - mu[i]) / mu[i]);
    const A = xtwx(X, mu); const r = new Array(K).fill(0); X.forEach((x, i) => { for (let a = 0; a < K; a++) r[a] += x[a] * mu[i] * z[i]; });
    const nb = solveL(chol(A), r); const diff = b ? Math.max(...nb.map((v, i) => Math.abs(v - b[i]))) : 1; b = nb;
    eta = X.map((x) => x.reduce((s, xi, a) => s + xi * b[a], 0)); mu = eta.map(Math.exp);
    if (diff < 1e-10) break;
  }
  const mm = mu.reduce((a, c) => a + c, 0) / N; let sxy = 0, sxx = 0, syy = 0; yv.forEach((y, i) => { sxy += (y - ym) * (mu[i] - mm); sxx += (mu[i] - mm) ** 2; syy += (y - ym) ** 2; });
  // cluster SE
  const A = xtwx(X, mu); const Ainv = inv(A); const G = new Map(); X.forEach((x, i) => { const g = rows[i].p; if (!G.has(g)) G.set(g, new Array(K).fill(0)); const s = G.get(g); for (let a = 0; a < K; a++) s[a] += x[a] * (yv[i] - mu[i]); });
  const M = Array.from({ length: K }, () => new Array(K).fill(0)); for (const s of G.values()) for (let a = 0; a < K; a++) for (let c = 0; c < K; c++) M[a][c] += s[a] * s[c];
  const nG = G.size; const cc = nG / (nG - 1);
  const T = Ainv.map((row) => M[0].map((_, j) => row.reduce((s, v, k) => s + v * M[k][j], 0))); const V = T.map((row) => Ainv[0].map((_, j) => row.reduce((s, v, k) => s + v * Ainv[k][j], 0) * cc));
  const Hh = Array.from({ length: K }, () => new Array(K).fill(0)); X.forEach((x, i) => { const u2 = (yv[i] - mu[i]) ** 2; for (let a = 0; a < K; a++) for (let c = 0; c < K; c++) Hh[a][c] += x[a] * x[c] * u2; });
  const T2 = Ainv.map((row) => Hh[0].map((_, j) => row.reduce((s, v, k) => s + v * Hh[k][j], 0))); const Vh = T2.map((row) => Ainv[0].map((_, j) => row.reduce((s, v, k) => s + v * Ainv[k][j], 0) * N / (N - K)));
  return { b, names, se: V.map((r, i) => Math.sqrt(r[i])), seHC1: Vh.map((r, i) => Math.sqrt(r[i])), r2: sxy * sxy / (sxx * syy), N, nG };
}
const show = (lab, m, k = 7) => console.log(`${lab}: N ${m.N} groups ${m.nG} R2 ${m.r2.toFixed(4)} | ` + m.names.slice(1, k).map((n, i) => `${n} ${m.b[i + 1].toFixed(4)} (cl ${m.se[i + 1].toFixed(3)}, hc1 ${m.seHC1[i + 1].toFixed(3)})`).join('; '));

const YEARS = Array.from({ length: 22 }, (_, i) => 2003 + i);
const S = sample('SEN'); const all = S.rows; const pos = all.filter((r) => r.v > 0);
console.log(`SEN sample: partner-years ${all.length}, partners ${new Set(all.map((r) => r.p)).size}, zeros ${all.length - pos.length} (${((all.length - pos.length) / all.length * 100).toFixed(2)}%), positive ${pos.length} (partners ${new Set(pos.map((r) => r.p)).size}); dropped share of exports ${S.droppedShare.toFixed(3)}%; importers without coordinates ${S.noCoord.size}`);
const core = ols(pos, 'core', YEARS); show('OLS core', core, 3);
const full = ols(pos, 'full', YEARS); show('OLS full', full);
const pp = ppml(all, 'full', YEARS); show('PPML full', pp);
// yearly
const yc = [], yf = [];
for (const y of YEARS) { const r = pos.filter((x) => x.y === y); const a = ols(r, 'core', null); yc.push([y, a.b[2], a.seHC1[2]]); try { const f = ols(r, 'full', null); yf.push([y, f.b[2]]); } catch (e) { yf.push([y, NaN]); } }
const mn = yc.reduce((a, c) => (c[1] < a[1] ? c : a)), mx = yc.reduce((a, c) => (c[1] > a[1] ? c : a));
console.log(`yearly core distance: min ${mn[1].toFixed(3)} (${mn[0]}), max ${mx[1].toFixed(3)} (${mx[0]}), mean ${(yc.reduce((a, c) => a + c[1], 0) / yc.length).toFixed(3)}; full mean ${(yf.reduce((a, c) => a + c[1], 0) / yf.length).toFixed(3)}`);
console.log('yearly core:', yc.map(([y, b, s]) => `${y} ${b.toFixed(2)}(${s.toFixed(2)})`).join(' '));
console.log('yearly full:', yf.map(([y, b]) => `${y} ${b.toFixed(2)}`).join(' '));
// 2024 fit, counts
const i24 = pos.map((r, i) => [r, i]).filter(([r]) => r.y === 2024);
const obs = i24.map(([r]) => Math.log(r.v)), pred = i24.map(([, i]) => full.fit[i]);
const corr2 = (a, b) => { const ma = a.reduce((s, x) => s + x, 0) / a.length, mb = b.reduce((s, x) => s + x, 0) / b.length; let sab = 0, saa = 0, sbb = 0; a.forEach((x, i) => { sab += (x - ma) * (b[i] - mb); saa += (x - ma) ** 2; sbb += (b[i] - mb) ** 2; }); return sab * sab / (saa * sbb); };
const res24 = i24.map(([r, i]) => [r.p, full.u[i]]);
console.log(`2024: partners ${i24.length}, corr2(pred, obs) ${corr2(obs, pred).toFixed(4)}, >10x above ${res24.filter(([, u]) => u > Math.log(10)).length}, >10x below ${res24.filter(([, u]) => u < -Math.log(10)).length}; CHN ${Math.exp(res24.find(([p]) => p === 'CHN')[1]).toFixed(2)} IND ${Math.exp(res24.find(([p]) => p === 'IND')[1]).toFixed(2)} MLI ${Math.exp(res24.find(([p]) => p === 'MLI')[1]).toFixed(2)}`);
// simple 2024 distance regression and nearest partners, ECOWAS shares
const p24 = pos.filter((r) => r.y === 2024);
{ const X = p24.map((r) => [1, r.ld]); const yv = p24.map((r) => Math.log(r.v)); const A = xtwx(X); const Xy = [0, 0]; X.forEach((x, i) => { Xy[0] += yv[i]; Xy[1] += x[1] * yv[i]; }); const b = solveL(chol(A), Xy); const fit = X.map((x) => b[0] + b[1] * x[1]); console.log(`2024 simple: slope ${b[1].toFixed(3)} R2 ${corr2(yv, fit).toFixed(4)} N ${p24.length}`); }
console.log('5 nearest 2024 partners:', [...p24].sort((a, b) => a.ld - b.ld).slice(0, 5).map((r) => r.p).join(' '));
{ let gE = 0, gT = 0, xE = 0, xT = 0; for (const r of p24) { const g = Math.exp(r.lg); gT += g; xT += r.v; if (r.eco) { gE += g; xE += r.v; } } console.log(`2024 ECOWAS share of partner GDP ${(gE / gT * 100).toFixed(2)}%, of exports ${(xE / xT * 100).toFixed(2)}%`); }
// residual ratios 2020-2024
const coreFit = core.fit, coreU = core.u;
const win = new Map(); pos.forEach((r, i) => { if (r.y < 2020) return; if (!win.has(r.p)) win.set(r.p, { tot: 0, n: 0, uc: 0, uf: 0 }); const w = win.get(r.p); w.tot += r.v; w.n++; w.uc += coreU[i]; w.uf += full.u[i]; });
const top20 = [...win.entries()].filter(([, w]) => w.n >= 3).sort((a, b) => b[1].tot - a[1].tot).slice(0, 20);
console.log('2020-2024 ratios (core -> full):', top20.map(([p, w]) => `${p} ${Math.exp(w.uc / w.n).toFixed(1)}->${Math.exp(w.uf / w.n).toFixed(1)}`).join('; '));
// peers
for (const E of ['CIV', 'GHA', 'MLI']) { const s = sample(E); const ps = s.rows.filter((r) => r.v > 0); const m = ols(ps, 'core', YEARS); console.log(`${E} core: N ${m.N} dist ${m.b[2].toFixed(3)} (cl ${m.se[2].toFixed(3)}) gdp ${m.b[1].toFixed(3)} R2 ${m.r2.toFixed(3)}`); }
