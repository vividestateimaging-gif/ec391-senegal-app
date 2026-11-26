"""F-20261125-15 scratch: prove the content/s7.md edit is a paragraph split and nothing else.

Compares the working copy with git HEAD's copy:
  1. the two texts are identical once every run of whitespace is collapsed to one space (no word, number, link or
     punctuation changed),
  2. the only raw change is one single space that became a blank line (one paragraph break added),
  3. the number tokens, chart ids and links are the same, in the same order,
and prints the two paragraphs around the split with their line numbers.
Run: .venv/bin/python -I reviews/fix/scratch/F-20261125-15/page_split_check.py
Writes nothing.
"""
import difflib
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
PAGE = "content/s7.md"
head = subprocess.run(["git", "show", f"HEAD:{PAGE}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
new = (ROOT / PAGE).read_text(encoding="utf-8")
NUMBER = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")
CHART_ID = re.compile(r"\b(?:s[1-79]|gravity|home)-[a-z0-9-]+\b")
LINK = re.compile(r"\]\(([^)]*)\)")

fails = 0


def check(ok: bool, label: str) -> None:
    global fails
    print(("PASS " if ok else "FAIL ") + label)
    fails += not ok


check(re.sub(r"\s+", " ", head) == re.sub(r"\s+", " ", new), "same text once whitespace is collapsed")
ops = [op for op in difflib.SequenceMatcher(None, head, new, autojunk=False).get_opcodes() if op[0] != "equal"]
desc = [(tag, repr(head[i1:i2]), repr(new[j1:j2])) for tag, i1, i2, j1, j2 in ops]
print(f"raw character changes: {desc}")
check(len(ops) == 1 and ops[0][0] in ("replace", "insert") and head[ops[0][1]:ops[0][2]] in (" ", "")
      and new[ops[0][3]:ops[0][4]].strip() == "" and new[ops[0][3]:ops[0][4]].count("\n") >= 1,
      "the only raw change turns a space into a paragraph break")
for name, rx in (("number tokens", NUMBER), ("chart ids", CHART_ID), ("link targets", LINK)):
    a, b = rx.findall(head), rx.findall(new)
    check(a == b, f"{name} unchanged ({len(a)} in HEAD, {len(b)} now, same order)")
hl, nl = head.splitlines(), new.splitlines()
print(f"lines: {len(hl)} in HEAD, {len(nl)} now (+{len(nl) - len(hl)})")

pos = ops[0][3] if ops else 0
line_no = new[:pos].count("\n") + 1
for i in range(line_no - 1, min(line_no + 3, len(nl))):
    print(f"  {i + 1}: {nl[i][:150]}{' ...' if len(nl[i]) > 150 else ''}")
print(f"{fails} failure(s)")
sys.exit(1 if fails else 0)
