"""T5.1 r4 verifier, home page: items not already covered by section checks (1994 low, document facts)."""
import sys, re, os, json, html, hashlib
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
log = L.Log("home")
A = log.add
w, f = L.wdi_wide("NY.GDP.PCAP.KD")
s = w.loc["SEN"].dropna()
A("home s1-income-timeline", "year of lowest real income per person", 1994, int(s.idxmin()), f, tol=0)
A("home s1-income-timeline", "2025 vs 1960 % above", 37, (s[2025] / s[1960] - 1) * 100, f)
above = [y for y in s.index if s[y] > s[1960]]
A("home s1-income-timeline", "first year of the unbroken run above 1960", 2014, int(min(y for y in above if all(s[z] > s[1960] for z in range(y, 2026)))), f, tol=0)
m = L.meta()
A("home country table", "income group", "Lower middle income", m.loc["SEN", "income"], "data/raw/wdi/country_metadata.json")
A("home country table", "capital", "Dakar", m.loc["SEN", "capital"], "data/raw/wdi/country_metadata.json")
def text(p):
    if p.endswith((".html", ".htm", ".txt")):
        raw = open(p, "rb").read().decode("utf-8", "replace")
        raw = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S | re.I)
        return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw)))
    key = hashlib.md5((p + str(os.path.getmtime(p))).encode()).hexdigest()
    cp = os.path.join("reviews/wave5/scratch/r4_v_text", key + ".txt")
    if not os.path.exists(cp):
        import subprocess
        subprocess.run([".venv/bin/python", "reviews/wave5/scratch/r4_v_grep.py", "zzzzqqq", p], capture_output=True, check=False)
    return re.sub(r"\s+", " ", open(cp, encoding="utf-8").read())
def chk(where, claim, fpath, rx):
    t = text(fpath); mm = re.search(rx, t, re.I)
    A(where, claim, "in source", "found" if mm else "not found", os.path.basename(fpath), status="match" if mm else "untraceable",
      note=t[max(0, mm.start() - 120):mm.end() + 120][:260] if mm else "")
    print("OK  " if mm else "MISS", claim, "|", t[max(0, mm.start() - 120):mm.end() + 120][:240] if mm else "")
WB = "data/raw/worldbank/T1.6/wb_senegal_country_overview.html"
TPR = "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf"
chk("home country table", "President Bassirou Diomaye Faye (World Bank overview)", WB, r"Bassirou Diomaye Faye")
chk("home country table", "westernmost point of Africa (World Bank)", WB, r"westernmost")
chk("home country table", "constitution of January 2001 (WTO TPR 2017)", TPR, r"Constitution[^.]{0,120}January 2001|January 2001[^.]{0,120}Constitution")
chk("home country table", "President and a government led by a Prime Minister (WTO TPR 2017)", TPR, r"Prime Minister")
chk("home country table", "French official, Wolof most spoken (World Bank)", "data/raw/worldbank/T1.6/wb_senegal_country_overview.html", r"Wolof")
log.save()
