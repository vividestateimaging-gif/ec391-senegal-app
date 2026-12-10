"""Drop cached ANSD parses for bulletins 2025_01..2026_09 (my own cache file) so they are re-parsed with the new LNG label."""
import json
import os

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "r5_ansd_rows.json")
c = json.load(open(p))
drop = [k for k in c if k >= "bmsce_2025_01.pdf"]
for k in drop:
    del c[k]
json.dump(c, open(p, "w"), indent=0)
print("dropped", len(drop), "kept", len(c))
