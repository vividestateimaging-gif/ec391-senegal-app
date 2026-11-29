"""Show what a reader meets first on a page, using the app's own split rules. Read-only.

Usage: .venv/bin/python reviews/fix/scratch/F-20261126-10/page_opening.py content/s6.md
Mirrors app/src/lib/pageText.ts: parsePageText drops the leading "# " title line, and splitIntro cuts the body
at its first line starting "# " or "## ". The intro shows before the From class box (PageBlockView in
app/src/components/PageParts.tsx), the rest after it. Prints the intro's blocks, then the first blocks after the
From class box, up to and including the first chart placement, and the first chart placed on the page.
"""

import re
import sys
from pathlib import Path

TITLE = re.compile(r"^#\s+(.+?)\s*#*\s*$")
FIRST_HEADING = re.compile(r"^#{1,2}\s", re.M)
EMBED = re.compile(r"^[ \t]*\[\[chart:([A-Za-z0-9._-]+)\]\][ \t]*$")


def blocks(text):
    return [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]


def main(path):
    lines = Path(path).read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
    first = next(i for i, line in enumerate(lines) if line.strip())
    if TITLE.match(lines[first].strip()):
        print("title line (shown as the page h1):", lines[first].strip())
        del lines[first]
    body = "\n".join(lines)
    m = FIRST_HEADING.search(body)
    intro, rest = (body[:m.start()], body[m.start():]) if m else ("", body)
    print("\nINTRO, before the From class box:")
    for b in blocks(intro):
        print("  [%d chars] %s" % (len(b), b[:110]))
    print("\n(From class box)\n\nAFTER IT:")
    for b in blocks(rest):
        print("  " + b[:110])
        if EMBED.match(b):
            break
    placed = [EMBED.match(b).group(1) for b in blocks(body) if EMBED.match(b)]
    print("\nfirst chart on the page:", placed[0] if placed else None)
    print("last chart on the page:", placed[-1] if placed else None)
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
