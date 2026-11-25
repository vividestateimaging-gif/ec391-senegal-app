"""Minimal reader for Strict Open XML (and normal) xlsx files: sheet name -> list of row lists (cached values).
My own code, independent of the project's scripts/t11_macro_gov/xlsx_strict.py. Read-only."""
import re, sys, zipfile
import xml.etree.ElementTree as ET


def _col(ref):
    letters = re.match(r'([A-Z]+)', ref).group(1)
    n = 0
    for ch in letters:
        n = n * 26 + ord(ch) - 64
    return n - 1


def read(path, want=None):
    z = zipfile.ZipFile(path)
    wb = ET.fromstring(z.read('xl/workbook.xml'))
    rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
    rmap = {r.get('Id'): r.get('Target') for r in rels.findall('{*}Relationship')}
    ss = []
    if 'xl/sharedStrings.xml' in z.namelist():
        for si in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('{*}si'):
            ss.append(''.join(t.text or '' for t in si.iter() if t.tag.endswith('}t')))
    out = {}
    for sh in wb.find('{*}sheets').findall('{*}sheet'):
        name = sh.get('name')
        if want and name not in want:
            continue
        rid = [v for k, v in sh.attrib.items() if k.endswith('}id')][0]
        tgt = rmap[rid]
        tgt = tgt.lstrip('/')
        if not tgt.startswith('xl/'):
            tgt = 'xl/' + tgt
        root = ET.fromstring(z.read(tgt))
        rows = []
        for row in root.iter():
            if not row.tag.endswith('}row'):
                continue
            vals = {}
            for c in row.findall('{*}c'):
                t = c.get('t')
                v = c.find('{*}v')
                if t == 'inlineStr':
                    val = ''.join(x.text or '' for x in c.iter() if x.tag.endswith('}t'))
                elif v is None:
                    continue
                elif t == 's':
                    val = ss[int(v.text)]
                elif t in ('str', 'b', 'e'):
                    val = v.text
                else:
                    try:
                        val = float(v.text)
                    except Exception:
                        val = v.text
                vals[_col(c.get('r'))] = val
            if vals:
                rows.append([vals.get(i) for i in range(max(vals) + 1)])
        out[name] = rows
    return out


if __name__ == '__main__':
    d = read(sys.argv[1])
    for k, v in d.items():
        print('SHEET', repr(k), len(v), 'rows')
        for r in v[:int(sys.argv[2]) if len(sys.argv) > 2 else 4]:
            print('   ', r[:16])
