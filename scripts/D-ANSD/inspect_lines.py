"""D-ANSD helper: report CR characters and blank lines in a text file.

Usage:
    .venv/bin/python -I scripts/D-ANSD/inspect_lines.py data/MANIFEST.csv
"""
import sys


def main(path):
    raw = open(path, "rb").read()
    lines = raw.split(b"\n")
    print("bytes", len(raw), "lines", len(lines), "ends with newline", raw.endswith(b"\n"))
    print("CR count", raw.count(b"\r"), "CRLF count", raw.count(b"\r\n"))
    for i, ln in enumerate(lines, 1):
        if b"\r" in ln:
            print("CR in line", i, repr(ln[-60:]))
        if ln.strip() == b"" and i < len(lines):
            print("blank line", i)


if __name__ == "__main__":
    main(sys.argv[1])
