// r2 T5.1 (session 3) helper library for Node (Python is denied this session). Read-only helpers.
import fs from 'fs';
import path from 'path';
import zlib from 'zlib';

export const ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app';
export const SCRATCH = `${ROOT}/reviews/wave5/scratch`;

export function parseCSV(text) {
  const rows = []; let row = []; let f = ''; let q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) {
      if (c === '"') { if (text[i + 1] === '"') { f += '"'; i++; } else q = false; }
      else f += c;
    } else if (c === '"') q = true;
    else if (c === ',') { row.push(f); f = ''; }
    else if (c === '\n') { row.push(f); rows.push(row); row = []; f = ''; }
    else if (c === '\r') { /* skip */ }
    else f += c;
  }
  if (f !== '' || row.length) { row.push(f); rows.push(row); }
  return rows;
}

export function readCSV(p) {
  let t = fs.readFileSync(p.startsWith('/') ? p : `${ROOT}/${p}`, 'utf8');
  if (t.charCodeAt(0) === 0xfeff) t = t.slice(1);
  const rows = parseCSV(t);
  const head = rows[0];
  return rows.slice(1).filter((r) => r.length > 1).map((r) => Object.fromEntries(head.map((h, k) => [h, r[k]])));
}

export function wdi(code, sub = 'wdi') {
  const dir = `${ROOT}/data/raw/${sub}/${code}`;
  const f = fs.readdirSync(dir).filter((x) => x.startsWith('API_') && x.endsWith('.csv'));
  if (f.length !== 1) throw new Error('wdi files ' + f);
  let t = fs.readFileSync(`${dir}/${f[0]}`, 'utf8');
  if (t.charCodeAt(0) === 0xfeff) t = t.slice(1);
  const rows = parseCSV(t);
  const hi = rows.findIndex((r) => r[0] === 'Country Name');
  const head = rows[hi];
  const out = new Map();
  for (const r of rows.slice(hi + 1)) {
    if (r.length < 5) continue;
    const m = new Map();
    for (let k = 4; k < head.length; k++) if (/^\d{4}$/.test(head[k]) && r[k] !== '' && r[k] !== undefined) m.set(+head[k], +r[k]);
    out.set(r[1], m);
  }
  return out;
}

export function regions() {
  const m = new Map();
  for (const r of readCSV('data/clean/regions.csv')) m.set(r.iso3, r);
  return m;
}

export const chart = (id) => JSON.parse(fs.readFileSync(`${ROOT}/charts/${id}.json`, 'utf8'));

export function dpOf(y) {
  const s = typeof y === 'string' ? y : JSON.stringify(y);
  if (/e/i.test(s)) return 10;
  const p = s.indexOf('.');
  return p < 0 ? 0 : s.length - p - 1;
}

export function close(truth, shown, dp = null) {
  if (truth === null || truth === undefined || Number.isNaN(truth)) return false;
  const d = dp === null ? dpOf(shown) : dp;
  return Math.abs(truth - Number(shown)) <= 0.5 * 10 ** -d + 1e-9;
}

export function rankOf(values, iso, higherBetter = true) {
  // values: Map iso -> number. competition rank (1 = best), returns [rank, n]
  const v = values.get(iso);
  let r = 1, n = 0;
  for (const [k, x] of values) { if (x === null || x === undefined || Number.isNaN(x)) continue; n++; if (higherBetter ? x > v : x < v) r++; }
  return [r, n];
}

export function unzip(buf) {
  const eocd = buf.lastIndexOf(Buffer.from([0x50, 0x4b, 0x05, 0x06]));
  const cdCount = buf.readUInt16LE(eocd + 10), cdOff = buf.readUInt32LE(eocd + 16);
  const files = new Map();
  let o = cdOff;
  for (let k = 0; k < cdCount; k++) {
    const method = buf.readUInt16LE(o + 10), csize = buf.readUInt32LE(o + 20);
    const nlen = buf.readUInt16LE(o + 28), xlen = buf.readUInt16LE(o + 30), clen = buf.readUInt16LE(o + 32);
    const lho = buf.readUInt32LE(o + 42);
    const name = buf.toString('utf8', o + 46, o + 46 + nlen);
    const lnlen = buf.readUInt16LE(lho + 26), lxlen = buf.readUInt16LE(lho + 28);
    const ds = lho + 30 + lnlen + lxlen;
    const raw = buf.subarray(ds, ds + csize);
    files.set(name, method === 8 ? zlib.inflateRawSync(raw) : raw);
    o += 46 + nlen + xlen + clen;
  }
  return files;
}

// minimal xlsx reader: returns {sheetName: rows (array of arrays of strings)}
export function readXlsx(p) {
  const buf = Buffer.isBuffer(p) ? p : fs.readFileSync(p.startsWith('/') ? p : `${ROOT}/${p}`);
  // central directory
  let eocd = buf.lastIndexOf(Buffer.from([0x50, 0x4b, 0x05, 0x06]));
  const cdCount = buf.readUInt16LE(eocd + 10), cdOff = buf.readUInt32LE(eocd + 16);
  const files = new Map();
  let o = cdOff;
  for (let k = 0; k < cdCount; k++) {
    const method = buf.readUInt16LE(o + 10), csize = buf.readUInt32LE(o + 20);
    const nlen = buf.readUInt16LE(o + 28), xlen = buf.readUInt16LE(o + 30), clen = buf.readUInt16LE(o + 32);
    const lho = buf.readUInt32LE(o + 42);
    const name = buf.toString('utf8', o + 46, o + 46 + nlen);
    const lnlen = buf.readUInt16LE(lho + 26), lxlen = buf.readUInt16LE(lho + 28);
    const ds = lho + 30 + lnlen + lxlen;
    const raw = buf.subarray(ds, ds + csize);
    files.set(name, method === 8 ? zlib.inflateRawSync(raw) : raw);
    o += 46 + nlen + xlen + clen;
  }
  const dec = (s) => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&apos;/g, "'").replace(/&#(\d+);/g, (_, n) => String.fromCharCode(+n)).replace(/&amp;/g, '&');
  const ss = [];
  if (files.has('xl/sharedStrings.xml')) {
    const t = files.get('xl/sharedStrings.xml').toString('utf8');
    for (const si of t.matchAll(/<si>([\s\S]*?)<\/si>/g)) ss.push(dec([...si[1].matchAll(/<t[^>]*>([\s\S]*?)<\/t>/g)].map((x) => x[1]).join('')));
  }
  const wb = files.get('xl/workbook.xml').toString('utf8');
  const rels = files.get('xl/_rels/workbook.xml.rels').toString('utf8');
  const relMap = new Map([...rels.matchAll(/<Relationship[^>]*Id="([^"]+)"[^>]*Target="([^"]+)"/g)].map((m) => [m[1], m[2]]));
  for (const m of rels.matchAll(/<Relationship[^>]*Target="([^"]+)"[^>]*Id="([^"]+)"/g)) relMap.set(m[2], m[1]);
  const out = {};
  for (const sm of wb.matchAll(/<sheet [^>]*name="([^"]+)"[^>]*r:id="([^"]+)"/g)) {
    let target = relMap.get(sm[2]);
    if (!target) continue;
    target = target.replace(/^\/?xl\//, '');
    const x = files.get('xl/' + target);
    if (!x) continue;
    const t = x.toString('utf8');
    const rows = [];
    for (const rm of t.matchAll(/<row [^>]*?r="(\d+)"[^>]*?(?:\/>|>([\s\S]*?)<\/row>)/g)) {
      const ri = +rm[1] - 1; const row = [];
      for (const cm of (rm[2] || '').matchAll(/<c ([^>]*?)(?:\/>|>([\s\S]*?)<\/c>)/g)) {
        const attrs = cm[1]; const ref = /r="([A-Z]+)\d+"/.exec(attrs)[1];
        let col = 0; for (const ch of ref) col = col * 26 + (ch.charCodeAt(0) - 64); col--;
        const typ = (/t="([^"]+)"/.exec(attrs) || [])[1];
        const inner = cm[2] || '';
        let v = (/<v>([\s\S]*?)<\/v>/.exec(inner) || [])[1];
        if (typ === 's' && v !== undefined) v = ss[+v];
        else if (typ === 'inlineStr') v = dec([...inner.matchAll(/<t[^>]*>([\s\S]*?)<\/t>/g)].map((z) => z[1]).join(''));
        else if (v !== undefined) v = dec(v);
        row[col] = v === undefined ? '' : v;
      }
      rows[ri] = row;
    }
    out[sm[1]] = rows;
  }
  return out;
}

export function out(lines, file) {
  const p = `${SCRATCH}/${file}`;
  fs.writeFileSync(p, lines.join('\n') + '\n');
  return p;
}
