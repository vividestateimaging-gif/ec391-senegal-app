#!/usr/bin/env python3
"""List digits typed into the prose strings of chart-building scripts (CLAUDE.md rule 1).

A number on the site must be computed by code or read from a file. This read-only scan parses each script given on
the command line and prints every digit that sits in the literal part of a prose string (a string with a space in
it), with its line number. Digits made by f-string placeholders ({x:.2f}) are not listed, and neither are docstrings.
A person then sorts each hit: a result or data fact must be computed, a method setting should come from the constant
the code uses, and document names (slide 8, WTO TPR 2003, HS 2709) or conventions (p below 0.01) can stay as text.

Run from the repo root:  .venv/bin/python analysis/gravity/scan_typed_numbers.py analysis/gravity/gravity.py
Standard library only. Writes nothing.
"""
from __future__ import annotations

import ast
import re
import sys

NUM = re.compile(r"\d+(?:[.,]\d+)*")


def literal_parts(node, out, line):
    """Collect (line, text) of the literal pieces of string expressions, skipping f-string format specs."""
    if isinstance(node, ast.JoinedStr):
        for part in node.values:
            if isinstance(part, ast.Constant) and isinstance(part.value, str):
                out.append((getattr(node, "lineno", line), part.value))
            elif isinstance(part, ast.FormattedValue):
                literal_parts(part.value, out, getattr(node, "lineno", line))
        return
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        out.append((getattr(node, "lineno", line), node.value))
        return
    for child in ast.iter_child_nodes(node):
        literal_parts(child, out, getattr(node, "lineno", line))


def docstring_nodes(tree):
    skip = set()
    for n in ast.walk(tree):
        if isinstance(n, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and n.body:
            first = n.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
                skip.add(id(first.value))
    return skip


def scan(path: str) -> int:
    tree = ast.parse(open(path, encoding="utf-8").read(), filename=path)
    skip = docstring_nodes(tree)
    hits = 0
    for stmt in ast.walk(tree):
        if not isinstance(stmt, ast.stmt) or isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef,
                                                                 ast.If, ast.For, ast.While, ast.With, ast.Try)):
            continue
        if isinstance(stmt, ast.Expr) and id(stmt.value) in skip:
            continue
        parts = []
        literal_parts(stmt, parts, stmt.lineno)
        for line, text in parts:
            if " " not in text.strip():
                continue
            nums = NUM.findall(text)
            if nums:
                hits += 1
                print(f"{path}:{line}: {', '.join(nums)}  | {text.strip()[:110]}")
    return hits


if __name__ == "__main__":
    total = sum(scan(p) for p in sys.argv[1:])
    print(f"prose strings with typed digits: {total}")
