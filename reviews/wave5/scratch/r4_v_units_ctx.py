"""T5.1 r4: print the paragraph before and the flagged paragraph for a few year-not-stated candidates."""
import re, sys, json
YEAR = re.compile(r"\b(19[5-9]\d|20[0-3]\d)\b")
cands = {"content/s1.md": ["Why the HDI lags income", "177 of 195 worldwide on expected"],
         "content/s2.md": ["Each pillar, with its score", "Trade itself"],
         "content/s4.md": ["share of the world's workers is 4.5"],
         "content/s5.md": ["Backward ranks 42 of 80", "Against the region", "leans the other way", "Refined petroleum is mostly pure backward", "human capital ranks 134"]}
for f, keys in cands.items():
    paras = open(f, encoding="utf-8").read().split("\n\n")
    for k in keys:
        i = [j for j, p in enumerate(paras) if k in p][0]
        heads = [p for p in paras[:i] if p.startswith("#")]
        prev = [p for p in paras[:i] if not p.startswith("[[") and not p.startswith("#")][-1]
        print("=" * 80); print(f, "|", k, "| heading:", heads[-1][:80] if heads else "")
        print("PREV years:", YEAR.findall(prev)[:6], "|", prev[:260].replace("\n", " "))
        print("PARA:", paras[i][:300].replace("\n", " "))
c = json.load(open("charts/s1-enrollment.json"))
print("=" * 80); print("s1-enrollment title:", c["title"], "| subtitle:", c.get("subtitle"), "| x:", c.get("x_label"))
print("note:", (c.get("note") or "")[:400])
for s in c["data"].get("series", [])[:3]:
    print(s.get("name"), s.get("x"), s.get("y"))
