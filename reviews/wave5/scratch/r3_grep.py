"""Tiny grep: r3_grep.py <regex> <path> [maxlen] [glob]. Prints file:line: text for matches (case-insensitive)."""
import os, re, sys, fnmatch
pat = re.compile(sys.argv[1], re.I)
path = sys.argv[2]
maxlen = int(sys.argv[3]) if len(sys.argv) > 3 else 400
glob = sys.argv[4] if len(sys.argv) > 4 else "*"
files = []
if os.path.isdir(path):
    for dp, dn, fn in os.walk(path):
        for f in fn:
            if fnmatch.fnmatch(f, glob):
                files.append(os.path.join(dp, f))
else:
    files = [path]
n = 0
for f in sorted(files):
    try:
        with open(f, encoding="utf-8", errors="replace") as fh:
            for i, line in enumerate(fh, 1):
                if pat.search(line):
                    print(f"{f}:{i}: {line.rstrip()[:maxlen]}")
                    n += 1
                    if n > 3000:
                        sys.exit(0)
    except Exception as e:
        print("ERR", f, e)
