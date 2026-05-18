"""Thin library exposing the docs catalog and simple query helpers."""
import json
import os
from pathlib import Path

CATALOG_PATH = Path(__file__).resolve().parents[1] / 'catalog.json'


def load_catalog(path=None):
    path = path or CATALOG_PATH
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def get_by_tag(tag, path=None):
    catalog = load_catalog(path)
    return [it for it in catalog.get('items', []) if tag in it.get('tags', [])]


def get_by_path(relpath, path=None):
    catalog = load_catalog(path)
    for it in catalog.get('items', []):
        if it.get('path') == relpath:
            return it
    return None


def search_title(query, path=None):
    q = query.lower()
    catalog = load_catalog(path)
    return [it for it in catalog.get('items', []) if q in it.get('title','').lower()]
