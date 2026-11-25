#!/usr/bin/env python3
"""T5.3 grader scratch: compare repo vs dist vs live, and audit chart JSON fields.
Read-only on the repo. Writes only reviews/wave5/scratch/*.json and prints a summary.
Run: .venv/bin/python -I reviews/wave5/scratch/audit_charts.py
"""
import json
import os
import re
import sys
import urllib.request
import hashlib

ROOT = '/Users/caydenkhullar/Projects/ec391-senegal-app'
DIST = os.path.join(ROOT, 'app', 'dist', 'data')
LIVE = 'https://ec391-senegal-app.vercel.app/data'
OUT = os.path.join(ROOT, 'reviews', 'wave5', 'scratch')


def sha(b):
    return hashlib.sha256(b).hexdigest()[:12]


def read(p):
    with open(p, 'rb') as f:
        return f.read()


def fetch(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'T5.3-grader'})
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.read()
    except Exception as e:  # noqa: BLE001
        return None


# ---------- 1. repo vs dist vs live ----------
diffs = {'content': [], 'charts': [], 'config': [], 'docs': []}
summary = {}

content_files = sorted(f for f in os.listdir(os.path.join(ROOT, 'content')) if f.endswith('.md') and f.lower() != 'readme.md')
chart_files = sorted(f for f in os.listdir(os.path.join(ROOT, 'charts')) if f.endswith('.json'))
config_files = sorted(f for f in os.listdir(os.path.join(ROOT, 'config')) if f.endswith('.json'))

def compare(kind, files, repo_dir, dist_dir, live_dir):
    rows = []
    for f in files:
        repo = read(os.path.join(repo_dir, f))
        dp = os.path.join(dist_dir, f)
        dist = read(dp) if os.path.exists(dp) else None
        live = fetch(f'{live_dir}/{f}')
        rows.append({
            'file': f,
            'repo': sha(repo),
            'dist': sha(dist) if dist else 'MISSING',
            'live': sha(live) if live else 'MISSING',
            'dist_same': dist == repo,
            'live_same': live == repo,
        })
    return rows

cmp_content = compare('content', content_files, os.path.join(ROOT, 'content'), os.path.join(DIST, 'content'), f'{LIVE}/content')
cmp_charts = compare('charts', chart_files, os.path.join(ROOT, 'charts'), os.path.join(DIST, 'charts'), f'{LIVE}/charts')
cmp_config = compare('config', config_files, os.path.join(ROOT, 'config'), os.path.join(DIST, 'config'), f'{LIVE}/config')

docs = [('AI-CHECKS.md', os.path.join(ROOT, 'AI-CHECKS.md')), ('PROMPTS.md', os.path.join(ROOT, 'prompt-log', 'PROMPTS.md')),
        ('MANIFEST.csv', os.path.join(ROOT, 'data', 'MANIFEST.csv'))]
cmp_docs = []
for name, p in docs:
    repo = read(p) if os.path.exists(p) else b''
    dp = os.path.join(DIST, 'docs', name)
    dist = read(dp) if os.path.exists(dp) else None
    live = fetch(f'{LIVE}/docs/{name}')
    cmp_docs.append({'file': name, 'repo_bytes': len(repo), 'dist_bytes': len(dist) if dist else None,
                     'live_bytes': len(live) if live else None, 'dist_same': dist == repo, 'live_same': live == repo})

live_index = fetch(f'{LIVE}/index.json')
dist_index = read(os.path.join(DIST, 'index.json')) if os.path.exists(os.path.join(DIST, 'index.json')) else None
summary['live_index_generated'] = json.loads(live_index).get('generated') if live_index else None
summary['dist_index_generated'] = json.loads(dist_index).get('generated') if dist_index else None
summary['live_chart_count'] = len(json.loads(live_index).get('charts', [])) if live_index else None
summary['dist_chart_count'] = len(json.loads(dist_index).get('charts', [])) if dist_index else None
summary['repo_chart_count'] = len(chart_files)

def count(rows, key):
    return sum(1 for r in rows if not r[key])

summary['content_dist_diff'] = [r['file'] for r in cmp_content if not r['dist_same']]
summary['content_live_diff'] = [r['file'] for r in cmp_content if not r['live_same']]
summary['charts_dist_diff'] = [r['file'] for r in cmp_charts if not r['dist_same']]
summary['charts_live_diff'] = [r['file'] for r in cmp_charts if not r['live_same']]
summary['config_dist_diff'] = [r['file'] for r in cmp_config if not r['dist_same']]
summary['config_live_diff'] = [r['file'] for r in cmp_config if not r['live_same']]
summary['docs'] = cmp_docs

# ---------- 2. chart field audit ----------
AX_TYPES = {'line', 'bar', 'stacked_bar', 'scatter', 'heatmap'}
unit_words = re.compile(r'(%|percent|USD|US\$|dollar|index|years?|km|tonnes|score|ratio|share|people|number|count|rank|billion|million|FCFA|CFA|points?|0 to|1 =|per )', re.I)

audit = []
internal_id = re.compile(r'\b(G1\.\d+|T\d\.\d+|D\d{1,2}\b|X\d\b|F-2026)')
for f in chart_files:
    c = json.loads(read(os.path.join(ROOT, 'charts', f)))
    cid = c.get('id')
    t = c.get('type')
    issues = []
    if t in AX_TYPES:
        if not c.get('x_label'):
            issues.append('no x_label')
        if not c.get('y_label'):
            issues.append('no y_label')
        else:
            if not unit_words.search(c['y_label']):
                issues.append(f"y_label has no unit word: '{c['y_label']}'")
    if not c.get('units'):
        issues.append('no units')
    if not c.get('note') or len(c.get('note', '')) < 20:
        issues.append('note missing or very short')
    srcs = c.get('sources') or []
    if not srcs:
        issues.append('no sources')
    for s in srcs:
        if not s.get('url'):
            issues.append('source without url')
        if not s.get('retrieved'):
            issues.append('source without retrieved date')
    if not c.get('takeaway'):
        issues.append('no takeaway')
    elif not re.search(r'\d', c['takeaway']):
        issues.append('takeaway has no number')
    rank = c.get('rank')
    rank_info = None
    if rank:
        rank_info = {k: rank.get(k) for k in ('global', 'global_n', 'regional', 'regional_n', 'year', 'index')}
        if rank.get('global') is None:
            issues.append('rank has no global')
        if rank.get('regional') is None:
            issues.append('rank has no regional')
    # text fields to scan for internal ids, em dashes, semicolons
    text_blob = ' '.join(str(c.get(k, '')) for k in ('title', 'subtitle', 'note', 'takeaway', 'x_label', 'y_label', 'units'))
    if internal_id.search(text_blob):
        issues.append('internal id in chart text: ' + ', '.join(sorted(set(internal_id.findall(text_blob)))))
    if '—' in text_blob:
        issues.append('em dash in chart text')
    if ';' in text_blob:
        issues.append('semicolon in chart text')
    # series years for "20-year series" checks
    span = None
    try:
        if t in ('line', 'bar', 'stacked_bar', 'scatter'):
            xs = []
            for s in c['data']['series']:
                xs += [x for x in s.get('x', []) if isinstance(x, (int, float))]
            if xs:
                span = (min(xs), max(xs))
    except Exception:  # noqa: BLE001
        pass
    audit.append({
        'id': cid, 'section': str(c.get('section')), 'type': t, 'title': c.get('title'),
        'x_label': c.get('x_label'), 'y_label': c.get('y_label'), 'units': c.get('units'),
        'takeaway': c.get('takeaway'), 'note_len': len(c.get('note', '') or ''),
        'sources': [(s.get('name'), s.get('url'), s.get('retrieved')) for s in srcs],
        'rank': rank_info, 'rubric_rows': c.get('rubric_rows'), 'pending': c.get('pending_clearance'),
        'peer_switcher': c.get('peer_switcher'), 'year_slider': c.get('year_slider'), 'x_span': span,
        'script': c.get('script'), 'issues': issues,
    })

# ---------- 3. which charts are placed in page text ----------
placed = {}
for f in content_files:
    txt = read(os.path.join(ROOT, 'content', f)).decode('utf-8')
    for m in re.finditer(r'\[\[chart:([a-z0-9\-]+)\]\]', txt):
        placed.setdefault(m.group(1), []).append(f)
all_ids = {a['id'] for a in audit}
summary['charts_placed_in_text'] = len([i for i in all_ids if i in placed])
summary['charts_not_placed'] = sorted(i for i in all_ids if i not in placed)
summary['placed_but_missing'] = sorted(i for i in placed if i not in all_ids)
summary['charts_placed_twice'] = {i: v for i, v in placed.items() if len(v) > 1}

# referenced-in-parentheses ids that do not exist
ref_missing = set()
for f in content_files:
    txt = read(os.path.join(ROOT, 'content', f)).decode('utf-8')
    for m in re.finditer(r'\(([^()]*)\)', txt):
        for tok in re.findall(r'\b((?:s\d|gravity)-[a-z0-9\-]+)\b', m.group(1)):
            if tok not in all_ids:
                ref_missing.add((f, tok))
summary['referenced_ids_missing'] = sorted(ref_missing)

# site text checks: em dash, semicolon, pending clearance count, config/class_links.json mentions
text_checks = {}
for f in content_files:
    txt = read(os.path.join(ROOT, 'content', f)).decode('utf-8')
    text_checks[f] = {
        'em_dash': txt.count('—'), 'semicolon': txt.count(';'),
        'pending_clearance': txt.count('(pending clearance)'),
        'class_links_mentions': txt.count('config/class_links.json'),
        'internal_ids': sorted(set(internal_id.findall(txt))),
        'words': len(txt.split()),
        'chart_markers': len(re.findall(r'\[\[chart:', txt)),
    }
summary['text_checks'] = text_checks

# ranks: index charts without rank field
summary['charts_with_rank_field'] = sorted(a['id'] for a in audit if a['rank'])
summary['charts_with_issues'] = {a['id']: a['issues'] for a in audit if a['issues']}
summary['pending_clearance_charts'] = sorted(a['id'] for a in audit if a['pending'])

with open(os.path.join(OUT, 'chart-audit.json'), 'w') as fh:
    json.dump({'summary': summary, 'charts': audit, 'compare': {'content': cmp_content, 'charts': cmp_charts, 'config': cmp_config}}, fh, indent=1, default=str)

print(json.dumps(summary, indent=1, default=str))
