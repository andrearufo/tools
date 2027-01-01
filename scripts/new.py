#!/usr/bin/env python3
"""Usage: scripts/new.py <slug> "<Title>" "<Category>" "<one-sentence description>" tag,tag,...
Creates <slug>/index.html from the template and appends the tools.json entry (added = today)."""
import datetime, html, json, re, sys
from pathlib import Path

if len(sys.argv) != 6:
    sys.exit(__doc__)
slug, title, category, description, tags = sys.argv[1:]
root = Path(__file__).resolve().parent.parent
registry = root / 'tools.json'
tools = json.loads(registry.read_text())
if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', slug):
    sys.exit('slug must be kebab-case')
if (root / slug).exists() or any(t['slug'] == slug for t in tools):
    sys.exit(f'{slug} already exists')
if len(description) > 140:
    sys.exit(f'description is {len(description)} characters (max 140)')

page = (root / '_template' / 'index.html').read_text()
page = (page.replace('TOOL TITLE', html.escape(title, quote=False))
            .replace('TOOL-SLUG', slug)
            .replace('ONE SENTENCE: what it does.', html.escape(description))
            .replace('What it does, for whom, in one or two sentences.', html.escape(description, quote=False)))
(root / slug).mkdir()
(root / slug / 'index.html').write_text(page)

entry = dict(slug=slug, title=title, description=description, category=category,
             tags=[t.strip() for t in tags.split(',') if t.strip()], added=datetime.date.today().isoformat())
# Append as text, so the existing one-line "tags" arrays keep their formatting.
body = ',\n'.join(f'    {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}' for k, v in entry.items())
text = registry.read_text().rstrip()[:-1].rstrip()
registry.write_text(f'{text},\n  {{\n{body}\n  }}\n]\n')
print(f'created {slug}/index.html and added it to tools.json')
