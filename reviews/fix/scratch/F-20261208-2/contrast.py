"""WCAG 2 contrast of the data dictionary badges (F-20261208-2). Standard library only.

Usage (from the repo root): .venv/bin/python -I reviews/fix/scratch/F-20261208-2/contrast.py
"""


def lum(hex_color):
    rgb = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def ratio(fg, bg):
    a, b = sorted((lum(fg), lum(bg)), reverse=True)
    return (a + 0.05) / (b + 0.05)


PAIRS = {
    "official-text (new): --warn-ink on --warn-bg": ("#6b4a00", "#fff6d6"),
    "not-cleared and dropped: --ink-3 on --tint": ("#5f5e59", "#f4f3ef"),
    "approved: --accent on --accent-wash": ("#006b32", "#eef6f0"),
}
for name, (fg, bg) in PAIRS.items():
    r = ratio(fg, bg)
    print(f"{name}: {r:.2f}:1 {'passes' if r >= 4.5 else 'FAILS'} AA for small text")
