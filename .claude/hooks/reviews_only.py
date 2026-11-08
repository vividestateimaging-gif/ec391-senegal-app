#!/usr/bin/env python3
"""Write guard for the checker agents: number-verifier, claim-checker and ramondo-grader.

Their agent files run it as a PreToolUse hook on Bash, Write, Edit and NotebookEdit.
A checker may write only inside reviews/ (which holds reviews/ai-checks/).
Exit 2 blocks the call, and the message on stderr tells the agent why.
It fails closed: a command it can't check is blocked, and so is any error in the guard.

Inline Python or Node code (-c, -e, a heredoc) is not read line by line, so the
orchestrator also reverts any change outside reviews/ after a checker round.
"""
import json
import os
import re
import shlex
import sys
import traceback
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REVIEWS = os.path.realpath(ROOT / "reviews")
ERRORS = ROOT / "prompt-log" / "hook-errors.log"

SEPARATORS = {";", "&&", "||", "|", "|&", "&", "(", ")", ";;"}
REDIRECTS = {">", ">>", ">|", "&>", "&>>", ">&", "<>"}
INPUTS = {"<", "<<", "<<-", "<<<", "<&"}
KEYWORDS = {"if", "then", "else", "elif", "fi", "for", "while", "until", "do", "done",
            "case", "esac", "{", "}", "!", "time", "function"}
NEVER = {"sudo", "eval", "exec", "source", ".", "xargs", "sh", "bash", "zsh", "env", "nohup",
         "osascript", "open", "chmod", "chown", "dd", "truncate", "split", "csplit", "patch",
         "pip", "pip3", "npx", "yarn", "pnpm", "brew", "vercel", "gh", "wget", "zip", "gzip",
         "rsync", "perl", "ruby", "ln", "install", "kill", "pkill", "launchctl", "crontab",
         "caffeinate", "claude", "make"}
GIT_READ = {"status", "log", "diff", "show", "ls-files", "ls-tree", "rev-parse", "rev-list",
            "blame", "grep", "describe", "cat-file", "shortlog"}
ALL_PATHS = {"mkdir", "touch", "rm", "rmdir", "tee", "mv"}
INTERPRETER = re.compile(r"(^|/)(python(3(\.\d+)?)?|node)$")
READ_ONLY_SCRIPTS = {"scripts/validate_charts.py"}


class Blocked(Exception):
    pass


def unquote(tok):
    if len(tok) >= 2 and tok[0] == tok[-1] and tok[0] in "'\"":
        return tok[1:-1]
    return tok


def inside_reviews(path, cwd):
    path = unquote(path)
    if path in ("/dev/null", "/dev/stdout", "/dev/stderr", "-"):
        return True
    if "$" in path or "*" in path or "?" in path:
        return False  # can't tell where a variable or glob points
    full = os.path.realpath(os.path.join(cwd, os.path.expanduser(path)))
    return full == REVIEWS or full.startswith(REVIEWS + os.sep)


def need(paths, cwd, what):
    for p in paths:
        if not inside_reviews(p, cwd):
            raise Blocked(f"{what} writes to {unquote(p)}, which is outside reviews/")


def strip_heredocs(cmd):
    out, ends = [], []
    for line in cmd.split("\n"):
        if ends:
            if line.strip() == ends[0]:
                ends.pop(0)
            continue
        out.append(line)
        ends += [m.group(2) for m in re.finditer(r"<<-?\s*(['\"]?)(\w+)\1", line)]
    return "\n".join(out)


def has_substitution(cmd):
    quote = None
    for i, ch in enumerate(cmd):
        if quote == "'":
            quote = None if ch == "'" else quote
        elif ch == "'" and quote is None:
            quote = "'"
        elif ch == '"':
            quote = None if quote == '"' else '"'
        elif ch == "`" or cmd.startswith("$(", i):
            return True
        elif quote is None and cmd.startswith(">(", i):
            return True
    return False


def segments(cmd):
    lex = shlex.shlex(cmd.replace("\\\n", " ").replace("\n", " ; "),
                      posix=False, punctuation_chars=True)
    lex.whitespace_split = True
    seg = []
    for tok in lex:
        if tok in SEPARATORS:
            if seg:
                yield seg
            seg = []
        else:
            seg.append(tok)
    if seg:
        yield seg


def positional(args):
    return [a for a in args if not a.startswith("-") or a == "-"]


def check_simple(words, cwd):
    """Check one simple command. Returns the working directory after it runs."""
    rest = []
    i = 0
    while i < len(words):  # pull out redirections first
        w = words[i]
        if w in REDIRECTS or w in INPUTS:
            if i + 1 >= len(words):
                raise Blocked("a redirection has no target")
            if rest and rest[-1].isdigit():
                rest.pop()  # the fd number in 2>file
            target = words[i + 1]
            if w in REDIRECTS and not (w.endswith("&") and unquote(target).isdigit()):
                need([target], cwd, "a redirection")
            i += 2
            continue
        rest.append(w)
        i += 1
    while rest and (rest[0] in KEYWORDS or re.match(r"^\w+=", rest[0])):
        rest = rest[1:]
    if not rest:
        return cwd
    name, args = os.path.basename(unquote(rest[0])), [unquote(a) for a in rest[1:]]
    pos = positional(args)

    if name == "cd":
        target = pos[0] if pos else "~"
        return os.path.realpath(os.path.join(cwd, os.path.expanduser(target)))
    if name in NEVER:
        raise Blocked(f"checkers may not run `{name}`")
    if name in ALL_PATHS:
        need(pos, cwd, f"`{name}`")
    elif name == "cp":
        if "-t" in args:
            need([args[args.index("-t") + 1]], cwd, "`cp -t`")
        else:
            need(pos[-1:], cwd, "`cp`")
    elif name in ("sed", "gsed") and any(a.startswith("-i") or a == "--in-place" for a in args):
        scripts = {args[j + 1] for j, a in enumerate(args[:-1]) if a in ("-e", "-f")}
        files = [p for p in pos if p and p not in scripts]  # '' is the macOS backup suffix
        need(files if scripts else files[1:], cwd, "`sed -i`")
    elif name == "sort" and ("-o" in args or any(a.startswith("--output") for a in args)):
        raise Blocked("`sort -o` writes a file. Use a redirection into reviews/ instead")
    elif name == "find" and set(args) & {"-delete", "-exec", "-execdir", "-ok", "-okdir",
                                         "-fprint", "-fprint0", "-fprintf", "-fls"}:
        raise Blocked("`find` with -delete, -exec or -fprint can change files")
    elif name == "git":
        sub = [a for j, a in enumerate(args) if not a.startswith("-")
               and (j == 0 or args[j - 1] not in ("-C", "-c"))]
        if not sub or sub[0] not in GIT_READ:
            raise Blocked("checkers may only read git history (status, log, diff, show, ...)")
    elif name == "npm":
        if args[:2] != ["run", "preview"]:
            raise Blocked("the only npm command checkers may run is `npm run preview`")
    elif name == "curl":
        for flag in ("-o", "--output"):
            if flag in args:
                need([args[args.index(flag) + 1]], cwd, "`curl -o`")
        if "-O" in args or "--remote-name" in args:
            need([cwd], cwd, "`curl -O`")
    elif name == "unzip":
        if not set(args) & {"-p", "-l", "-t", "-v", "-Z"}:
            need([args[args.index("-d") + 1]] if "-d" in args else [cwd], cwd, "`unzip`")
    elif name == "tar":
        mode = args[0].lstrip("-") if args else ""
        if "x" in mode:
            need([args[args.index("-C") + 1]] if "-C" in args else [cwd], cwd, "`tar -x`")
        elif "t" not in mode:
            raise Blocked("checkers may only list or extract archives")
    elif name == "gunzip" and "-c" not in args:
        raise Blocked("`gunzip` without -c replaces the file. Use `gunzip -c` or `zcat`")
    elif name == "pdftotext":
        need(pos[1:2], cwd, "`pdftotext`")
    elif INTERPRETER.search(name):
        inline = {"-c", "-e", "--eval", "-p", "--print", "-"}
        if not args or set(args) & inline:
            return cwd  # inline code or a heredoc on stdin
        if args[0] == "-m":
            if args[1:2] != ["json.tool"] or len(pos) > 2:
                raise Blocked("checkers may only run `python -m json.tool <file>`")
            return cwd
        script = pos[0] if pos else ""
        rel = os.path.relpath(os.path.realpath(os.path.join(cwd, script)), ROOT)
        if rel not in READ_ONLY_SCRIPTS and not inside_reviews(script, cwd):
            raise Blocked(f"{script} is a project script that writes project files. "
                          "Write your own script under reviews/ or use inline code")
    return cwd


def check_bash(cmd, cwd):
    cmd = strip_heredocs(cmd)
    if has_substitution(cmd):
        raise Blocked("the guard can't check $(...), backticks or >(...). Run the inner command on its own")
    try:
        parsed = list(segments(cmd))
    except ValueError as e:
        raise Blocked(f"the guard can't parse this command ({e})")
    for words in parsed:
        cwd = check_simple(words, cwd)


def check(event):
    tool = event.get("tool_name", "")
    data = event.get("tool_input") or {}
    cwd = event.get("cwd") or str(ROOT)
    if tool in ("Write", "Edit", "NotebookEdit"):
        path = data.get("file_path") or data.get("notebook_path") or ""
        need([path], cwd, tool)
    elif tool == "Bash":
        check_bash(data.get("command", ""), cwd)


def main():
    try:
        check(json.loads(sys.stdin.read()))
    except Blocked as e:
        sys.stderr.write(f"Blocked by the checker write guard: {e}. Checkers may write only inside "
                         "reviews/ (reports, reviews/ai-checks/, and scratch in reviews/<wave>/scratch/).\n")
        sys.exit(2)
    except Exception:
        try:
            with open(ERRORS, "a", encoding="utf-8") as f:
                f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} reviews_only.py: "
                        f"{traceback.format_exc()}\n")
        except Exception:
            pass
        sys.stderr.write("Blocked: the checker write guard could not check this call. "
                         "Try a simpler command, with literal paths inside reviews/.\n")
        sys.exit(2)
    sys.exit(0)


if __name__ == "__main__":
    main()
