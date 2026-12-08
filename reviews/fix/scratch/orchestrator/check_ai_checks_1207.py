"""F-20261207-7 check: every 'Our take' in the round-2 note is in AI-CHECKS.md word for word, once, inside a
complete template entry, and no earlier line of AI-CHECKS.md was changed or removed."""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
note = (ROOT / "inbox/processed/ai-checks-our-take-2.md").read_text()
ai = (ROOT / "AI-CHECKS.md").read_text()

takes = re.findall(r"^Our take: (.+)$", note, flags=re.M)
print("takes in note:", len(takes))
bad = 0
for i, t in enumerate(takes, 1):
    n = ai.count("- **Our take:** " + t)
    if n != 1:
        bad += 1
        print("TAKE", i, "found", n, "times:", t[:80])

upd = re.search(r"^- \*\*Update Dec 7 \(Cayden\):\*\*.+$", note, flags=re.M).group(0)
print("update line present:", ai.count(upd) == 1)

# every entry after the Dec 7 intro has all template fields
tail = ai.split("The next 25 entries were copied on Dec 7 2026", 1)[1]
entries = re.split(r"^### ", tail, flags=re.M)[1:]
print("entries after intro:", len(entries))
fields = ["Section", "What the AI said or produced", "What was actually true", "How we caught it", "Fix",
          "Caught by", "Our take"]
for e in entries:
    missing = [f for f in fields if f"- **{f}:**" not in e]
    if missing:
        bad += 1
        print("MISSING", missing, "in", e.splitlines()[0][:80])

diff = subprocess.run(["git", "diff", "--numstat", "HEAD", "--", "AI-CHECKS.md"], cwd=ROOT, capture_output=True,
                      text=True).stdout.split()
print("git numstat added/deleted:", diff[:2])
if diff and diff[1] != "0":
    bad += 1
print("PROBLEMS:", bad)
