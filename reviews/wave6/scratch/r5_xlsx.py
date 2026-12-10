"""r5_xlsx: minimal independent XLSX sheet reader (zip + XML), namespace-agnostic so it also reads
Strict Open XML workbooks that openpyxl cannot open. Uses defusedxml for parsing."""
import re
import zipfile

import defusedxml.ElementTree as ET


def col_index(ref):
    letters = re.match(r"([A-Z]+)", ref).group(1)
    n = 0
    for ch in letters:
        n = n * 26 + (ord(ch) - 64)
    return n - 1


def _ns(root):
    m = re.match(r"\{([^}]+)\}", root.tag)
    return m.group(1) if m else ""


def sheet_map(path):
    """name -> sheet xml path"""
    z = zipfile.ZipFile(path)
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    ns = _ns(wb)
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    rmap = {r.get("Id"): r.get("Target") for r in rels}
    out = {}
    for s in wb.iter("{%s}sheet" % ns):
        rid = [v for k, v in s.attrib.items() if k.endswith("}id")][0]
        tgt = rmap[rid]
        out[s.get("name")] = "xl/" + tgt.lstrip("/").replace("xl/", "")
    return out


def read_sheet(path, sheet):
    z = zipfile.ZipFile(path)
    if not sheet.startswith("xl/"):
        sheet = sheet_map(path)[sheet]
    ss = []
    if "xl/sharedStrings.xml" in z.namelist():
        root = ET.fromstring(z.read("xl/sharedStrings.xml"))
        ns = _ns(root)
        for si in root.findall("{%s}si" % ns):
            ss.append("".join(t.text or "" for t in si.iter("{%s}t" % ns)))
    root = ET.fromstring(z.read(sheet))
    ns = _ns(root)
    rows = []
    for r in root.iter("{%s}row" % ns):
        row = {}
        for c in r.findall("{%s}c" % ns):
            ref = c.get("r")
            t = c.get("t")
            v = c.find("{%s}v" % ns)
            if t == "s" and v is not None:
                val = ss[int(v.text)]
            elif t == "inlineStr":
                val = "".join(x.text or "" for x in c.iter("{%s}t" % ns))
            elif v is not None:
                try:
                    val = float(v.text)
                except ValueError:
                    val = v.text
            else:
                val = None
            row[col_index(ref)] = val
        if row:
            mx = max(row)
            rows.append([row.get(i) for i in range(mx + 1)])
        else:
            rows.append([])
    return rows
