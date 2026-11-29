#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
for f in docs/图片样张/生成图/*.svg; do
  b="$(basename "$f" .svg)"
  sips -s format png "$f" --out "docs/图片样张/生成图/$b.png" >/dev/null
  sips --resampleWidth 1815 "docs/图片样张/生成图/$b.png" >/dev/null
done
echo "rendered $(ls docs/图片样张/生成图/*.png | wc -l | tr -d ' ') PNG files"
