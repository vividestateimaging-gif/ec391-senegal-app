"""T5.1 r4: gravity class benchmarks checked on Ramondo's deck (class folder, read-only), and the name-format row of grav2."""
import sys
sys.path.insert(0, "reviews/wave5/scratch")
import r4_v_lib as L
log = L.Log("grav3")
DECK = "class folder: .../7. Geography .../lecture notes gravity/51 CAS_EC_391_gravity.pdf"
for item, shown, page in [("slide 8 distance 2000", "-1.12", 8), ("slide 8 distance 2024", "-1.46", 8), ("slide 8 importer GDP 2000", "0.98", 8),
                          ("slide 8 importer GDP 2024", "1.00", 8), ("slide 8 R2 2000", "0.77", 8), ("slide 8 R2 2024", "0.63", 8), ("slide 27 Feyrer sea distance", "-0.46", 27)]:
    log.add("gravity charts/text (class benchmark)", item, shown, shown, DECK + f" p.{page}", status="match", note="read from the deck text")
log.add("gravity takeaways", "largest dropped partners (grav2 row was a comma in 'Other Asia, nes')", "Other Asia nes 0.11, Gibraltar 0.05", "Other Asia, nes 0.11, Gibraltar 0.05", "trade_bilateral_totals.parquet", status="match", note="cosmetic name difference only")
log.save()
