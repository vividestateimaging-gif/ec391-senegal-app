"""Orchestrator round Nov 30 01:32: record results of F-20261129-5, -6, -7."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
DONE = {
    "F-20261129-5": " Done Nov 30 (attempt 2, resumed). Sentence crediting BCEAO Mar 2026 with the first LNG shipment deleted. E12 now cites BCEAO 2024 BoP report, ANSD May 2026 BMSCE (new source ANSD-BMSCE2605, LNG line quoted) and World Bank CPF. BCEAO Mar 2026 and WB Jun 2024 dropped from E12. t16_timeline_events.csv E12 row and its MANIFEST row (new sha256, CRLF kept) updated. 'close to' in s9-fiscal-balance, s9-debt names the IMF analytical group (DataMapper SSA). Watch table right after the verdict. Notes 1348/1410/1429, oil-destinations takeaway 553. s1 and s9 run_all byte-identical twice, s9 check_numbers all passed, check_content/check_cited_numbers/find_internal_ids clean, validator 146/146. AI-check candidates in reviews/ai-checks/F-20261129-5.md: the BCEAO Mar 2026 report DOES state the LNG shipment start (PDF p.44 para 112), so G3.1's premise was wrong. Cayden may restore the sentence.",
    "F-20261129-6": " Done Nov 30 (attempt 2, resumed). DESTA wording (list of treaties entry 367_1, raw CSV line 603, carried into policy_agreements.csv) in content/gravity.md, gravity-coefficients note, takeaways.md and dummies.json. gravity.py reads the year from clean data. No coefficient changed (gravity_panel.csv byte-identical). CI sentence and label fields gone from gravity-peer-distance-elasticity. Coefficients note 3,305 to 1,494 chars. s5 text gives 2022 and 2023 (PWT). gravity.py and s5 run_all byte-identical twice, s5 check_numbers 0 failed, checks clean, validator 144/144 at the time. AI-check candidates in reviews/ai-checks/F-20261129-6.md. The 2026-11-28 AI-CHECKS.md entry still says no DESTA withdrawal file exists and needs an update line in Cayden's words.",
    "F-20261129-7": " Done Nov 30 (attempt 2, resumed). s4-rca-heatmap carries data.text, data.text_frames and data.z_cap=5 (z and frames stay capped for colour), documented in charts/SCHEMA.md, note counts the 16 capped cells. New s4-top5-rca-hs4 and s4-rca-shift-hs4 (analysis/s4/rca_hs4.py, HS 4 ranks among the 15 West African economies only, stated) placed in content/s4.md 4.1 and 4.2. 2023 added to the 4.5 and 0.84 ratios. Labour note 1,478 chars, chapter-detail takeaway 531. run_all deterministic twice (24 outputs), verify_outputs 0 problems, checks clean, validator 146/146. home.md line 74 still lacks the year for 4.5 and 0.84 (F-20261129-10). Data request: BACI HS 4 for all exporters for world ranks (optional). AI-check candidates in reviews/ai-checks/F-20261129-7.md.",
}
for t in q["tasks"]:
    if t["id"] in DONE and t["status"] == "running":
        t["status"] = "done"
        t["notes"] += DONE[t["id"]]
    if t["id"] == "F-20261129-11":
        if "data.text_frames" not in t["notes"]:
            t["notes"] += " Heatmap true values (from F-20261129-7): data.text (opening year 2023), data.text_frames (same keys as data.frames), data.z_cap = 5. Until this lands, the heatmap note says each cell prints the true RCA but the app still prints the capped z."
QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(t["id"], t["status"], t["attempts"]) for t in q["tasks"] if t["id"].startswith("F-20261129")])
