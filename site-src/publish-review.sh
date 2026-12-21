#!/bin/sh
# Push site/ to the gh-pages branch as the noindex review copy:
#   https://ychess-apptix.github.io/shirakawa-sogo-site/
# Run from the repo root after `python site-src/build.py`.
set -e
ROOT=$(pwd); T=$(mktemp -d)
cp -r site/. "$T/" && cd "$T"
find . -name '*.html' -exec sed -i 's#<head>#<head><meta name="robots" content="noindex, nofollow">#' {} +
touch .nojekyll
git init -q -b gh-pages
git config user.name "$(git -C "$ROOT" config user.name)"; git config user.email "$(git -C "$ROOT" config user.email)"
git add -A && git commit -q -m "Review copy of site/ (noindex)"
git push -q -f "$(git -C "$ROOT" remote get-url origin)" gh-pages
cd "$ROOT" && rm -rf "$T" && echo "Review copy updated (live in about a minute)."
