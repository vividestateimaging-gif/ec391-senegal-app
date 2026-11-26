// r2 T5.1 (session 3): minimal PDF text extractor (Node built-ins only; Python and poppler are unavailable).
// Usage: node r2_pdftext.mjs <pdf> [<pdf> ...]
// Writes reviews/wave5/scratch/r2_pdftext/<basename>.txt with [[page N]] markers. Reads the PDF only.
import fs from 'fs';
import zlib from 'zlib';
import path from 'path';

const OUTDIR = '/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch/r2_pdftext';
fs.mkdirSync(OUTDIR, { recursive: true });

const DELIM = ' \t\r\n\f\0/[]<>()%{}';

function parser(str, start = 0) {
  let i = start;
  function ws() {
    while (i < str.length) {
      const c = str[i];
      if (c === '%') { while (i < str.length && str[i] !== '\n' && str[i] !== '\r') i++; }
      else if (' \t\r\n\f\0'.includes(c)) i++;
      else break;
    }
  }
  function name() {
    i++; let t = '';
    while (i < str.length && !DELIM.includes(str[i])) t += str[i++];
    return t.replace(/#([0-9A-Fa-f]{2})/g, (_, h) => String.fromCharCode(parseInt(h, 16)));
  }
  function lit() {
    i++; let depth = 1, out = '';
    while (i < str.length) {
      const c = str[i++];
      if (c === '\\') {
        const e = str[i++];
        if (e === 'n') out += '\n'; else if (e === 'r') out += '\r'; else if (e === 't') out += '\t';
        else if (e === 'b') out += '\b'; else if (e === 'f') out += '\f';
        else if (/[0-7]/.test(e)) { let o = e; while (o.length < 3 && /[0-7]/.test(str[i])) o += str[i++]; out += String.fromCharCode(parseInt(o, 8) & 255); }
        else if (e === '\r') { if (str[i] === '\n') i++; }
        else if (e === '\n') { /* line continuation */ }
        else out += e;
      } else if (c === '(') { depth++; out += c; }
      else if (c === ')') { depth--; if (depth === 0) break; out += c; }
      else out += c;
    }
    return out;
  }
  function val() {
    ws();
    if (i >= str.length) return undefined;
    const c = str[i];
    if (c === '<' && str[i + 1] === '<') {
      i += 2; const d = {};
      for (;;) {
        ws();
        if (i >= str.length) return d;
        if (str[i] === '>' && str[i + 1] === '>') { i += 2; return d; }
        if (str[i] !== '/') { i++; continue; }
        const k = name(); d[k] = val();
      }
    }
    if (c === '[') {
      i++; const a = [];
      for (;;) { ws(); if (i >= str.length) return a; if (str[i] === ']') { i++; return a; } a.push(val()); }
    }
    if (c === '/') return { n: name() };
    if (c === '(') return { s: lit() };
    if (c === '<') { i++; let h = ''; while (i < str.length && str[i] !== '>') h += str[i++]; i++; return { h: h.replace(/\s+/g, '') }; }
    if (c === ']' || c === '>' || c === ')' || c === '{' || c === '}') { i++; return { k: c }; }
    let t = '';
    while (i < str.length && !DELIM.includes(str[i])) t += str[i++];
    if (/^[+-]?\d+$/.test(t)) {
      const save = i; ws();
      let t2 = ''; while (i < str.length && /\d/.test(str[i])) t2 += str[i++];
      if (t2) { ws(); if (str[i] === 'R' && (i + 1 >= str.length || DELIM.includes(str[i + 1]))) { i++; return { r: +t }; } }
      i = save; return +t;
    }
    if (/^[+-]?(\d+\.?\d*|\.\d+)$/.test(t)) return +t;
    return { k: t };
  }
  return { val, ws, pos: () => i, set: (p) => { i = p; } };
}

function inflate(b) {
  try { return zlib.inflateSync(b); } catch (e) {
    try { return zlib.inflateSync(b, { finishFlush: zlib.constants.Z_SYNC_FLUSH }); } catch (e2) { return null; }
  }
}

function extract(file) {
  const buf = fs.readFileSync(file);
  const s = buf.toString('latin1');
  const objs = new Map(); // id -> {v, stream:Buffer|null}
  const re = /(\d+)\s+(\d+)\s+obj\b/g;
  let m;
  while ((m = re.exec(s))) {
    const id = +m[1];
    const p = parser(s, m.index + m[0].length);
    const v = p.val();
    p.ws();
    let pos = p.pos();
    let stream = null;
    if (s.startsWith('stream', pos)) {
      let ds = pos + 6;
      if (s[ds] === '\r') ds++;
      if (s[ds] === '\n') ds++;
      const len = v && typeof v.Length === 'number' ? v.Length : -1;
      let de;
      if (len >= 0 && s.substr(ds + len, 40).replace(/^\s+/, '').startsWith('endstream')) de = ds + len;
      else de = s.indexOf('endstream', ds);
      if (de < 0) de = s.length;
      let raw = buf.subarray(ds, de);
      stream = raw;
      re.lastIndex = de + 9;
    }
    objs.set(id, { v, stream });
  }
  function filters(v) {
    if (!v || !v.Filter) return [];
    const f = v.Filter;
    return Array.isArray(f) ? f.map((x) => x.n) : [f.n];
  }
  function data(o) {
    if (!o || !o.stream) return null;
    const fl = filters(o.v);
    if (fl.length === 0) return o.stream;
    if (fl.length === 1 && fl[0] === 'FlateDecode') {
      let d = inflate(o.stream);
      if (d && o.v.DecodeParms && o.v.DecodeParms.Predictor && o.v.DecodeParms.Predictor >= 10) d = null; // not needed for text
      return d;
    }
    return null;
  }
  // object streams
  for (const [id, o] of [...objs]) {
    if (o.v && o.v.Type && o.v.Type.n === 'ObjStm') {
      const d = data(o);
      if (!d) continue;
      const t = d.toString('latin1');
      const n = o.v.N, first = o.v.First;
      const hp = parser(t, 0);
      const pairs = [];
      for (let k = 0; k < n; k++) { const on = hp.val(); const off = hp.val(); pairs.push([on, off]); }
      for (const [on, off] of pairs) {
        if (objs.has(on) && objs.get(on).v !== undefined && !objs.get(on).fromStm) continue;
        const pp = parser(t, first + off);
        objs.set(on, { v: pp.val(), stream: null, fromStm: true });
      }
    }
  }
  const R = (x) => (x && typeof x === 'object' && 'r' in x ? (objs.get(x.r) || {}).v : x);
  const RO = (x) => (x && typeof x === 'object' && 'r' in x ? objs.get(x.r) : null);

  const cmapCache = new Map();
  function cmapOf(fontRef) {
    const key = fontRef && fontRef.r !== undefined ? 'r' + fontRef.r : JSON.stringify(fontRef);
    if (cmapCache.has(key)) return cmapCache.get(key);
    const f = R(fontRef) || {};
    let res = { bytes: 1, map: null };
    if (f.Subtype && f.Subtype.n === 'Type0') res.bytes = 2;
    const tu = RO(f.ToUnicode);
    if (tu) {
      const d = data(tu);
      if (d) {
        const t = d.toString('latin1');
        const map = new Map();
        const cs = /begincodespacerange\s*<([0-9A-Fa-f]+)>/.exec(t);
        if (cs) res.bytes = cs[1].length / 2;
        const hex2str = (h) => { let o = ''; for (let k = 0; k + 3 < h.length + 0; k += 4) o += String.fromCharCode(parseInt(h.substr(k, 4), 16)); if (h.length === 2) o = String.fromCharCode(parseInt(h, 16)); return o; };
        for (const blk of t.matchAll(/beginbfchar([\s\S]*?)endbfchar/g)) {
          for (const e of blk[1].matchAll(/<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]*)>/g)) map.set(parseInt(e[1], 16), hex2str(e[2]));
        }
        for (const blk of t.matchAll(/beginbfrange([\s\S]*?)endbfrange/g)) {
          for (const e of blk[1].matchAll(/<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*(<[0-9A-Fa-f]*>|\[[^\]]*\])/g)) {
            const lo = parseInt(e[1], 16), hi = parseInt(e[2], 16);
            if (e[3][0] === '<') {
              const h = e[3].slice(1, -1);
              const base = parseInt(h.slice(-4) || h, 16);
              const prefix = h.length > 4 ? hex2str(h.slice(0, -4)) : '';
              for (let c = lo; c <= hi && c - lo < 65536; c++) map.set(c, prefix + String.fromCharCode(base + (c - lo)));
            } else {
              const arr = [...e[3].matchAll(/<([0-9A-Fa-f]*)>/g)].map((x) => hex2str(x[1]));
              for (let c = lo; c <= hi; c++) map.set(c, arr[c - lo] || '');
            }
          }
        }
        res.map = map;
      }
    }
    cmapCache.set(key, res);
    return res;
  }
  function decode(str, isHex, font) {
    let bytes;
    if (isHex) { const h = str.length % 2 ? str + '0' : str; bytes = []; for (let k = 0; k < h.length; k += 2) bytes.push(parseInt(h.substr(k, 2), 16)); }
    else { bytes = []; for (let k = 0; k < str.length; k++) bytes.push(str.charCodeAt(k) & 255); }
    const cm = font ? cmapOf(font) : { bytes: 1, map: null };
    let out = '';
    for (let k = 0; k < bytes.length; k += cm.bytes) {
      let code = 0; for (let b = 0; b < cm.bytes; b++) code = code * 256 + (bytes[k + b] || 0);
      if (cm.map && cm.map.has(code)) out += cm.map.get(code);
      else if (cm.bytes === 1) out += String.fromCharCode(code);
      else out += '';
    }
    return out;
  }
  function runContent(text, resources, depth) {
    let out = '';
    const fonts = (R(resources) || {}).Font ? R(R(resources).Font) : {};
    const xobjs = (R(resources) || {}).XObject ? R(R(resources).XObject) : {};
    const p = parser(text, 0);
    let ops = [];
    let font = null, lastY = null;
    for (;;) {
      const save = p.pos();
      const v = p.val();
      if (v === undefined) break;
      if (p.pos() === save) { p.set(save + 1); continue; }
      if (v && typeof v === 'object' && 'k' in v) {
        const op = v.k;
        if (op === 'BI') { const e = text.indexOf('EI', p.pos()); p.set(e < 0 ? text.length : e + 2); ops = []; continue; }
        if (op === 'Tf') { const nm = ops[0] && ops[0].n; font = nm && fonts ? fonts[nm] : null; }
        else if (op === 'Tj' || op === "'" || op === '"') {
          if (op !== 'Tj') out += '\n';
          const a = ops[ops.length - 1];
          if (a && (a.s !== undefined || a.h !== undefined)) out += decode(a.s !== undefined ? a.s : a.h, a.h !== undefined, font);
        } else if (op === 'TJ') {
          const arr = ops[ops.length - 1];
          if (Array.isArray(arr)) for (const el of arr) {
            if (typeof el === 'number') { if (el < -180) out += ' '; }
            else if (el && (el.s !== undefined || el.h !== undefined)) out += decode(el.s !== undefined ? el.s : el.h, el.h !== undefined, font);
          }
        } else if (op === 'Td' || op === 'TD') {
          const ty = ops[1];
          if (typeof ty === 'number' && Math.abs(ty) > 0.5) out += '\n'; else out += ' ';
        } else if (op === 'Tm') {
          const y = ops[5];
          if (lastY !== null && typeof y === 'number' && Math.abs(y - lastY) > 1) out += '\n'; else out += ' ';
          lastY = y;
        } else if (op === 'T*') out += '\n';
        else if (op === 'ET') out += '\n';
        else if (op === 'Do' && depth < 3) {
          const nm = ops[0] && ops[0].n;
          const xo = nm && xobjs ? RO(xobjs[nm]) : null;
          if (xo && xo.v && xo.v.Subtype && xo.v.Subtype.n === 'Form') {
            const d = data(xo);
            if (d) out += runContent(d.toString('latin1'), xo.v.Resources || resources, depth + 1);
          }
        }
        ops = [];
      } else ops.push(v);
    }
    return out;
  }
  // page tree
  let roots = [];
  for (const [id, o] of objs) if (o.v && o.v.Type && o.v.Type.n === 'Pages' && !o.v.Parent) roots.push(id);
  const pages = [];
  function walk(id, inhRes, seen) {
    if (seen.has(id)) return; seen.add(id);
    const o = objs.get(id); if (!o || !o.v) return;
    const res = o.v.Resources || inhRes;
    if (o.v.Type && o.v.Type.n === 'Pages') { for (const k of o.v.Kids || []) if (k && k.r !== undefined) walk(k.r, res, seen); }
    else pages.push({ id, v: o.v, res });
  }
  for (const r of roots) walk(r, null, new Set());
  let txt = '';
  pages.forEach((pg, k) => {
    txt += `\n[[page ${k + 1}]]\n`;
    let cont = pg.v.Contents;
    const list = Array.isArray(R(cont)) ? R(cont) : [cont];
    let all = '';
    for (const c of list) { const o = RO(c); const d = data(o); if (d) all += d.toString('latin1') + '\n'; }
    txt += runContent(all, pg.res, 0).replace(/[ \t]+\n/g, '\n').replace(/\n{3,}/g, '\n\n');
  });
  const out = path.join(OUTDIR, path.basename(file).replace(/\.pdf$/i, '') + '.txt');
  fs.writeFileSync(out, txt);
  console.log(`${file}: ${pages.length} pages, ${txt.length} chars -> ${out}`);
}

for (const f of process.argv.slice(2)) {
  try { extract(f); } catch (e) { console.log(`${f}: ERROR ${e.message}`); }
}
