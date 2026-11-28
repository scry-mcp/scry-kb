# The knowledge-base harness

The scripts that ran the SCRY-MCP knowledge base: one lane of slices through writer, reader
and corrector, the seal of what a slice wrote, and the tables each slice keeps. They live in
this repository, beside the material the base was written from, so a later run reads the same
harness the previous one ran and not a copy left loose in a state directory.

## What it needs

Three knobs, each with this fleet's layout as its default:

| Knob | Default | Holds |
|---|---|---|
| `KB_STATE` | `~/.local/state/scry/kb-groups` | the lanes, `slices.tsv`, `status.tsv`, `logs/`, `unreadable.txt`, the one-off records |
| `KB_SOURCES` | `~/.local/state/scry` | the pinned material: `sources/mame-mame0289`, `sources/rbil61`, `documents/` |
| `KB_TREES` | `~/Code` | the three knowledge worktrees and `dosbox-x-presence` |

The shell scripts source `lib.sh`; the Python ones import `kb_paths.py`. Both resolve the same
layout, and a change to the layout changes both. The worktrees are
`scry-core-knowledge` (which holds the rows tool), `scry-dosbox-x-knowledge` and
`scry-mame-knowledge`.

The writer, reader, corrector and fix-up mandates are in `mandates/`; the lane reads them from
there. `unreadable.txt` stays in `KB_STATE` because it is a record of what was tried. The
pin-move skill is the `kb-update` skill the session tooling carries; it reads `restamp.py`'s
report and turns it into a plan for the owner.

## The scripts

| Script | What it does |
|---|---|
| `lane.sh <lane> [max]` | runs a lane's slices in order: writer, check, reader, corrector, check |
| `inventory.py [--write]` | writes `INVENTORY.md` from the three trees' dictionaries and `manifest.tsv`; without `--write` it compares and fails when they differ |
| `rows.sh <subcommand> ...` | the integrated rows tool with the pinned sources |
| `restamp.py <emulator> --pin <pin> --new-ref <ref> --tree <checkout> [--report-dir <dir>]` | which cited lines a pin move leaves unchanged, moves or changes, grouped by dictionary and row, with both texts |
| `slice_complete.py <slice> <folder>` | exit 1 unless every key of `entries.tsv` is written, ranged, or covered by `merged.tsv` |
| `reader_list.py <slice> <folder>` | writes `reader-entries.tsv`: the listed ids plus each merged key's covering entry |
| `carry.py <lane>` | an unfinished slice's keys move to the lane's next slice |
| `seal.py [prefix] [--dry]` | seals every written entry, part by part, for its slice's reader |
| `consolidate.py [prefix]` | copies the lanes' dictionaries into their trees, merging the tables |
| `sync_lanes.py` | copies each tree's settled dictionaries back into its lanes |
| `recheck.py` | runs `rows check --partial` over every finished slice's dictionaries |
| `unsealed.py`, `unsealed_parts.py <tree>` | list what has no seal, or whose seal changed |
| `base_state.py` | counts each tree's served, held-back and unsealed entries |
| `second.sh <slice> [rerun]` | a second corrector from the sample reader's verdicts |
| `local_candidates.sh <lane> <slice>` | the local model copies datasheet or device-table lines into `candidates.md` |

`merged.tsv` is a slice's record of one entry covering several listed keys: one line per key,
`<dictionary>	<listed key>	<covering entry key>`, no header. The writer mandate says when to
write it; `slice_complete.py`, `carry.py`, `seal.py`, `reader_list.py` and `lane.sh` read it, and the reader is
handed the covering entry.

## Checking the harness

`smoke/run.sh` runs one case per script and prints `PASS` or `FAIL` for each; the run exits
non-zero if any failed. Most cases use a throwaway `KB_STATE` and fake trees; the few that need
`scry_core` or the real dictionaries read the three real worktrees, Ralf Brown's list and the
captures read-only, so the whole run needs this fleet's layout. It starts no model.
`restamp.py` carries its own cases in `test_restamp.py`. The inventory case runs
`inventory.py` against the real trees and fails when `INVENTORY.md` is out of date.

```sh
zsh harness/smoke/run.sh
(cd ../scry-core-knowledge && PYTHONPATH=src uv run --no-sync python -m pytest \
    "$OLDPWD/harness/test_restamp.py" -q -p no:reply_shapes -p no:cacheprovider)
```
