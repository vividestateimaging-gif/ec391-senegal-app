"""Append the honest status of the AfCFTA DESTA depth score (shown on the site as '5 (derived, not an official DESTA value)')."""
import os
import pandas as pd
p = "/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/wave5/scratch/r3_out/results_s7.csv"
d = pd.read_csv(p, dtype=str, keep_default_na=False)
if not ((d["item"] == "AfCFTA DESTA depth score 5 (site's own calculation)").any()):
    d = pd.concat([d, pd.DataFrame([{"section": "s7", "where": "s7-agreements / s7.md 7.2", "item": "AfCFTA DESTA depth score 5 (site's own calculation)", "shown": "5", "derived": "",
                                     "raw_file": "data/raw/desta/desta_version_02_03.csv (content coding) + explanatory_notes_indices_final.pdf", "status": "not re-derived",
                                     "note": "The site labels it derived, not official. DESTA's indices file has no AfCFTA row (checked). The 0-7 count from DESTA's content coding was not recomputed.", "points": 1}])], ignore_index=True)
    d.to_csv(p, index=False)
print(d.status.value_counts().to_dict())
