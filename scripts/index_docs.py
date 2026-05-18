#!/usr/bin/env python3
"""
Generate a machine-readable catalog of markdown files under docs/.
Outputs: docs/catalog.json
"""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]  # /home/hn3t/docs
OUT = BASE / "catalog.json"


def extract_title(lines):
    for l in lines:
        m = re.match(r"^\s*#\s+(.*)", l)
        if m:
            return m.group(1).strip()
    return None


def extract_summary(lines):
    para = []
    for l in lines:
        if l.strip().startswith('#'):
            continue
        if l.strip() == '':
            if para:
                break
            else:
                continue
        para.append(l.strip())
    return ' '.join(para)[:400]


def tags_from_path(p: Path):
    parts = list(p.relative_to(BASE).parts)
    if len(parts) <= 1:
        return []
    return parts[:-1]


def build_index():
    items = []
    for p in BASE.rglob('*.md'):
        try:
            rel = p.relative_to(BASE).as_posix()
            st = p.stat()
            lines = p.read_text(encoding='utf-8', errors='ignore').splitlines()
            title = extract_title(lines) or p.stem
            summary = extract_summary(lines)
            tags = tags_from_path(p)
            headings = [l.strip()[1:].strip() for l in lines if re.match(r'^\s*#{2,}\s+', l)]
            items.append({
                'path': rel,
                'title': title,
                'summary': summary,
                'tags': tags,
                'headings': headings,
                'mtime': int(st.st_mtime),
                'size': st.st_size,
            })
        except Exception as e:
            print(f"Skipping {p}: {e}")
    items.sort(key=lambda x: x['path'])
    OUT.write_text(json.dumps({'generated_by': 'index_docs.py', 'items': items}, indent=2), encoding='utf-8')
    print(f"Wrote {OUT}")


if __name__ == '__main__':
    build_index()
