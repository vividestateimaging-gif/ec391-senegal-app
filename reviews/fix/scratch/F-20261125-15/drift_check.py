"""F-20261125-15 scratch: show that analysis/s7/test_g19_modes.py fails loudly, before building anything, when its
SCRIPTS list drifts from run_all.py's, and that its reader of run_all.py finds the list in either form.

End-to-end cases (expected: exit 1, a FAIL line that names the problem, nothing built). For each one it makes a
throwaway copy of the folder layout the test needs, next to this file:
  _drift/analysis/s7/test_g19_modes.py   copy of the repo test
  _drift/analysis/s7/common.py           copy, only imported (it reads no file at import)
  _drift/analysis/s7/run_all.py          a changed build list
  _drift/scripts/validate_charts.py      copy, only loaded (it reads no file at load)
runs the copied test, checks the result, then deletes _drift. Never writes under the repo's analysis/ or scripts/.

Function cases (expected: the right list): the test's own build_order(), taken from its source, read on the real
run_all.py and on a run_all.py that keeps the list in a variable.
Run: .venv/bin/python -I reviews/fix/scratch/F-20261125-15/drift_check.py
"""
import ast
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
S7 = ROOT / "analysis" / "s7"
TEST = S7 / "test_g19_modes.py"
DRIFT = HERE / "_drift"

# The test's own build_order() and SCRIPTS, taken from its source without running it.
_mod = ast.parse(TEST.read_text(encoding="utf-8"))
_fn = next(n for n in _mod.body if isinstance(n, ast.FunctionDef) and n.name == "build_order")
_ns = {"ast": ast, "sys": sys, "pathlib": pathlib}
exec(compile(ast.Module(body=[_fn], type_ignores=[]), str(TEST), "exec"), _ns)
build_order = _ns["build_order"]
SCRIPTS = next(ast.literal_eval(n.value) for n in _mod.body if isinstance(n, ast.Assign)
               and any(isinstance(t, ast.Name) and t.id == "SCRIPTS" for t in n.targets))
REAL = build_order(S7 / "run_all.py")

HEAD = ('"""Throwaway run_all.py for the drift check."""\nimport pathlib\nimport runpy\nimport sys\n\n'
        'HERE = pathlib.Path(__file__).resolve().parent\nsys.path.insert(0, str(HERE))\n\n')
LOOP = '    print("--- " + name)\n    runpy.run_path(str(HERE / name), run_name="__main__")\n'


def literal_loop(names) -> str:
    return HEAD + f"for name in {tuple(names)!r}:\n" + LOOP


def without(name):
    return [n for n in REAL if n != name]


def moved_after(name, anchor):
    out = without(name)
    out.insert(out.index(anchor) + 1, name)
    return out


def inserted_before(name, anchor):
    out = list(REAL)
    out.insert(out.index(anchor), name)
    return out


CASES = [
    ("tpr_facts.py left out (the drift that broke the test)", literal_loop(without("tpr_facts.py")),
     "FAIL SCRIPTS is not run_all.py's build order"),
    ("tpr_facts.py moved after tariffs.py", literal_loop(moved_after("tpr_facts.py", "tariffs.py")),
     "FAIL SCRIPTS is not run_all.py's build order"),
    ("a new script added before write_text.py", literal_loop(inserted_before("new_chart.py", "write_text.py")),
     "FAIL SCRIPTS is not run_all.py's build order"),
    ("list built at run time, no literal", HEAD + 'for name in sorted(p.name for p in HERE.glob("*.py")):\n' + LOOP,
     "FAIL expected one list of scripts in run_all.py, found 0"),
    ("two literal lists", f"EXTRA = {('explore_tariffs.py', 'check_numbers.py')!r}\n" + literal_loop(REAL),
     "FAIL expected one list of scripts in run_all.py, found 2"),
]

fails = 0
print(f"test SCRIPTS: {', '.join(SCRIPTS)}")
print(f"run_all.py:   {', '.join(REAL)}")
ok = tuple(SCRIPTS) == REAL
print(("PASS" if ok else "FAIL") + " build_order() on the real run_all.py equals the test's SCRIPTS")
fails += not ok

for label, run_all, expect in CASES:
    shutil.rmtree(DRIFT, ignore_errors=True)
    d = DRIFT / "analysis" / "s7"
    d.mkdir(parents=True)
    (DRIFT / "scripts").mkdir()
    shutil.copy2(TEST, d / TEST.name)
    shutil.copy2(S7 / "common.py", d / "common.py")
    shutil.copy2(ROOT / "scripts" / "validate_charts.py", DRIFT / "scripts" / "validate_charts.py")
    (d / "run_all.py").write_text(run_all, encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", str(d / TEST.name)], cwd=DRIFT, capture_output=True, text=True)
    out = r.stdout + r.stderr
    # brief_facts.py, the first build script, prints "brief facts: ..." when it runs. A traceback means a crash, not
    # a clean FAIL. The test's finally block would delete _g19_test, so its absence alone proves nothing.
    built = "brief facts" in out or (d / "_g19_test").exists()
    crashed = "Traceback" in out
    ok = r.returncode == 1 and expect in out and not built and not crashed
    print(("PASS" if ok else "FAIL") + f" {label}: exit {r.returncode}, built anything: {built}, crashed: {crashed}")
    print("     " + "\n     ".join(ln for ln in out.strip().splitlines() if ln.strip()))
    fails += not ok

# The list held in a variable is still found, and gives the same order.
shutil.rmtree(DRIFT, ignore_errors=True)
DRIFT.mkdir()
var_form = HEAD + f"BUILD = {REAL!r}\n\nfor name in BUILD:\n" + LOOP
(DRIFT / "run_all.py").write_text(var_form, encoding="utf-8")
ok = build_order(DRIFT / "run_all.py") == REAL
print(("PASS" if ok else "FAIL") + " build_order() finds the list when run_all.py keeps it in a variable")
fails += not ok
shutil.rmtree(DRIFT, ignore_errors=True)

print(f"\nscratch folder left behind: {DRIFT.exists()}")
print(f"{fails} failure(s)")
sys.exit(1 if fails else 0)
