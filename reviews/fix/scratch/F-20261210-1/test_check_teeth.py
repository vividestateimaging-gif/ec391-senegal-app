"""F-20261210-1 scratch: does the new count check in analysis/s4/verify_outputs.py catch a wrong sentence?

Feeds hs4_problems() the real charts and results, then mutated copies: the old label-count sentence, a sentence in the
new form with the label counts, a page that lacks the sentence, and a results file with stale lists. Each mutation must
produce at least one problem naming s4-rca-shift-hs4, and the real files none.

Run: .venv/bin/python reviews/fix/scratch/F-20261210-1/test_check_teeth.py
"""
import copy
import importlib.util
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
spec = importlib.util.spec_from_file_location("verify_outputs", ROOT / "analysis" / "s4" / "verify_outputs.py")
vo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vo)

top5 = json.loads((ROOT / "charts" / "s4-top5-rca-hs4.json").read_text(encoding="utf-8"))
shift = json.loads((ROOT / "charts" / "s4-rca-shift-hs4.json").read_text(encoding="utf-8"))
results = json.loads((ROOT / "analysis" / "s4" / "results" / "rca_hs4.json").read_text(encoding="utf-8"))
page = (ROOT / "content" / "s4.md").read_text(encoding="utf-8")
tk = (ROOT / "analysis" / "s4" / "takeaways.md").read_text(encoding="utf-8")

good = results["threshold_counts"]["sentence"]
head = shift["takeaway"][: shift["takeaway"].index("Of the ")]
failures = 0


def run(label, sh, res, pg, tkt, expect_problem):
    global failures
    probs, _ = vo.hs4_problems(top5, sh, res, page_text=pg, tk_text=tkt)
    hits = [p for p in probs if "s4-rca-shift-hs4" in p]
    ok = bool(hits) == expect_problem
    failures += 0 if ok else 1
    print(("PASS" if ok else "FAIL"), label, "->", len(hits), "problem(s)")
    for p in hits[:2]:
        print("     ", p[:220])


run("real files", shift, results, page, tk, expect_problem=False)

s1 = copy.deepcopy(shift)
s1["takeaway"] = head + "Of the 29 industries in the table, 8 rose by a quarter or more and 13 fell by a fifth or more."
run("old sentence (label counts, no years)", s1, results, page, tk, expect_problem=True)

s2 = copy.deepcopy(shift)
s2["takeaway"] = head + "Of the 29 industries in the table, 8 rose by a quarter or more between 2013 and 2023, and 13 fell by a fifth or more. The other 8 were stable."
run("new form with the label counts", s2, results, page, tk, expect_problem=True)

s3 = copy.deepcopy(shift)
s3["takeaway"] = head + good.replace("counting the 2 new advantages", "counting 1 of the 2 new advantages")
run("new form, wrong 'counting' clause", s3, results, page, tk, expect_problem=True)

s4 = copy.deepcopy(shift)
s4["takeaway"] = head + good.replace("between 2013 and 2023", "between 2014 and 2024")
run("new form, wrong years", s4, results, page, tk, expect_problem=True)

run("page without the sentence", shift, results, page.replace(good.split(". ")[0], "removed"), tk, expect_problem=True)
run("takeaways.md without the sentence", shift, results, page, tk.replace(good, "removed"), expect_problem=True)

r1 = copy.deepcopy(results)
r1["threshold_counts"]["rose_quarter_or_more"] = r1["by_direction"]["Rising"]
run("results with the label list in place of the threshold list", shift, r1, page, tk, expect_problem=True)

r2 = copy.deepcopy(results)
del r2["threshold_counts"]
run("results without threshold_counts", shift, r2, page, tk, expect_problem=True)

print("failures:", failures)
sys.exit(1 if failures else 0)
