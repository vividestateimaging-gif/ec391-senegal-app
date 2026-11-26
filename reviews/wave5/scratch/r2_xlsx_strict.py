"""r2: my own reader for Strict Open XML xlsx files (openpyxl cannot open them). Returns cached cell values."""
import zipfile, re
import defusedxml.ElementTree as ET  # safe parser for downloaded files
import pandas as pd


def _ns(tag):
    return tag.split('}')[1] if '}' in tag else tag


def col_index(ref):
    letters = re.match(r'([A-Z]+)', ref).group(1)
    n = 0
    for ch in letters:
        n = n * 26 + (ord(ch) - 64)
    return n - 1


def sheets(path):
    z = zipfile.ZipFile(path)
    wb = ET.fromstring(z.read('xl/workbook.xml'))
    rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
    rmap = {r.attrib['Id']: r.attrib['Target'] for r in rels}
    out = {}
    for el in wb.iter():
        if _ns(el.tag) == 'sheet':
            rid = [v for k, v in el.attrib.items() if k.endswith('}id')][0]
            tgt = rmap[rid]
            tgt = tgt.lstrip('/')
            if not tgt.startswith('xl/'):
                tgt = 'xl/' + tgt
            out[el.attrib['name']] = tgt
    return out


def read_sheet(path, name):
    z = zipfile.ZipFile(path)
    ss = []
    if 'xl/sharedStrings.xml' in z.namelist():
        root = ET.fromstring(z.read('xl/sharedStrings.xml'))
        for si in root:
            ss.append(''.join(t.text or '' for t in si.iter() if _ns(t.tag) == 't'))
    target = sheets(path)[name]
    root = ET.fromstring(z.read(target))
    rows = []
    for row in root.iter():
        if _ns(row.tag) != 'row':
            continue
        vals = {}
        for c in row:
            if _ns(c.tag) != 'c':
                continue
            ref = c.attrib.get('r'); t = c.attrib.get('t')
            v = None
            for ch in c:
                if _ns(ch.tag) == 'v':
                    v = ch.text
                elif _ns(ch.tag) == 'is':
                    v = ''.join(tt.text or '' for tt in ch.iter() if _ns(tt.tag) == 't')
            if v is not None and t == 's':
                v = ss[int(v)]
            elif v is not None and t not in ('str', 'inlineStr', 's', 'b', 'e'):
                try:
                    v = float(v)
                except ValueError:
                    pass
            vals[col_index(ref)] = v
        if vals:
            mx = max(vals)
            rows.append([vals.get(i) for i in range(mx + 1)])
    return rows


def sheet_df(path, name, header_row):
    rows = read_sheet(path, name)
    hdr = rows[header_row]
    body = rows[header_row + 1:]
    w = len(hdr)
    body = [r + [None] * (w - len(r)) if len(r) < w else r[:w] for r in body]
    return pd.DataFrame(body, columns=[str(h).strip() if h is not None else f'c{i}' for i, h in enumerate(hdr)])
