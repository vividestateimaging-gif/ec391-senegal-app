// r2 T5.1 session 3: minimal read-only Parquet reader (Node built-ins only).
// Supports flat schemas, codecs UNCOMPRESSED/SNAPPY/GZIP/ZSTD, encodings PLAIN, PLAIN_DICTIONARY/RLE_DICTIONARY,
// data pages V1 and V2, OPTIONAL/REQUIRED columns, types BOOLEAN INT32 INT64 FLOAT DOUBLE BYTE_ARRAY.
import fs from 'fs';
import zlib from 'zlib';

// ---------- Thrift compact protocol ----------
class TReader {
  constructor(buf, pos = 0) { this.b = buf; this.p = pos; }
  byte() { return this.b[this.p++]; }
  varint() { let r = 0n, s = 0n; for (;;) { const x = this.byte(); r |= BigInt(x & 0x7f) << s; if (!(x & 0x80)) break; s += 7n; } return r; }
  zz() { const v = this.varint(); return Number((v >> 1n) ^ -(v & 1n)); }
  bin() { const n = Number(this.varint()); const out = this.b.subarray(this.p, this.p + n); this.p += n; return out; }
  value(t) {
    switch (t) {
      case 1: return true; case 2: return false;
      case 3: return (this.byte() << 24) >> 24;
      case 4: case 5: case 6: return this.zz();
      case 7: { const v = this.b.readDoubleLE(this.p); this.p += 8; return v; }
      case 8: return this.bin();
      case 9: case 10: return this.list();
      case 12: return this.struct();
      default: throw new Error('thrift type ' + t);
    }
  }
  list() {
    const h = this.byte(); let n = h >> 4; const t = h & 15;
    if (n === 15) n = Number(this.varint());
    const out = [];
    for (let i = 0; i < n; i++) out.push(t === 1 || t === 2 ? this.byte() === 1 : this.value(t));
    return out;
  }
  struct() {
    const o = {}; let last = 0;
    for (;;) {
      const h = this.byte(); if (h === 0) break;
      const t = h & 15; const d = h >> 4;
      const id = d === 0 ? this.zz() : last + d; last = id;
      o[id] = this.value(t);
    }
    return o;
  }
}

// ---------- snappy ----------
function unsnappy(src) {
  let p = 0, len = 0, s = 0;
  for (;;) { const x = src[p++]; len |= (x & 0x7f) << s; if (!(x & 0x80)) break; s += 7; }
  const out = Buffer.alloc(len); let o = 0;
  while (p < src.length) {
    const tag = src[p++]; const kind = tag & 3;
    if (kind === 0) {
      let n = tag >> 2;
      if (n >= 60) { const nb = n - 59; n = 0; for (let i = 0; i < nb; i++) n |= src[p++] << (8 * i); }
      n += 1; src.copy(out, o, p, p + n); p += n; o += n;
    } else {
      let n, off;
      if (kind === 1) { n = ((tag >> 2) & 7) + 4; off = ((tag >> 5) << 8) | src[p++]; }
      else if (kind === 2) { n = (tag >> 2) + 1; off = src[p] | (src[p + 1] << 8); p += 2; }
      else { n = (tag >> 2) + 1; off = src.readUInt32LE(p); p += 4; }
      for (let i = 0; i < n; i++) { out[o] = out[o - off]; o++; }
    }
  }
  return out;
}
function decompress(codec, buf, usize) {
  if (codec === 0) return buf;
  if (codec === 1) return unsnappy(buf);
  if (codec === 2) return zlib.gunzipSync(buf);
  if (codec === 6) return zlib.zstdDecompressSync(buf);
  if (codec === 4) return zlib.brotliDecompressSync(buf);
  throw new Error('codec ' + codec);
}

// ---------- RLE / bit-packed hybrid ----------
function rleHybrid(buf, pos, end, bitWidth, count) {
  const out = new Array(count); let n = 0; let p = pos;
  const bw = Math.ceil(bitWidth / 8);
  while (n < count && p < end) {
    let h = 0, s = 0; for (;;) { const x = buf[p++]; h += (x & 0x7f) * 2 ** s; if (!(x & 0x80)) break; s += 7; }
    if (h & 1) {
      const groups = Math.floor(h / 2); const nvals = groups * 8;
      let bitPos = 0; const base = p;
      for (let i = 0; i < nvals; i++) {
        let v = 0;
        for (let b = 0; b < bitWidth; b++) { const bp = bitPos + b; if ((buf[base + (bp >> 3)] >> (bp & 7)) & 1) v |= 1 << b; }
        bitPos += bitWidth;
        if (n < count) out[n++] = v;
      }
      p = base + groups * bitWidth;
    } else {
      const run = Math.floor(h / 2); let v = 0;
      for (let b = 0; b < bw; b++) v |= buf[p++] << (8 * b);
      for (let i = 0; i < run && n < count; i++) out[n++] = v;
    }
  }
  return out;
}

function plain(type, buf, pos, count) {
  const out = new Array(count); let p = pos;
  for (let i = 0; i < count; i++) {
    if (type === 1) { out[i] = buf.readInt32LE(p); p += 4; }
    else if (type === 2) { out[i] = Number(buf.readBigInt64LE(p)); p += 8; }
    else if (type === 4) { out[i] = buf.readFloatLE(p); p += 4; }
    else if (type === 5) { out[i] = buf.readDoubleLE(p); p += 8; }
    else if (type === 6) { const n = buf.readUInt32LE(p); p += 4; out[i] = buf.toString('utf8', p, p + n); p += n; }
    else if (type === 0) { out[i] = ((buf[p + (i >> 3)] >> (i & 7)) & 1) === 1; }
    else throw new Error('type ' + type);
  }
  return out;
}

export function readParquet(path, wantCols = null) {
  const buf = fs.readFileSync(path);
  const flen = buf.readUInt32LE(buf.length - 8);
  const meta = new TReader(buf, buf.length - 8 - flen).struct();
  const schema = meta[2].map((s) => ({ type: s[1], rep: s[3], name: s[4] ? s[4].toString() : '', nchild: s[5] }));
  const leaves = schema.slice(1).filter((s) => !s.nchild);
  const cols = {}; for (const l of leaves) if (!wantCols || wantCols.includes(l.name)) cols[l.name] = [];
  for (const rg of meta[4]) {
    for (const cc of rg[1]) {
      const md = cc[3]; const name = md[3].map((x) => x.toString()).join('.');
      if (!(name in cols)) continue;
      const leaf = leaves.find((l) => l.name === name);
      const type = md[1], codec = md[4], numValues = Number(md[5]);
      let p = md[11] !== undefined && md[11] > 0 ? Number(md[11]) : Number(md[9]);
      let dict = null; let got = 0;
      while (got < numValues) {
        const tr = new TReader(buf, p); const ph = tr.struct(); p = tr.p;
        const ptype = ph[1], usize = ph[2], csize = ph[3];
        const raw = buf.subarray(p, p + csize); p += csize;
        if (ptype === 2) { const d = decompress(codec, raw, usize); dict = plain(type, d, 0, ph[7][1]); continue; }
        let nvals, enc, data, dpos = 0, defs = null;
        const optional = leaf.rep === 1;
        if (ptype === 0) {
          const h = ph[5]; nvals = h[1]; enc = h[2];
          data = decompress(codec, raw, usize);
          if (optional) { const L = data.readUInt32LE(0); defs = rleHybrid(data, 4, 4 + L, 1, nvals); dpos = 4 + L; }
        } else if (ptype === 3) {
          const h = ph[8]; nvals = h[1]; enc = h[4]; const dl = h[5], rl = h[6];
          const isComp = h[7] === undefined ? true : h[7];
          if (optional && dl > 0) defs = rleHybrid(raw, rl, rl + dl, 1, nvals);
          const body = raw.subarray(rl + dl);
          data = isComp ? decompress(codec, body, usize - rl - dl) : body; dpos = 0;
        } else throw new Error('page type ' + ptype);
        const nonNull = defs ? defs.reduce((a, x) => a + x, 0) : nvals;
        let vals;
        if (enc === 0) vals = plain(type, data, dpos, nonNull);
        else if (enc === 2 || enc === 8) { const bw = data[dpos]; const idx = rleHybrid(data, dpos + 1, data.length, bw, nonNull); vals = idx.map((k) => dict[k]); }
        else throw new Error('encoding ' + enc + ' in ' + name);
        if (defs) { let k = 0; for (let i = 0; i < nvals; i++) cols[name].push(defs[i] ? vals[k++] : null); }
        else for (const v of vals) cols[name].push(v);
        got += nvals;
      }
    }
  }
  return { numRows: Number(meta[3]), schema: leaves.map((l) => l.name), cols, kv: (meta[5] || []).map((kv) => [kv[1].toString(), kv[2] ? kv[2].toString().slice(0, 300) : '']) };
}

if (process.argv[1] && process.argv[1].endsWith('r2_parquet.mjs')) {
  const r = readParquet(process.argv[2]);
  console.log('rows', r.numRows, 'columns', r.schema.join(', '));
  for (const c of r.schema) console.log(' ', c, JSON.stringify(r.cols[c].slice(0, 5)), 'len', r.cols[c].length);
}
