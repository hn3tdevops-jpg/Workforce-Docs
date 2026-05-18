Workforce Docs Catalog

This package contains a machine-readable catalog of the project's documentation and a thin library for querying it.

Files included:
- catalog.json (generated)
- library/ (Python package exposing simple query helpers)
- pyproject.toml, dev_hub_manifest.json

Usage:
- Generate the catalog: ./scripts/index_docs.py
- Create distribution tarball: ./scripts/package_library.sh
- Inspect the catalog via Python:

  from docs.library import load_catalog
  catalog = load_catalog('docs/catalog.json')

Notes:
- This repository does not publish automatically. dev-hub manifest and CI draft exist in docs/dev_hub_manifest.json and docs/ci/ for review.
