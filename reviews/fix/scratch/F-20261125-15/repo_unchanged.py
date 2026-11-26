"""F-20261125-15 scratch: run analysis/s7/test_g19_modes.py and prove it leaves the repo as it found it.

Before and after the test it records (1) `git status --porcelain --untracked-files=all`, (2) the sha256 of every file
in the working tree (skipping .git, .venv, app/node_modules, app/dist and __pycache__, which git ignores), and
(3) the G19_STATUS line of analysis/s7/common.py. Then it compares them.

Another queue task (F-20261125-14) rebuilds section 6 at the same time, the prompt hook appends to
prompt-log/PROMPTS.md and the queue writes queue/. Changes there are listed as "concurrent" and kept apart from
anything else, which would be the test's doing.

Run: .venv/bin/python -I reviews/fix/scratch/F-20261125-15/repo_unchanged.py [--isolated]
  --isolated runs the test with `python -I` too. Default: `.venv/bin/python analysis/s7/test_g19_modes.py`.
Writes nothing.
"""
import hashlib
import os
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
TEST = ROOT / "analysis" / "s7" / "test_g19_modes.py"
SKIP_DIRS = {".git", ".venv", "node_modules", "dist", "__pycache__"}
CONCURRENT = ("analysis/s6/", "charts/s6-", "content/s6.md", "reviews/fix/F-20261125-14", "reviews/fix/scratch/F-20261125-14/",
              "reviews/ai-checks/F-20261125-14", "prompt-log/", "queue/", "inbox/")


def sha(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def tree() -> dict:
    out = {}
    for dirpath, dirnames, filenames in os.walk(ROOT):
        rel_dir = pathlib.Path(dirpath).relative_to(ROOT)
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS or (d == "dist" and rel_dir.parts[:1] != ("app",)))
        for f in sorted(filenames):
            p = pathlib.Path(dirpath) / f
            if f == ".DS_Store" or p.is_symlink() or not p.is_file():
                continue
            out[str(p.relative_to(ROOT))] = sha(p)
    return out


def status() -> list:
    r = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"], cwd=ROOT, capture_output=True,
                       text=True, check=True)
    return r.stdout.splitlines()


def g19_line() -> str:
    text = (ROOT / "analysis" / "s7" / "common.py").read_text(encoding="utf-8")
    return re.search(r"^G19_STATUS = .*$", text, re.M).group(0)


def concurrent(path: str) -> bool:
    return path.startswith(CONCURRENT)


before = (status(), tree(), g19_line())
cmd = [sys.executable] + (["-I"] if "--isolated" in sys.argv else []) + [str(TEST)]
r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
after = (status(), tree(), g19_line())

print("command:", " ".join(a.replace(str(ROOT) + "/", "") for a in cmd))
print("exit code:", r.returncode)
print("--- test stdout")
print(r.stdout.rstrip())
if r.stderr.strip():
    print("--- test stderr")
    print(r.stderr.rstrip())
print("---")

st_same = before[0] == after[0]
print("git status --porcelain identical before and after:", st_same)
if not st_same:
    for ln in sorted(set(before[0]) ^ set(after[0])):
        tag = "concurrent" if concurrent(ln[3:]) else "UNEXPECTED"
        print(f"  {tag}: {'before' if ln in before[0] else 'after '} {ln}")

changed = sorted(p for p in set(before[1]) | set(after[1]) if before[1].get(p) != after[1].get(p))
print(f"files hashed: {len(before[1])} before, {len(after[1])} after")
unexpected = [p for p in changed if not concurrent(p)]
for p in changed:
    kind = "added" if p not in before[1] else "removed" if p not in after[1] else "changed"
    print(f"  {'concurrent' if concurrent(p) else 'UNEXPECTED'} {kind}: {p}")
print("files changed outside the concurrent paths:", len(unexpected))
print("scratch folder analysis/s7/_g19_test left behind:", (ROOT / "analysis" / "s7" / "_g19_test").exists())
print("G19_STATUS before:", before[2], "| after:", after[2], "| untouched:", before[2] == after[2])
ok = (r.returncode == 0 and not unexpected and before[2] == after[2]
      and not (ROOT / "analysis" / "s7" / "_g19_test").exists()
      and all(concurrent(ln[3:]) for ln in set(before[0]) ^ set(after[0])))
print("RESULT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
