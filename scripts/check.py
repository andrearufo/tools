#!/usr/bin/env python3
"""Checks every tool against the rules in CLAUDE.md. Usage: scripts/check.py  (exit 1 on any problem)."""
import datetime, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
problems = []


def bad(where, what):
    problems.append(f'{where}: {what}')


order = re.findall(r"'([^']+)'", re.search(r'const ORDER = \[(.*?)\]', (ROOT / 'index.html').read_text(), re.S)[1])
tools = json.loads((ROOT / 'tools.json').read_text())
slugs = [t.get('slug') for t in tools]
folders = {p.parent.name for p in ROOT.glob('*/index.html') if not p.parent.name.startswith('_')}

for s in folders - set(slugs):
    bad(s, 'folder not listed in tools.json')
for s in {s for s in slugs if slugs.count(s) > 1}:
    bad(s, 'listed twice in tools.json')
dates = [t.get('added', '') for t in tools]
if dates != sorted(dates):
    bad('tools.json', 'entries must be oldest first')

for t in tools:
    s = t.get('slug', '?')
    if not all(t.get(k) for k in ('slug', 'title', 'description', 'category', 'tags', 'added')):
        bad(s, 'missing or empty field in tools.json')
        continue
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', s):
        bad(s, 'slug is not kebab-case')
    if len(t['description']) > 140:
        bad(s, f"description is {len(t['description'])} characters (max 140)")
    if t['category'] not in order:
        bad(s, f"category {t['category']!r} is not in ORDER in index.html")
    try:
        datetime.date.fromisoformat(t['added'])
    except ValueError:
        bad(s, 'added is not YYYY-MM-DD')
    if s not in folders:
        bad(s, 'listed in tools.json but has no index.html')
    elif not (ROOT / s / 'preview.png').is_file():
        bad(s, f'no preview.png (run scripts/preview.sh {s})')

node = shutil.which('node')
if not node:
    print('note: node not found, JavaScript syntax not checked')

for s in sorted(folders):
    html = (ROOT / s / 'index.html').read_text()
    for need in ('<html lang="en">', 'name="viewport"', 'name="description"', 'href="../assets/favicon.svg"',
                 'href="../assets/style.css"', 'src="../assets/site.js" defer', '<h1', 'class="lead"', 'How it works'):
        if need not in html:
            bad(s, f'missing {need}')
    if re.search(r'TOOL TITLE|ONE SENTENCE|What it does, for whom', html):
        bad(s, 'template placeholder left in the page')
    if 'class="imprint"' in html or 'class="site-header"' in html or 'cloudflareinsights' in html:
        bad(s, 'header, imprint and analytics come only from site.js')
    if re.search(r'''(<(script|img|iframe|audio|video|source)\b[^>]*\bsrc=|<link\b[^>]*\bhref=|url\(|fetch\(|import\s*\(?)\s*["']?(https?:)?//''', html) \
            or re.search(r'\b(XMLHttpRequest|WebSocket|EventSource|sendBeacon)\b', html):
        bad(s, 'network request (tools must work offline)')
    lines = html.splitlines()
    for n, line in enumerate(lines):
        if re.search(r'\blocalStorage\.', line) and not any('try' in x for x in lines[max(0, n - 5):n + 1]):
            bad(f'{s}:{n + 1}', 'localStorage outside try (throws when storage is blocked)')
    markup = re.sub(r'<script.*?</script>', '', html, flags=re.S)
    labelled = set(re.findall(r'<label[^>]*\bfor="([^"]+)"', markup))
    for m in re.finditer(r'<(input|select|textarea)\b([^>]*)>', markup):
        before, ident = markup[:m.start()], re.search(r'\bid="([^"]+)"', m[2])
        wrapped = before.rfind('<label') > before.rfind('</label>')
        if not (wrapped or 'aria-label' in m[2] or 'type="hidden"' in m[2] or (ident and ident[1] in labelled)):
            bad(s, f'{m[1]} without a label: {m[0][:60]}')
    if node:
        for attrs, code in re.findall(r'<script(?![^>]*\bsrc=)([^>]*)>(.*?)</script>', html, re.S):
            if 'json' in attrs:
                continue
            with tempfile.NamedTemporaryFile('w', suffix='.mjs' if 'module' in attrs else '.js') as f:
                f.write(code)
                f.flush()
                r = subprocess.run([node, '--check', f.name], capture_output=True, text=True)
            if r.returncode:
                bad(s, 'JavaScript syntax error: ' + next((x for x in r.stderr.splitlines() if 'Error' in x), '?'))

print('\n'.join(problems) or f'OK: {len(tools)} tools')
sys.exit(1 if problems else 0)
