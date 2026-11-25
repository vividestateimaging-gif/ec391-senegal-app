"""Print selected rows of data/clean/t16_brief_evidence.csv (claim id, claim, source, raw file, quote).
Run: .venv/bin/python -I reviews/wave5/scratch/brief_rows.py C01 C02 ...
"""
import csv, sys, os
ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
p = os.path.join(ROOT, "data/clean/t16_brief_evidence.csv")
want = set(sys.argv[1:])
with open(p, encoding="utf-8") as fh:
    rdr = csv.DictReader(fh)
    print("columns:", rdr.fieldnames)
    for row in rdr:
        cid = row.get("claim_id") or row.get("id") or row.get("claim") or ""
        if want and not any(cid.startswith(w) for w in want):
            continue
        print("\n---", cid)
        for k, v in row.items():
            if v and k not in ("claim_id",):
                print(f"  {k}: {str(v)[:600]}")
