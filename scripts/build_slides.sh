#!/usr/bin/env bash
# Build every Marp deck in slides/ to a standalone HTML page under _slides/,
# and copy the landing page next to them. Mirrors what the GitHub Actions
# workflow does, so the site can be previewed locally before pushing.
#
# Usage: ./scripts/build_slides.sh

set -euo pipefail

cd "$(dirname "$0")/.."

if ! command -v npm >/dev/null 2>&1; then
  echo "error: Node.js and npm are required — see https://nodejs.org/" >&2
  exit 1
fi

# Install the pinned Marp CLI on first build (or after a clone).
if [ ! -x node_modules/.bin/marp ]; then
  echo "installing Node dependencies"
  npm ci
fi

rm -rf _slides
mkdir -p _slides

shopt -s nullglob
decks=(slides/*.md)

if [ ${#decks[@]} -eq 0 ]; then
  echo "error: no decks found under slides/*.md" >&2
  exit 1
fi

for deck in "${decks[@]}"; do
  base=$(basename "$deck" .md)
  echo "building $deck -> _slides/$base.html"
  node_modules/.bin/marp --html --allow-local-files \
    --output "_slides/$base.html" "$deck"
done

exercise_decks=(exercises/*.md)
if [ ${#exercise_decks[@]} -gt 0 ]; then
  mkdir -p _slides/exercises
  for deck in "${exercise_decks[@]}"; do
    base=$(basename "$deck" .md)
    echo "building $deck -> _slides/exercises/$base.html"
    node_modules/.bin/marp --html --allow-local-files \
      --output "_slides/exercises/$base.html" "$deck"
  done
fi

cp index.html _slides/index.html
touch _slides/.nojekyll

echo "done: _slides/ (${#decks[@]} deck(s))"
echo "preview: python3 -m http.server -d _slides 8000"
