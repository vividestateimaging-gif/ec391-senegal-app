"""r5_cited_nums: for each line of a page, check that every number appears in the charts cited on that line
(as text in title/subtitle/takeaway/note/rank/rows, or as a data value equal after rounding to the shown decimals).
Usage: .venv/bin/python -I reviews/wave6/scratch/r5_cited_nums.py <md file> [json-out-name]
Prints numbers not found; writes rows (one per line with numbers) to r5_out_<name>.json if a name is given."""
import glob
import json
import os
import re
import sys

ROOT = os.getcwd()
CH = {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(os.path.join(ROOT, "charts", "*.json"))}


def flat_vals(o, out):
    if isinstance(o, dict):
        for v in o.values():
            flat_vals(v, out)
    elif isinstance(o, list):
        for v in o:
            flat_vals(v, out)
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        out.append(float(o))
    elif isinstance(o, str):
        for m in re.findall(r"-?\d[\d,]*\.?\d*", o):
            try:
                out.append(float(m.replace(",", "")))
            except ValueError:
                pass
    return out


def found(numtxt, charts):
    txt = numtxt.replace(",", "")
    try:
        val = float(txt)
    except ValueError:
        return True
    dec = len(txt.split(".")[1]) if "." in txt else 0
    for cid in charts:
        c = CH.get(cid)
        if c is None:
            continue
        blob = json.dumps(c, ensure_ascii=False)
        if re.search(r"(?<![\d.])" + re.escape(numtxt) + r"(?![\d])", blob) or re.search(r"(?<![\d.])" + re.escape(txt) + r"(?![\d])", blob):
            return True
        for v in flat_vals(c, []):
            for cand in (v, -v, 100 * v):
                if abs(round(cand, dec) - val) < 1e-9 or abs(round(cand, dec) + val) < 1e-9:
                    return True
    return False


def main():
    path = sys.argv[1]
    name = sys.argv[2] if len(sys.argv) > 2 else None
    fallback = sys.argv[3].split(",") if len(sys.argv) > 3 else []
    rows = []
    miss_all = []
    text = open(path, encoding="utf-8").read()
    for ln, line in enumerate(text.split("\n"), 1):
        if not re.search(r"\d", line):
            continue
        cited = [c for c in re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)+", line) if c in CH]
        if re.match(r"#+ \d+\. ", line):
            continue  # numbered heading
        if not cited and line.startswith("|"):
            cited = fallback  # table rows inherit the chart cited in the table header
        clean = re.sub(r"\[\[chart:[^\]]+\]\]|https?://\S+|\([a-z0-9]+(?:-[a-z0-9]+)+(?:, [a-z0-9]+(?:-[a-z0-9]+)+)*\)", " ", line)
        clean = re.sub(r"[a-z0-9]+(?:-[a-z0-9]+)+", " ", clean)
        nums = [n.rstrip(".,") for n in re.findall(r"-?\d[\d,]*\.?\d*", clean)]
        nums = [n for n in nums if not re.fullmatch(r"(19|20)\d\d", n) and n not in ("1",)]
        if not nums:
            continue
        miss = [n for n in nums if not found(n, cited)]
        rows.append({"where": f"{os.path.basename(path)} L{ln}", "shown": ", ".join(nums[:40]), "derived": ("all found in cited charts " + ", ".join(cited)) if not miss else f"not found in cited charts {cited}: {miss}",
                     "raw": "charts cited on the line (each re-derived in its section block)", "status": "match" if not miss else "check", "note": line.strip()[:160]})
        if miss:
            miss_all.append((ln, miss, cited, line.strip()[:200]))
    for ln, miss, cited, l in miss_all:
        print(f"L{ln}: MISSING {miss} | cited {cited}\n      {l}")
    print(f"-- {len(rows)} lines with numbers, {len(miss_all)} with numbers not found in cited charts")
    if name:
        json.dump(rows, open(os.path.join(ROOT, "reviews", "wave6", "scratch", f"r5_out_{name}.json"), "w"), indent=1, ensure_ascii=False)


main()
