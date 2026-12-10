"""r5_textnums: list sentences with numbers in a page/takeaways file; mark numbers not found in any chart text of the section.
Usage: r5_textnums.py <file> <chart-prefix,...> [all]
Read-only."""
import glob
import json
import os
import re
import sys

ROOT = os.getcwd()
path = sys.argv[1]
prefixes = sys.argv[2].split(",")
show_all = len(sys.argv) > 3 and sys.argv[3] == "all"

blob = []
for p in prefixes:
    for f in glob.glob(os.path.join(ROOT, "charts", p + "*.json")):
        c = json.load(open(f))
        blob.append(json.dumps(c, ensure_ascii=False))
blob = " ".join(blob)
blob_nums = set(re.findall(r"\d[\d,]*\.?\d*", blob))
blob_nums |= {x.replace(",", "") for x in blob_nums}

text = open(path, encoding="utf-8").read()
text = re.sub(r"\[\[chart:[^\]]+\]\]", "", text)
text = re.sub(r"https?://\S+", "", text)
# split into sentences, keep line numbers
out = []
for ln, line in enumerate(text.split("\n"), 1):
    if not re.search(r"\d", line):
        continue
    for sent in re.split(r"(?<=[.!?])\s+(?=[A-Z(\"'])", line):
        if not re.search(r"\d", sent):
            continue
        nums = re.findall(r"\d[\d,]*\.?\d*", sent)
        nums = [n.rstrip(".,") for n in nums]
        novel = [n for n in nums if n not in blob_nums and n.replace(",", "") not in blob_nums and not re.fullmatch(r"(19|20)\d\d", n)]
        if show_all or novel:
            out.append(f"L{ln}: {'[NEW ' + ','.join(novel) + '] ' if novel else ''}{sent.strip()}")
print("\n".join(out))
print(f"-- {len(out)} sentences shown")
