# scry-kb

**The method that wrote the SCRY knowledge base, and the material every row of it cites.**

The knowledge base ships inside the SCRY MCP servers. This repository keeps how it was written
and how it is kept honest: the harness that ran the lanes, the reports of how each slice was
judged, and the sources each row quotes.

## What is here

| Path | Holds |
|---|---|
| `harness/` | the scripts, the writer, reader and corrector mandates, the smoke cases and the pin-move skill |
| `reports/` | the record of every slice, one folder per block, with the lane map and the block reports |
| `documents/` | the captures and the pages they were captured from |
| `sources/rbil61/` | Ralf Brown's Interrupt List, the pinned release |
| `sources/mame0289.tar.gz` | the pinned MAME release, the tree every MAME citation is read from |
| `manifest.tsv` | each document's origin and its hashes, the chain of custody from the page to the capture |
| `sources.tsv` | the SHA-256 of every other file kept here |
| `fetch.py` | checks both manifests, rebuilds the MAME tree, and downloads a document or the tarball again |
| `INVENTORY.md` | what the base holds, generated from the three knowledge trees |

## Where the figures are

Every count lives in `INVENTORY.md`: the dictionaries of each tree, their entries and rows, and
the documents grouped by the machine they serve. The file is generated, so a number is never
typed by hand here or there.

```sh
python3 harness/inventory.py           # fails when the file is out of date
python3 harness/inventory.py --write   # regenerates it
```

## Using the material

```sh
python3 fetch.py --verify
python3 fetch.py --materialise DIR
python3 fetch.py --download NAME
```

`--verify` hashes every file in both manifests and exits 0 only when all of them match.
`--materialise DIR` checks the tarball and extracts `DIR/mame-mame0289`, the tree the rows tool
reads. `--download` fetches a document from its recorded URL, falling back to the archive URL,
and compares it with the original hash.

## Checking the harness

```sh
zsh harness/smoke/run.sh
```

The smoke cases run one case per script and print `PASS` or `FAIL` for each; the run exits
non-zero if any failed. `harness/README.md` describes the scripts and `harness/inventory.py`.

## The three knobs

The harness reads its layout from three environment variables, each defaulting to this fleet's
layout. A run elsewhere sets the three and nothing else changes.

| Knob | Default | Holds |
|---|---|---|
| `KB_STATE` | `~/.local/state/scry/kb-groups` | the lanes, the slice tables, the logs and the run's records |
| `KB_SOURCES` | `~/.local/state/scry` | the working copy of the material |
| `KB_TREES` | `~/Code` | the three knowledge worktrees and the DOSBox-X checkout |

The shell scripts source `harness/lib.sh`; the Python ones import `harness/kb_paths.py`. Both
resolve the same layout, so a change to one is a change to the other.

## Notices

Ralf Brown's list, MAME and the documents each keep the terms of their origin. `NOTICE` states
them, and `manifest.tsv` is the chain of custody from a publisher's page to the capture a row
quotes. A capture is never regenerated.

Developed by Optimiza ([Marcos Hernández](https://www.linkedin.com/in/optimiza/)), in collaboration with [MS-DOS Club](https://msdos.club) and its [podcast](https://www.ivoox.com/podcast-ms-dos-club_sq_f11160693_1.html).
