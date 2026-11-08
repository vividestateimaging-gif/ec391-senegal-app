#!/usr/bin/env python3
"""T1.2: build config/product_groups.csv (HS2 chapter -> standard groupings + project broad groups).

Inputs (all saved raw files, see data/manifest/T1.2.csv):
  data/raw/comtrade/T1.2_comtrade_reference_H2.json        UN Comtrade HS 2002 code list (chapter names)
  data/raw/wco/T1.2_wco_hs2002_nomenclature_table.html     WCO HS 2002 nomenclature table (section of each chapter)
  data/raw/wits/T1.2_wits_ProductMetadataforSector.xlsx    WITS "HS 1988/92 Sector" product groups (16 groups)
  data/raw/unctadstat_t12/T1.2_unctadstat_DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf
      UNCTADstat product groups (SITC Rev. 3). Used as the concept for the commodity vs manufacture split.
      The HS2 version of it below is our own approximation, coded by hand, with exceptions listed in the notes.

Usage: python3 -I build_product_groups.py REPO_ROOT
Outputs: config/product_groups.csv, config/product_groups_fish_hs.csv
"""
import html
import json
import os
import re
import sys

import pandas as pd

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
RAW = os.path.join(ROOT, "data", "raw")

# ---------- 1. HS 2002 chapter names (UN Comtrade H2 reference) ----------
ref = json.load(open(os.path.join(RAW, "comtrade", "T1.2_comtrade_reference_H2.json")))["results"]
code_names = {r["id"]: re.sub(r"^\S+\s+-\s+", "", r["text"]).strip() for r in ref}
chapters = sorted(c for c in code_names if len(c) == 2 and c.isdigit() and c not in ("77", "98", "99"))

# ---------- 2. HS sections (WCO HS 2002 table) ----------
s = open(os.path.join(RAW, "wco", "T1.2_wco_hs2002_nomenclature_table.html"), encoding="utf-8", errors="replace").read()
t = re.sub(r"<script.*?</script>|<style.*?</style>", "", s, flags=re.S)
lines = [ln.strip() for ln in html.unescape(re.sub(r"<[^>]+>", "\n", t)).split("\n") if ln.strip()]
section_of, section_title, sec = {}, {}, None
i = 0
while i < len(lines):
    m = re.match(r"^SECTION\s+([IVXL]+)$", lines[i])
    if m:
        sec = m.group(1)
        section_title[sec] = lines[i + 1]
        i += 2
        continue
    if sec and re.match(r"^\d{1,2}$", lines[i]):
        section_of[lines[i].zfill(2)] = sec
        i += 2
        continue
    i += 1
assert len(section_title) == 21, section_title


def sentence_case(x):
    x = x.capitalize()
    return x


# ---------- 3. WITS sector groups ----------
w = pd.read_excel(os.path.join(RAW, "wits", "T1.2_wits_ProductMetadataforSector.xlsx"), dtype={"ProductCode": str})
w = w[(w["NomenclatureCode"] == "H0") & (w["ProductCode"].str.len() <= 2)].copy()
w["hs2"] = w["ProductCode"].str.zfill(2)
wits_code = dict(zip(w["hs2"], w["ProductGroup"]))
wits_name = dict(zip(w["hs2"], w["ProductGroupDescription"]))


# ---------- 4. Project broad groups (task T1.2 list) ----------
def rng(a, b):
    return [f"{x:02d}" for x in range(a, b + 1)]


broad = {}
def put(codes, group, sub):
    for c in codes:
        broad[c] = (group, sub)

put(["01", "02", "04", "05"], "Agriculture and food", "Animal products")
put(["03"], "Fish", "Fish, crustaceans and molluscs")
put(rng(6, 14), "Agriculture and food", "Vegetable products")
put(["15"], "Agriculture and food", "Animal and vegetable fats and oils")
put(rng(16, 24), "Agriculture and food", "Processed food, beverages and tobacco")
put(["25"], "Fuels and mining", "Salt, stone, sulphur, lime and cement")
put(["26"], "Fuels and mining", "Ores, slag and ash")
put(["27"], "Fuels and mining", "Mineral fuels and oils")
put(["71"], "Fuels and mining", "Precious stones and metals (mostly gold)")
put(["28", "29"], "Chemicals", "Inorganic and organic chemicals")
put(["30"], "Chemicals", "Pharmaceutical products")
put(["31"], "Chemicals", "Fertilisers")
put(rng(32, 38), "Chemicals", "Other chemical products")
put(["39", "40"], "Manufacturing", "Plastics and rubber")
put(rng(41, 43), "Manufacturing", "Hides, leather and furskins")
put(rng(44, 49), "Manufacturing", "Wood, pulp, paper and printing")
put(rng(50, 63), "Manufacturing", "Textiles and clothing")
put(rng(64, 67), "Manufacturing", "Footwear and headgear")
put(rng(68, 70), "Manufacturing", "Stone, ceramic and glass articles")
put(rng(72, 83), "Manufacturing", "Base metals and articles")
put(["84", "85"], "Manufacturing", "Machinery and electrical equipment")
put(rng(86, 89), "Manufacturing", "Transport equipment")
put(rng(90, 92), "Manufacturing", "Instruments, clocks and musical instruments")
put(["93"], "Manufacturing", "Arms and ammunition")
put(rng(94, 96), "Manufacturing", "Miscellaneous manufactured articles")
put(["97"], "Other", "Works of art and antiques")

# ---------- 5. UNCTADstat SITC groups, approximated at HS2 (our mapping) ----------
unctad = {}
for c in chapters:
    unctad[c] = "Manufactured goods (SITC 5 to 8 less 667 and 68)"
for c in ["01", "02", "03", "04", "07", "08", "09", "10", "11", "12", "15"] + rng(16, 24):
    unctad[c] = "All food items (SITC 0 + 1 + 22 + 4)"
for c in ["05", "06", "13", "14", "47"]:
    unctad[c] = "Agricultural raw materials (SITC 2 less 22, 27 and 28)"
for c in ["25", "26"] + rng(74, 81):
    unctad[c] = "Ores and metals (SITC 27 + 28 + 68)"
unctad["27"] = "Fuels (SITC 3)"
unctad["71"] = "Pearls, precious stones and non-monetary gold (SITC 667 + 971)"
commodity = {c: ("Manufactures" if unctad[c].startswith("Manufactured") else "Primary commodities") for c in chapters}

notes = {
    "03": "Fish group at HS2 covers chapter 03 only. Prepared fish (1604, 1605), fish oil (1504) and fishmeal (230120) sit in chapters 16, 15 and 23. See config/product_groups_fish_hs.csv.",
    "12": "Includes groundnuts (1202). Seeds for sowing and medicinal plants in this chapter are agricultural raw materials in SITC.",
    "15": "Includes fish oils (1504). Groundnut oil is 1508.",
    "16": "Mixes prepared meat (1601-1603) with prepared fish and seafood (1604-1605).",
    "23": "Includes fishmeal (230120) and oilcake (2305 groundnut oilcake).",
    "25": "Includes cement (2523), which SITC counts as a manufacture (SITC 661). Natural calcium phosphates are 2510.",
    "28": "Includes phosphoric acid (2809).",
    "40": "Natural rubber (4001) is an agricultural raw material in SITC.",
    "41": "Raw hides and skins (4101-4103) are agricultural raw materials in SITC.",
    "44": "Logs and rough wood (4401-4404) are agricultural raw materials in SITC.",
    "52": "Raw cotton (5201-5203) is an agricultural raw material in SITC. Chapters 50 to 53 mix raw fibres with yarn and fabric.",
    "71": "WITS puts chapters 68-71 in Stone and Glass. We follow UNCTAD (SITC 667 + 971) and count precious stones and non-monetary gold (7108) as primary commodities. Jewellery (7113-7117) is a manufacture in SITC.",
    "72": "Iron and steel are manufactures in SITC (division 67).",
    "74": "Chapters 74 to 81 are non-ferrous metals (SITC 68, ores and metals). Their articles (for example 7615) are manufactures in SITC.",
}

rows = []
for c in chapters:
    if c not in broad:
        raise SystemExit(f"chapter {c} has no broad group")
    sec = section_of[c]
    rows.append(dict(
        hs2=c,
        hs2_name=code_names[c],
        hs_section=sec,
        hs_section_name=sentence_case(section_title[sec]),
        wits_sector_code=wits_code[c],
        wits_sector=wits_name[c],
        unctad_group_hs2_approx=unctad[c],
        commodity_or_manufacture=commodity[c],
        broad_group=broad[c][0],
        sub_group=broad[c][1],
        notes=notes.get(c, ""),
    ))
out = pd.DataFrame(rows)
assert len(out) == 96 and out["hs2"].is_unique
out.to_csv(os.path.join(ROOT, "config", "product_groups.csv"), index=False)

# ---------- 6. Fish-related HS codes outside chapter 03 (helper for the fisheries story) ----------
fish = [("03", "chapter", "All of chapter 03"),
        ("1504", "heading", "Fish oils and fats, outside chapter 03"),
        ("1604", "heading", "Prepared or preserved fish, for example canned tuna, outside chapter 03"),
        ("1605", "heading", "Prepared or preserved crustaceans and molluscs, outside chapter 03"),
        ("230120", "subheading", "Fishmeal (flours, meals and pellets of fish or crustaceans), outside chapter 03")]
fdf = pd.DataFrame([dict(hs_code=k, level=lvl, hs_name=code_names[k], why=why) for k, lvl, why in fish])
fdf.to_csv(os.path.join(ROOT, "config", "product_groups_fish_hs.csv"), index=False)
print(out.groupby(["broad_group"]).hs2.agg(["count", "min", "max"]).to_string())
print(out.groupby(["commodity_or_manufacture"]).hs2.count().to_string())
print(fdf.to_string())
