# The knowledge-base harness

The scripts that ran the SCRY-MCP knowledge base: one lane of slices through writer, reader and
corrector, the seal of a slice's work, and the tables each slice keeps. They live here, beside the
material they were written from, so a later run reads the same harness and not a copy left loose
in a state directory.

## What it needs

The harness reads its layout from these environment variables, each defaulting to this fleet's:

| knob | default | holds |
|---|---|---|
| `KB_STATE` | `scry/kb-groups` under the XDG state directory | the lanes, `slices.tsv`, `status.tsv`, `logs/`, `unreadable.txt`, the one-off records |
| `KB_SOURCES` | `scry` under the XDG state directory | the pinned material: `sources/mame-mame0289`, `sources/rbil61`, `documents/` |
| `KB_TREES` | the directory beside this repository | the three knowledge checkouts and `dosbox-x-presence` |

The shell scripts source `lib.sh`; the Python ones import `kb_paths.py`. Both resolve the same
layout, and a change to the layout changes both. The checkouts are `scry-core` (which holds the
rows tool), `scry-dosbox-x` and `scry-mame`.

`build.sh` needs `uv` and `sqlite3`, and the three checkouts clean with `scry-core` at a release
tag: the manifest records the commit every tree was read at.

The writer, reader, corrector and fix-up mandates are in `mandates/`; the lane reads them from
there. `unreadable.txt` stays in `KB_STATE` because it is a record of what was tried. The
pin-move skill is the `kb-update` skill the session tooling carries; it reads `restamp.py`'s
report and turns it into a plan for the owner.

## The scripts

| Script | What it does |
|---|---|
| `build.sh` | builds the published base from the three trees, checks `integrity_check` and the manifest, and writes `scry_kb_data/` |
| `lane.sh <lane> [max]` | runs a lane's slices in order: writer, check, reader, corrector, check |
| `inventory.py [--write]` | writes `INVENTORY.md` from the three trees' dictionaries and `manifest.tsv`; without `--write` it compares and fails when they differ |
| `port_devices.py --out <tsv> --raw <json>` | which ports of the served `port` entries DOSBox-X answers under each device setting, through its MCP server, headless (`--server`, `DOSBOX_X_BINARY`) |
| `port_marks.py [--marks <tsv>] [--rows <dir>] [--source <dir>]` | each `port` entry's `device` against `port_devices.py`'s table: a device answers when installed and stops when not, and each citation exists |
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

`smoke/run.sh` runs a case per lane and table script, printing `PASS` or `FAIL` for each and exiting non-zero if
any failed. It starts no model, and most cases use a throwaway `KB_STATE` and fake trees. The few
needing `scry_core`, the real dictionaries or the captures read the real checkouts and Ralf
Brown's list read-only, so the whole run needs this fleet's layout.

`restamp.py` carries its own cases in `test_restamp.py`. The inventory case runs `inventory.py`
against the real trees and fails when `INVENTORY.md` is out of date. `build.sh` is its own check:
it builds the base and compares the file with its manifest.

```sh
zsh harness/smoke/run.sh
(cd ../scry-core && PYTHONPATH=src uv run --no-sync python -m pytest \
    "$OLDPWD/harness/test_restamp.py" -q -p no:reply_shapes -p no:cacheprovider)
```
