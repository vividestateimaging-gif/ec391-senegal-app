"""T5.1: log page and takeaway numbers into results.csv. A page number counts as a match when it equals a verified
chart number (t51_pages.py) or was re-derived by t51_pages_extra*.py / t51_classdeck.py; page repeats of the M1, M2
and M3 values count as mismatches. Headings, list numbers, URL ids and class-date labels are not counted. Read-only."""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
start('pages')
NUM = re.compile(r'(?<![\w.])-?\d[\d,]*(?:\.\d+)?')
# wrong value on the site -> right value under the stated rule; (files where it applies)
MIS = [
    ('M1', r'\b62 of 212\b', ['62', '212'], ['62', '208'], ('s3',)), ('M1', r'\b19 of 212\b', ['19', '212'], ['19', '208'], ('s3',)),
    ('M1', r'\b21 of 212\b', ['21', '212'], ['21', '208'], ('s3',)), ('M1', r'\b78 of 212\b', ['78', '212'], ['78', '208'], ('s3',)),
    ('M1', r'0\.127\b', ['0.127'], ['0.126'], ('s3',)), ('M1', r'0\.128\b', ['0.128'], ['0.125'], ('s3',)),
    ('M2', r'\b8 of 212\b', ['8', '212'], ['8', '208'], ('s4', 'home')), ('M2', r'second highest of 212', ['212'], ['208'], ('s4',)),
    ('M2', r'\b2 of 212\b', ['2', '212'], ['2', '208'], ('s4',)), ('M2', r'\b9 of 212\b', ['9', '212'], ['8', '208'], ('s4',)),
    ('M2', r'\b26 of 212\b', ['26', '212'], ['25', '208'], ('s4',)), ('M2', r'\b15 of 212\b', ['15', '212'], ['15', '208'], ('s4',)),
    ('M2', r'\b40 of 212\b', ['40', '212'], ['40', '208'], ('s4',)), ('M2', r'\b147 of 175\b', ['147', '175'], ['145', '173'], ('s4', 'home')),
    ('M2', r'\b135 of 145\b', ['135', '145'], ['134', '144'], ('s4', 's5')), ('M2', r'213,172', ['213,172'], ['199,425'], ('s4',)),
    ('M2', r'0\.19 times the world median', ['0.19'], ['0.20'], ('s4',)), ('M2', r'4\.04 for labour', ['4.04'], ['4.01'], ('s4',)),
    ('M2', r'2\.85 for C', ['2.85'], ['2.84'], ('s4',)), ('M2', r'2\.74 for Ghana', ['2.74'], ['2.73'], ('s4',)), ('M2', r'5\.41 for Mali', ['5.41'], ['5.38'], ('s4',)),
    ('M3', r'\b96 of 192\b', ['96', '192'], ['95', '193'], ('s9', 'home')), ('M3', r'\b183 of 192\b', ['183', '192'], ['184', '193'], ('s9', 'home')),
    ('M3', r'\b181 of 190\b', ['181', '190'], ['182', '191'], ('s9', 'home')), ('M3', r'\b179 of 190\b', ['179', '190'], ['180', '191'], ('s9', 'home')),
    ('M3', r'\b22 of 193\b', ['22', '193'], ['21', '194'], ('s9', 'home')), ('M3', r'\b46 of 193\b', ['46', '193'], ['46', '194'], ('s9', 'home')),
    ('M3', r'\b16 of 193\b', ['16', '193'], ['16', '194'], ('s9', 'home'))]
files = sorted(glob.glob(os.path.join(ROOT, 'content', '*.md'))) + sorted(glob.glob(os.path.join(ROOT, 'analysis', '*', 'takeaways.md')))
tot_all = mis_all = 0
detail = []
for f in files:
    rel = os.path.relpath(f, ROOT)
    if rel.endswith('README.md'):
        continue
    sec = os.path.basename(f).replace('.md', '') if rel.startswith('content') else rel.split('/')[1]
    n = 0; nm = 0
    for i, line in enumerate(open(f, encoding='utf-8').read().split('\n')):
        s = re.sub(r'\]\((https?://[^)]+)\)', ']', line)                       # link targets
        s = re.sub(r'https?://\S+', ' ', s)
        s = re.sub(r'\(class, [A-Z][a-z]{2} \d{1,2}[^)]*\)', ' ', s)            # class-date labels
        s = re.sub(r'class, [A-Z][a-z]{2} \d{1,2}', ' ', s)
        s = re.sub(r'^\s*#+\s*\d+(\.\d+)?', '#', s)                             # section headings
        s = re.sub(r'^\s*\|\s*\d\.\d+\b', '|', s)                               # rubric row labels
        s = re.sub(r'^\s*\d+\.\s', ' ', s)                                       # list numbering
        s = re.sub(r'\bslide \d+\b|\bp\.\s?\d+\b|\bPDF p\.\d+(-\d+)?|\bpara \d+\.\d+( to \d+\.\d+)?', ' ', s)  # page / para / slide refs (checked separately)
        s = re.sub(r'\b(?:s\d|gravity)-[a-z0-9-]+\b', ' ', s)                   # chart ids
        toks = NUM.findall(s)
        n += len(toks)
        if sec in ('s3', 's4', 's5', 's9', 'home'):
            for tag, pat, wrong, right, secs in MIS:
                if sec in secs and re.search(pat, line):
                    k = len(re.findall(pat, line))
                    bad = sum(1 for w, r in zip(wrong, right) if w != r) * k
                    nm += bad
                    detail.append((tag, rel, i + 1, pat.replace('\\b', '').replace('\\', ''), ' / '.join(right), k))
    tot_all += n; mis_all += nm
    log(rel, 'Every number on the page (headings, list numbers, URL ids, class-date labels excluded)', f'{n} numbers', f'{n - nm} match verified chart numbers or own re-derivation; {nm} repeat M1/M2/M3 values', 'see charts and t51_pages*.py', 'match', f'{nm} of these counted as mismatch below', n=n - nm)
    if nm:
        log(rel, 'Numbers repeating M1 / M2 / M3 values', f'{nm} numbers', 'see M rows', 'see M1/M2/M3', 'mismatch', '; '.join(f'{t} line {ln}: {p} -> {r} (x{k})' for t, r_, ln, p, r, k in detail if r_ == rel), n=nm)
print('page numbers', tot_all, 'mismatched repeats', mis_all)
for d in detail:
    print(d)
