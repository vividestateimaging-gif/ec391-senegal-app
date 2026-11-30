"""Orchestrator round Nov 30 06:33, end: mark F-20261129-8 and -9 done, pass the s6 app notes to F-20261129-11."""
import json
from pathlib import Path

QP = Path(__file__).resolve().parents[4] / "queue" / "queue.json"
q = json.loads(QP.read_text())
by_id = {t["id"]: t for t in q["tasks"]}

t = by_id["F-20261129-8"]
t["status"] = "done"
t["notes"] = (
    "Done Nov 30 (attempt 2, resumed from progress file). All 5 items met. Code 736 mapped to SDN, only the 176 Sudan rows of "
    "data/clean/fdi_flows_stocks.csv changed (141,064 rows), MANIFEST row edited by hand. Regional line on s6-inflows-gdp now includes "
    "Sudan 2003-2011, no quoted ratio moved, 2015-2024 headline still 1.9% (1.8877). s6-debt-share-stock plots 2003-2024 and cites Ghana "
    "20.6% in 2024. UK row: the cited file was the WIR chapter I PDF (sentence on p.18), so the 2026 rows now cite the full WIR 2026 "
    "report (UK p.30, Switzerland and Ireland p.17). s6-flows-by-sector note 1,472 chars. Legend done in the chart files (one series per "
    "country to 2025, preliminary_x draws 2025 lighter), no app change needed. s6 run_all byte-identical twice, check_numbers 0 failed, "
    "no new content/cited/internal-id flags, validator 146/146. No home number moves. 4 AI-check candidates in "
    "reviews/ai-checks/F-20261129-8.md. " + t["notes"]
)

t = by_id["F-20261129-9"]
t["status"] = "done"
t["notes"] = (
    "Done Nov 30 (attempt 2, resumed from progress file). All 4 items met. s2-bready-topics has a source for all 16 B-READY series "
    "shown (9 added). s7-integration-stages credits the WTO RTA database for WAEMU's 1 Jan 2000 customs-union date (read from "
    "data/clean, build stops if it disagrees with BCEAO or config/peers.json), BCEAO for the member list. 7.7 wording now 'until ECOWAS "
    "settles the terms of its future relationship with them' in content/s7.md, s7-restrictions and takeaways. s7-sez-regime note 1,447 "
    "chars, 12 facts kept. s2 and s7 run_all byte-identical twice, s7 check_numbers 0 failed, no new flags, validator 146/146. No home "
    "sentence changes. Found the checker was partly wrong: the BCEAO chronology also gives 1 Jan 2000 (PDF p.86), and 'until further "
    "notice' came from Wave 1 research notes where it applies to free movement, not goods. 2 AI-check candidates in "
    "reviews/ai-checks/F-20261129-9.md. " + t["notes"]
)

t = by_id["F-20261129-11"]
t["notes"] = (
    "Nov 30 06:33 from F-20261129-8: item (f) needs no app change, the FDI legend is fixed in the chart files (one series per country, "
    "preliminary_x [2025] drawn lighter and dotted). Check it renders that way in the render check. Also change 'drawn apart' to "
    "'drawn lighter' in app/src/pages/MethodsPage.tsx line 187 (the 2025 FDI value). " + t["notes"]
)

QP.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
print([(i, by_id[i]["status"]) for i in ("F-20261129-8", "F-20261129-9", "F-20261129-10", "F-20261129-11")])
