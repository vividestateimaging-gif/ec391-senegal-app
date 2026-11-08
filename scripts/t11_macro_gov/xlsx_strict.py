"""Minimal reader for .xlsx files saved in "Strict Open XML" format.

openpyxl and calamine cannot open these (TI's CPI2025_Results.xlsx is one). This reads
the cached cell values straight from the workbook XML, using defusedxml for safe parsing.
Returns each sheet as a list of rows (lists), with None for empty cells.
"""
import re
import zipfile

from defusedxml import ElementTree as ET

NS_MAIN = ["http://purl.oclc.org/ooxml/spreadsheetml/main",
           "http://schemas.openxmlformats.org/spreadsheetml/2006/main"]
NS_REL = ["http://purl.oclc.org/ooxml/officeDocument/relationships",
          "http://schemas.openxmlformats.org/officeDocument/2006/relationships"]
NS_PKG = "http://schemas.openxmlformats.org/package/2006/relationships"


def _ns(root):
    m = re.match(r"\{([^}]+)\}", root.tag)
    return m.group(1) if m else ""


def _col_index(ref):
    letters = re.match(r"([A-Z]+)", ref).group(1)
    n = 0
    for ch in letters:
        n = n * 26 + (ord(ch) - 64)
    return n - 1


def _text(el, ns):
    # shared string or inline string: concatenate all <t> descendants
    return "".join(t.text or "" for t in el.iter(f"{{{ns}}}t"))


def read_workbook(path):
    out = {}
    with zipfile.ZipFile(path) as z:
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        ns = _ns(wb)
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        targets = {r.get("Id"): r.get("Target") for r in rels.iter(f"{{{NS_PKG}}}Relationship")}
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            ss = ET.fromstring(z.read("xl/sharedStrings.xml"))
            sns = _ns(ss)
            shared = [_text(si, sns) for si in ss.iter(f"{{{sns}}}si")]
        for sh in wb.iter(f"{{{ns}}}sheet"):
            name = sh.get("name")
            rid = None
            for rel_ns in NS_REL:
                rid = sh.get(f"{{{rel_ns}}}id") or rid
            target = targets[rid]
            target = target.lstrip("/")
            if not target.startswith("xl/"):
                target = "xl/" + target
            root = ET.fromstring(z.read(target))
            sns = _ns(root)
            rows = []
            for row in root.iter(f"{{{sns}}}row"):
                r_idx = int(row.get("r")) - 1
                while len(rows) <= r_idx:
                    rows.append([])
                cells = rows[r_idx]
                for c in row.iter(f"{{{sns}}}c"):
                    ci = _col_index(c.get("r"))
                    t = c.get("t")
                    v = c.find(f"{{{sns}}}v")
                    if t == "s" and v is not None:
                        val = shared[int(v.text)]
                    elif t == "inlineStr":
                        val = _text(c, sns)
                    elif t in ("str", "e"):
                        val = v.text if v is not None else None
                    elif t == "b":
                        val = bool(int(v.text)) if v is not None else None
                    else:
                        val = float(v.text) if v is not None and v.text not in (None, "") else None
                    while len(cells) <= ci:
                        cells.append(None)
                    cells[ci] = val
            out[name] = rows
    return out
