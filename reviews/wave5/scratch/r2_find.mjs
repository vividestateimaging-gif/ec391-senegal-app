// r2 T5.1 session 3: search an extracted text (r2_pdftext/*.txt, or any text/html file) for regexes, with page numbers.
// Usage: node r2_find.mjs <file> <ctx chars> <regex> [<regex> ...]   (regex is case-insensitive, whitespace collapsed)
import fs from 'fs';
const [file, ctxS, ...res] = process.argv.slice(2);
const ctx = +ctxS || 150;
let t = fs.readFileSync(file, 'utf8');
if (/\.html?$/i.test(file)) t = t.replace(/<script[\s\S]*?<\/script>/gi, ' ').replace(/<style[\s\S]*?<\/style>/gi, ' ').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&#39;/g, "'").replace(/&quot;/g, '"');
// page index
const pages = [];
for (const m of t.matchAll(/\[\[page (\d+)\]\]/g)) pages.push([m.index, +m[1]]);
const flat = t.replace(/\s+/g, ' ');
// map flat offsets back roughly: rebuild page markers in flat text
const fpages = [];
for (const m of flat.matchAll(/\[\[page (\d+)\]\]/g)) fpages.push([m.index, +m[1]]);
const pageAt = (i) => { let p = 0; for (const [o, n] of fpages) { if (o <= i) p = n; else break; } return p; };
for (const r of res) {
  const re = new RegExp(r, 'gi');
  let n = 0;
  for (const m of flat.matchAll(re)) {
    n++;
    if (n > 12) { console.log(`  ... more matches for /${r}/`); break; }
    const s = Math.max(0, m.index - ctx), e = Math.min(flat.length, m.index + m[0].length + ctx);
    console.log(`[/${r}/ p.${pageAt(m.index)}] ...${flat.slice(s, e)}...`);
  }
  if (n === 0) console.log(`[/${r}/] NO MATCH`);
}
