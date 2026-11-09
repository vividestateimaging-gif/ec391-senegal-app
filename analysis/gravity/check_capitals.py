#!/usr/bin/env python3
"""T2.4 round-2 check: which of Senegal's partners truly lack World Bank coordinates?

Background: the T1.2 report (section 8) says 17 Senegal partners have no World Bank coordinates, with Hong Kong
(0.55% of trade) and Israel (0.17%) the largest, and the `notes` column of data/clean/trade_partner_capitals.csv says
for both rows "World Bank entry has no capital or coordinates". The gravity panel kept both, because the clean file's
own latitude and longitude columns are filled for them. This script reads the clean file and the raw World Bank list
it came from and prints (1) the rows flagged "no capital or coordinates" together with what the raw list actually
holds, and (2) the Senegal partners with no coordinates at all and their share of Senegal's 2002-2024 trade.
Evidence for the candidate entry in reviews/ai-checks/T2.4.md. Reads only, writes nothing.
Run from the repo root:  .venv/bin/python analysis/gravity/check_capitals.py
"""
import json
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
caps = pd.read_csv(ROOT / "data" / "clean" / "trade_partner_capitals.csv", keep_default_na=False, dtype=str)
raw = json.loads((ROOT / "data" / "raw" / "worldbank" / "T1.2_wb_country_metadata.json").read_text(encoding="utf-8"))
wb = {c["id"]: c for c in raw[1]}

sen = caps[caps["is_sen_partner"] == "True"].copy()
sen["share"] = sen["share_of_sen_trade_2002_2024_pct"].astype(float)

flagged = sen[sen["notes"].str.contains("no capital or coordinates", case=False)]
print(f"Rows flagged 'no capital or coordinates' in the clean file (Senegal partners): {len(flagged)}")
for r in flagged.itertuples():
    w = wb.get(r.iso3, {})
    print(f"  {r.iso3} {r.wb_name or r.baci_name}: clean lat/lon = ({r.latitude or '-'}, {r.longitude or '-'}), "
          f"raw WB capitalCity = '{w.get('capitalCity', '-')}', raw WB lat/lon = ({w.get('latitude', '-') or '-'}, "
          f"{w.get('longitude', '-') or '-'}), share of Senegal's 2002-2024 trade {r.share:.2f}%")

nocoord = sen[(sen["latitude"] == "") | (sen["longitude"] == "")]
print(f"\nSenegal partners with no coordinates at all: {len(nocoord)}, "
      f"{nocoord['share'].sum():.2f}% of Senegal's 2002-2024 trade")
print(nocoord[["iso3", "baci_name", "share"]].sort_values("share", ascending=False).to_string(index=False))

has_coords_but_flagged = flagged[(flagged["latitude"] != "") & (flagged["longitude"] != "")]
print(f"\nFlagged rows that do have coordinates (the notes text is wrong for these): "
      f"{', '.join(has_coords_but_flagged['iso3'])} = {has_coords_but_flagged['share'].sum():.2f}% of trade")
