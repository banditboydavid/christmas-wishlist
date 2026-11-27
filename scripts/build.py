#!/usr/bin/env python3
"""Turn the canonical Markdown wishlist into browser-ready data (stdlib only)."""
from pathlib import Path
import html
import json
import re

ROOT = Path(__file__).resolve().parents[1]


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r'\[([^\]]+)\]\((https?://[^\s)]+|(?:www\.)?[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}/[^\s)]*)\)',
                  lambda match: '<a href="' + (match.group(2) if match.group(2).startswith('http') else 'https://' + match.group(2)) + '" target="_blank" rel="noopener noreferrer">' + match.group(1) + ' ↗</a>', text)
    text = re.sub(r'(</a>)\)(?=,|\s|$)', r'\1', text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', text)
    return text


def parse(path):
    title, intro, sections = '', '', []
    current = None
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.startswith('# '):
            title = line[2:].strip()
        elif line.startswith('## '):
            current = {'name': line[3:].strip(), 'items': []}
            sections.append(current)
        elif line.startswith('- ') and current is not None:
            raw = line[2:].strip()
            priority = bool(re.search(r'\b(?:priority|high priority)\b|⭐|🌟', raw, re.I))
            image = None
            match = re.search(r'!\[([^\]]*)\]\(([^)]+)\)', raw)
            if match:
                alt, src = match.groups()
                if src.startswith('images/') and '..' not in Path(src).parts and not src.startswith('/'):
                    image = {'src': src, 'alt': alt.strip()}
                raw = raw[:match.start()] + raw[match.end():]
            current['items'].append({'html': inline(raw.strip()), 'priority': priority, 'image': image})
        elif line.strip() and not line.startswith('#') and not line.startswith('---') and not intro:
            intro = line.strip()
    return {'title': title, 'intro': intro, 'sections': sections}


site = parse(ROOT / 'data/wishlist.md')
(ROOT / 'wishlist-data.js').write_text('window.WISHLISTS = ' + json.dumps(site, ensure_ascii=False) + ';\n', encoding='utf-8')
print('Built wishlist-data.js from data/wishlist.md')
