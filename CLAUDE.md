# scry-kb

Context for a coding assistant working on this repository. The documentation starts at
`README.md`; this file says what the repository is, how to check a change, and where its rules
live.

## What this repository is

The home of the method that produced the SCRY knowledge base: the harness, the mandates that
ran the lanes, the reports of how each slice was judged, and the material every row cites. It
is also where the base is published: `scry-kb-data` is one SQLite file and its manifest, built
by `scry-core`'s builder and consumed by the servers and the site. A patch release corrects the
file, a minor adds entries, a dictionary or the values of an empty column, a major changes the
schema.

## Checking a change

```sh
python3 fetch.py --verify
python3 harness/inventory.py
./harness/build.sh
zsh harness/smoke/run.sh
# the restamp's cases build fixtures with the shared package, so they run from its checkout
(cd ../scry-core && PYTHONPATH=src uv run --no-sync python -m pytest \
    "$OLDPWD/harness/test_restamp.py" -q -p no:reply_shapes -p no:cacheprovider)
```

`fetch.py --verify` hashes every file in `manifest.tsv` and `sources.tsv`; it is the check that
matters here, because a changed byte invalidates the citations resting on it. If you add a
document or change a stored file, update the manifest in the same commit.

`harness/inventory.py` compares `INVENTORY.md` with what the three trees and the manifest would
produce and exits non-zero when they differ; regenerate it with `--write` in the same commit
that moves a dictionary. The smoke run holds that comparison as a case.

`harness/build.sh` rebuilds the published base and checks it against its manifest; it needs the
three checkouts clean and `scry-core` at a release tag. A release moves the version in
`scry_kb_data/__init__.py` and rebuilds. The release also attaches the package as a wheel
(`uv build --wheel`): the servers install it from the release's URL, because a clone of this
repository needs git-lfs. A file attached to a release is never replaced, since the
consumers' locks pin its hash; a corrected wheel is a new release.

## How work is done here

- English everywhere: code, comments, documents, commit messages.
- Conventional Commits; the body says why.
- Never regenerate a capture: every quote in a server's row is a digest of the capture's lines.
- A new test is seen failing first, by breaking the line it covers.
- No new check, hook or CI step is added without the maintainers asking for it.

## Rules

Path-scoped rules live in `.claude/rules/` and load when a file they govern is opened:
`knowledge-harness.md` for the harness and `public-face.md` for the public documents. The
method's own rules are below.

## The knowledge-base method

Three environment variables decide every path, and nothing else does; `harness/README.md` gives
them, what each holds and their defaults, and `harness/lib.sh` resolves them. The captures are
immutable: a server's row quotes a capture's lines, so a capture is never regenerated or edited.

- Smoke cases: `zsh harness/smoke/run.sh`; a case that cannot run is `BLOCKED`, never green.
- Restamp cases: `harness/test_restamp.py`, run from the scry-core checkout as `harness/README.md`
  shows.
- Records: `reports/<block>/<lane>/<slice>/` for each slice, `reports/map/` for the lane map,
  `harness/mandates/` for the mandates the lanes read, `.claude/skills/kb-update/` for the
  pin-move skill.
- Material: `documents/` and `sources/` here are the archive; `fetch.py --verify` checks every
  hash, and `fetch.py --materialise "$KB_SOURCES/sources"` extracts `mame-mame0289` under it,
  which is the tree the rows tool reads.
- Inventory: `INVENTORY.md` is generated from the three trees and `manifest.tsv`; move it with
  `harness/inventory.py --write` and let `harness/smoke/run.sh` hold the comparison.

## The lane protocol

A lane is a queue of slices in `slices.tsv`; `lane.sh` runs one after another. In a slice the
writer fills the dictionary's entries from the captures, `slice_complete.py` refuses it while a
listed key is unwritten, a reader that did not write it checks each row against its source, a
corrector fixes what the reader finds, and `slice_complete.py` runs again. `carry.py` moves an
unfinished slice's keys to the next one; `seal.py` seals written entries with a reader other than
the writer; `consolidate.py` copies the lanes' dictionaries into the trees and `sync_lanes.py`
copies a tree's settled dictionaries back. The mandates the writer, reader and corrector run
under are in `harness/mandates/`.

## The pin move

When DOSBox-X or MAME moves, the lines a row cites move with it. `.claude/skills/kb-update/`
holds the procedure: `harness/restamp.py` reports which quotes are unchanged, moved or changed,
and the skill turns that report into a plan for the owner. Its last step regenerates the
inventory and runs its check.
