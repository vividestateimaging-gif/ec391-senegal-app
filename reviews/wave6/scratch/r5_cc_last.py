"""r5_cc_last.py (T6.3-T5.2 run 2): last small source checks. Read-only.
Run: .venv/bin/python reviews/wave6/scratch/r5_cc_last.py
"""
import os
import sys
import warnings

warnings.filterwarnings("ignore")
import logging
logging.disable(logging.CRITICAL)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r5_cc_sources as base  # noqa: E402

base.out_lines.clear()
check = base.check
check("WTO TPR 2017 Senegal annex (EFE law year, footnote 20)",
      "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf",
      ["95-34", "1995", "Free Export Enterprises", "free zone regime"], max_hits=3, width=200)
check("WB OED Senegal 1960-87 (harvests, 1979 oil shock before the first SAL)",
      "data/raw/worldbank/T1.6/wb_ieg_senegal_1960_87.pdf",
      ["drought", "oil price", "oil shock", "rainfall", "1979", "first SAL", "SAL I"], max_hits=2, width=200)
check("WTO tariff profile technical notes (international peaks definition)",
      "data/raw/wto_tariff_profiles/TariffProfileTechnicalNotes_E.htm",
      ["peak", "15"], max_hits=2, width=200)
check("WTO TPR 2017 WAEMU report (peaks definition in tables 3.7 and 3.8)",
      "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf",
      ["international peaks", "exceeding 15", "above 15", "15%"], max_hits=2, width=200)
with open(os.path.join(HERE, "r5_cc_last.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(base.out_lines) + "\n")
print("\n".join(base.out_lines))
