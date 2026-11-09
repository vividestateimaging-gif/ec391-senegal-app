"""D-ANSD helper: print the paragraphs of a .docx file (stdlib only).

Usage:
    .venv/bin/python -I scripts/D-ANSD/read_docx.py data/raw/ansd/ansd_methodo_bmsce.docx
"""
import re
import sys
import zipfile

from defusedxml import ElementTree as ET  # the docx is an untrusted download

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def main(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml")
    root = ET.fromstring(xml)
    for p in root.iter(W + "p"):
        text = "".join(t.text or "" for t in p.iter(W + "t"))
        text = re.sub(r"\s+", " ", text).strip()
        if text:
            print(text)


if __name__ == "__main__":
    main(sys.argv[1])
