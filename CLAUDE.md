# scry-kb

Context for a coding assistant working on this repository. The documentation starts at
`README.md`; this file says what the repository is, how to check a change, and where its rules
live.

## What this repository is

The private home of the method that produced the SCRY knowledge base: the harness, the mandates
that ran the lanes, the reports of how each slice was judged, and the material every row cites.
The base ships inside the SCRY MCP servers; this repository is how it was written and how it is
kept honest. It is public: it publishes nothing of its own and makes no release.

## Checking a change

```sh
python3 fetch.py --verify
python3 harness/inventory.py
zsh harness/smoke/run.sh
# the restamp's cases build fixtures with the shared package, so they run from its worktree
(cd ../scry-core-knowledge && PYTHONPATH=src uv run --no-sync python -m pytest \
    "$OLDPWD/harness/test_restamp.py" -q -p no:reply_shapes -p no:cacheprovider)
```

`fetch.py --verify` hashes every file in `manifest.tsv` and `sources.tsv`; it is the check that
matters here, because a changed byte invalidates the citations resting on it. If you add a
document or change a stored file, update the manifest in the same commit.

`harness/inventory.py` compares `INVENTORY.md` with what the three trees and the manifest would
produce and exits non-zero when they differ; regenerate it with `--write` in the same commit
that moves a dictionary. The smoke run holds that comparison as a case.

## How work is done here

- English everywhere: code, comments, documents, commit messages.
- Conventional Commits; the body says why.
- Never regenerate a capture: every quote in a server's row is a digest of the capture's lines.
- A new test is seen failing first, by breaking the line it covers.
- No new check, hook or CI step is added without the maintainers asking for it.

## Rules

Path-scoped rules live in `.claude/rules/` and load when a file they govern is opened:
`knowledge-harness.md` for the harness. The method's own rules are below.

## The knowledge-base method

Three environment variables decide every path, and nothing else does:

| Knob | Default | Holds |
|---|---|---|
| `KB_STATE` | `~/.local/state/scry/kb-groups` | the lanes, `slices.tsv`, `status.tsv`, `logs/`, `unreadable.txt` |
| `KB_SOURCES` | `~/.local/state/scry` | the working copy: `sources/mame-mame0289`, `sources/rbil61`, `documents/` |
| `KB_TREES` | `~/Code` | the three knowledge worktrees and `dosbox-x-presence` |

`harness/lib.sh` and `harness/kb_paths.py` resolve the same layout from them. The captures are
immutable: a server's row quotes a capture's lines, so a capture is never regenerated or edited.

- Smoke cases: `zsh harness/smoke/run.sh`; a case that cannot run is `BLOCKED`, never green.
- Restamp cases: `harness/test_restamp.py`, run from the scry-core worktree as `README.md` shows.
- Records: `reports/<block>/<lane>/<slice>/` for each slice, `reports/map/` for the lane map,
  `harness/mandates/` for the mandates the lanes read, `.claude/skills/kb-update/` for the
  pin-move skill.
- Material: `documents/` and `sources/` here are the archive; `fetch.py --verify` checks every
  hash, and `fetch.py --materialise DIR` rebuilds the MAME tree the rows tool reads.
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
