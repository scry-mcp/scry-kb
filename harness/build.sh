#!/bin/zsh
# build.sh: build the published base from the three trees, and prove the file is the one its
# manifest describes. `docs/schema.md` says what it holds and `scry_kb_data` serves it.
#
# Runs with the three knowledge checkouts beside this repository, the `KB_TREES` layout of
# `lib.sh`. Each tree must be clean and scry-core at a release tag: the manifest records the
# commit every tree was read at, and a dirty tree would make that record false.
set -euo pipefail

ROOT=${0:A:h:h}
source "$ROOT/harness/lib.sh"

die() { print -u2 -- "build: $1"; exit 3 }
differ() { print -u2 -- "build: $1"; exit 1 }

command -v uv >/dev/null || die "uv is not installed"
command -v sqlite3 >/dev/null || die "sqlite3 is not installed"

# Read the name without importing the package: importing writes a bytecode cache, and a stale
# one answers for a source file that has just changed.
db_name=$(python3 - "$ROOT/scry_kb_data/__init__.py" <<'PY'
import re
import sys

text = open(sys.argv[1], encoding="utf-8").read()
found = re.search(r'^DB_NAME = "([^"]+)"$', text, re.M)
if found is None:
    sys.exit(3)
print(found.group(1))
PY
) || die "scry_kb_data does not name its base"
version=${db_name#scry-kb-}
version=${version%.sqlite}

for tree in "$KB_CORE_TREE" "$KB_DX_TREE" "$KB_MAME_TREE"; do
  git -C "$tree" rev-parse --git-dir >/dev/null 2>&1 || die "no checkout at $tree; set KB_TREES"
  dirty=$(git -C "$tree" status --porcelain) || die "$tree: git could not read its state"
  [ -z "$dirty" ] || die "$tree is not clean; commit or stash its changes first"
done
core_commit=$(git -C "$KB_CORE_TREE" rev-parse HEAD) || die "scry-core: no HEAD"
dx_commit=$(git -C "$KB_DX_TREE" rev-parse HEAD) || die "scry-dosbox-x: no HEAD"
mame_commit=$(git -C "$KB_MAME_TREE" rev-parse HEAD) || die "scry-mame: no HEAD"
core_tag=$(git -C "$KB_CORE_TREE" describe --tags --exact-match --match 'v*') \
  || die "$KB_CORE_TREE is not at a release tag; the manifest names one"

work=$(mktemp -d "${TMPDIR:-/tmp}/scry-kb-build.XXXXXX") || die "no temporary directory"
trap 'rm -rf "$work"' EXIT

PYTHONDONTWRITEBYTECODE=1 uv run --project "$KB_CORE_TREE" --no-sync \
  python -m scry_core.knowledge.build --trees "$KB_TREES" \
  --out "$work/base.sqlite" --manifest "$work/manifest.json" || {
  rc=$?
  if [ "$rc" -eq 3 ]; then
    die "the builder could not read a tree, a file or a lock"
  fi
  die "the builder did not write the base (exit $rc)"
}

# The release facts the builder cannot know: the version it publishes and the commits it read.
python3 - "$work/manifest.json" "$version" "$core_tag" "$core_commit" "$dx_commit" "$mame_commit" <<'PY' \
  || die "the manifest could not be extended"
import json
import sys

path, version, tag, core, dx, mame = sys.argv[1:]
with open(path, encoding="utf-8") as handle:
    manifest = json.load(handle)
manifest["release"] = {
    "kb_version": version,
    "core": {"tag": tag, "commit": core},
    "servers": {"scry-dosbox-x": dx, "scry-mame": mame},
}
with open(path, "w", encoding="utf-8", newline="\n") as handle:
    json.dump(manifest, handle, indent=1, sort_keys=True)
    handle.write("\n")
PY

integrity=$(sqlite3 "$work/base.sqlite" 'PRAGMA integrity_check;') \
  || die "sqlite3 could not read the base"
[ "$integrity" = "ok" ] || die "integrity_check: $integrity"

PYTHONDONTWRITEBYTECODE=1 uv run --project "$KB_CORE_TREE" --no-sync \
  python -m scry_core.knowledge.build \
  --check "$work/base.sqlite" --manifest "$work/manifest.json" || {
  rc=$?
  if [ "$rc" -eq 1 ]; then
    differ "the file and the manifest differ"
  fi
  die "the check could not read the file or the manifest (exit $rc)"
}

# One base per release: the file that is replaced leaves, so the package never ships two.
db="$ROOT/scry_kb_data/$db_name"
for old in "$ROOT"/scry_kb_data/scry-kb-*.sqlite(N); do
  [ "$old" = "$db" ] || rm -f -- "$old"
done
mv "$work/base.sqlite" "$db" || die "could not install $db"
mv "$work/manifest.json" "$ROOT/scry_kb_data/manifest.json" \
  || die "could not install the manifest; $db is in place without it"

# The bytes that landed are the bytes that were checked.
PYTHONDONTWRITEBYTECODE=1 uv run --project "$KB_CORE_TREE" --no-sync \
  python -m scry_core.knowledge.build --check "$db" \
  --manifest "$ROOT/scry_kb_data/manifest.json" || {
  rc=$?
  if [ "$rc" -eq 1 ]; then
    differ "$db and the installed manifest differ"
  fi
  die "the installed file or manifest could not be read (exit $rc)"
}

entries=$(sqlite3 "$db" 'SELECT COUNT(*) FROM entry') || die "sqlite3 could not read the base"
dictionaries=$(sqlite3 "$db" 'SELECT COUNT(*) FROM dictionary') || die "sqlite3 could not read the base"
print -r -- "$db"
print -r -- "sha256 $(shasum -a 256 "$db" | cut -d' ' -f1)"
print -r -- "$entries entries, $dictionaries dictionaries, integrity ok, the manifest matches"
