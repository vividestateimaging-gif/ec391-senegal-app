"""Print-only look at the saved IMF Press Release No. 04/78 page (nothing is written).

Strips the HTML the same way scripts/t16_profile_data.py does (raw_text: drop scripts and styles, drop tags,
unescape entities), so the quotes chosen for timeline event E04 are the ones the builder will check.

Run: .venv/bin/python -I analysis/s1/explore_imf_pr0478.py   (-I because it reads a downloaded page)
"""
from __future__ import annotations

import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
PAGE = ROOT / "data/raw/imf/press-releases/pr0478_2004-04-19_senegal-hipc-completion-point.html"


def main() -> int:
    s = PAGE.read_text(encoding="utf-8", errors="replace")
    s = re.sub(r"(?is)<script.*?</script>|<style.*?</style>", " ", s)
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    txt = html.unescape(s)
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in txt.splitlines()]
    lines = [ln for ln in lines if ln]
    print(f"{PAGE.relative_to(ROOT)}: {PAGE.stat().st_size} bytes, {len(lines)} non-empty text lines")
    for ln in lines:
        print(ln)
    return 0


if __name__ == "__main__":
    sys.exit(main())
