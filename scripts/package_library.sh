#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
STAGE="$ROOT/dist/stage"
rm -rf "$STAGE"
mkdir -p "$STAGE"
# copy library and catalog if present
if [ -d "$ROOT/library" ]; then
  cp -r "$ROOT/library" "$STAGE/"
fi
if [ -f "$ROOT/catalog.json" ]; then
  cp "$ROOT/catalog.json" "$STAGE/"
fi
cp -v "$ROOT/pyproject.toml" "$STAGE/" 2>/dev/null || true
cp -v "$ROOT/dev_hub_manifest.json" "$STAGE/" 2>/dev/null || true
mkdir -p "$ROOT/dist"
TAR="$ROOT/dist/docs-index-0.1.0.tar.gz"
( cd "$STAGE" && tar -czf "$TAR" . )
echo "Created $TAR"
