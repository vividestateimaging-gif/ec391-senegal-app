"""Inventory of saved raw source copies, PDF tooling, and keyword scans (G1.2 upstream, G1.10 elections).
Read-only. Run: .venv/bin/python reviews/wave5/scratch/inventory.py
"""
import os, glob, json, re, importlib

ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"

print("## PDF tooling")
for mod in ("pypdf", "fitz", "pdfminer", "pdfplumber"):
    try:
        importlib.import_module(mod)
        print(f"- {mod}: available")
    except Exception as e:
        print(f"- {mod}: missing ({type(e).__name__})")

print("\n## Raw source folders")
for d in ["bceao", "wto_docs", "wto", "wto_rta", "wto_tariff_profiles", "imf_country_reports", "imf", "worldbank",
          "ecowas", "afcfta_secretariat", "african_union", "us_gov_agoa", "sez_official", "unctad_wir", "desta",
          "unctad_iia", "ansd", "undp_hdr", "ti_cpi", "doing_business", "lpi", "wgi"]:
    p = os.path.join(ROOT, "data/raw", d)
    if not os.path.isdir(p):
        print(f"### {d}: MISSING")
        continue
    files = []
    for root, _, fs in os.walk(p):
        for f in fs:
            rel = os.path.relpath(os.path.join(root, f), p)
            files.append((rel, os.path.getsize(os.path.join(root, f))))
    print(f"### {d} ({len(files)} files)")
    for rel, sz in sorted(files)[:40]:
        print(f"  - {rel} ({sz//1024} KB)")

print("\n## Clean evidence files (line counts)")
for f in ["t16_brief_evidence.csv", "t16_timeline_events.csv", "policy_case_facts.csv", "s9_case_timeline.csv",
          "policy_blocs.csv", "policy_national_bceao.csv", "policy_bits.csv", "policy_agreements.csv"]:
    p = os.path.join(ROOT, "data/clean", f)
    if os.path.exists(p):
        with open(p, encoding="utf-8", errors="replace") as fh:
            n = sum(1 for _ in fh)
        print(f"- {f}: {n} lines, {os.path.getsize(p)//1024} KB")
    else:
        print(f"- {f}: MISSING")

print("\n## G1.2: sentences that call Senegal upstream (content + chart text)")
texts = []
for f in sorted(glob.glob(os.path.join(ROOT, "content", "*.md"))):
    texts.append((os.path.relpath(f, ROOT), open(f).read()))
for f in sorted(glob.glob(os.path.join(ROOT, "analysis", "*", "takeaways.md"))):
    texts.append((os.path.relpath(f, ROOT), open(f).read()))
for f in sorted(glob.glob(os.path.join(ROOT, "charts", "*.json"))):
    c = json.load(open(f))
    t = " ".join(str(c.get(k) or "") for k in ("title", "subtitle", "note", "takeaway"))
    if c.get("type") == "table":
        for r in c.get("data", {}).get("rows", []):
            t += " " + " ".join(str(x) for x in r)
    texts.append((os.path.relpath(f, ROOT), t))
hits = 0
for label, t in texts:
    for m in re.finditer(r"[^.]*\bupstream\b[^.]*\.", t, re.I):
        s = m.group(0).strip()
        if re.search(r"Senegal[^.]{0,40}\b(is|sits|leans|lies)\s+upstream", s, re.I) and not re.search(r"\b(not|never|would|whether|or downstream)\b", s, re.I):
            print(f"- {label}: {s[:220]}")
            hits += 1
print(f"(upstream positive-claim hits: {hits})")

print("\n## G1.10: election words in content, takeaways and charts")
pat = re.compile(r"\b(election|elections|elected|vote|votes|ballot|parliament|legislative|coalition|PASTEF|Sonko|Macky|runoff|turnout)\b", re.I)
for label, t in texts:
    for m in pat.finditer(t):
        a = max(0, m.start() - 90); b = min(len(t), m.end() + 90)
        print(f"- {label}: ...{t[a:b].replace(chr(10),' ')}...")
print("(election scan done)")
