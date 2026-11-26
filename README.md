# scry-kb

The private home of the method that produced the SCRY knowledge base, and of the material the
base was written from. The base itself ships inside the SCRY MCP servers; this repository keeps
the harness that wrote it, the reports of how each slice was judged, and the sources every row
cites, so a later run reads the same thing the first one did.

It is private. Nothing here is published and no release is made from it.

## What is here

| Folder or file | Holds |
|---|---|
| `harness/` | the scripts, the writer, reader and corrector mandates, the smoke cases and the pin-move skill |
| `reports/` | the report files of every slice, one folder per block, with `slices.tsv`, `status.tsv` and the block reports beside them |
| `documents/` | the captures byte for byte, and the PDFs and HTML pages they were captured from (two scans recompressed to fit the repository) |
| `sources/rbil61/` | Ralf Brown's Interrupt List, the pinned release |
| `sources/mame0289.tar.gz` | the pinned MAME release, the tree every MAME citation is read from |
| `manifest.tsv` | the chain of each document: URL, the original's SHA-256, the stored file's SHA-256, the capture's SHA-256 and the tool that made it |
| `sources.tsv` | the SHA-256 of every other file kept here, the tarball included |
| `fetch.py` | checks both manifests, rebuilds the MAME tree, and downloads a document or the tarball again |

## The chain of a document

A capture is the text a row quotes, and its SHA-256 is what a citation rests on. So a capture is
never regenerated from a recompressed PDF: that would change the lines and invalidate every
quote. Each row of `manifest.tsv` says, for one document:

- `url` and `archive`: where the official document came from.
- `original_sha256`: the source document as it was downloaded, the value the server's document
  table holds. For a page rather than a PDF, this is the HTML or XHTML file itself.
- `stored_sha256`: the file kept in `documents/`. It equals the original unless the PDF was
  recompressed to fit the repository's size limit; then it is the recompressed file, and the
  original hash still names the source it came from.
- `capture_sha256`: the stored capture, `documents/<document>`.
- `tool` and `tool_version`: the program that made the capture.

## Checking the material

```sh
python3 fetch.py --verify
python3 fetch.py --materialise /tmp/mame
python3 fetch.py --download 8237A
python3 fetch.py --download-tarball
```

`--verify` hashes every file in both manifests and exits 0 only when all of them match.
`--materialise DIR` checks the tarball's hash and extracts `DIR/mame-mame0289`, the tree the
rows tool reads. `--download` fetches a document from its recorded URL, falling back to the
archive URL, and compares it with `original_sha256`.

## The three knobs

The harness reads its layout from three environment variables, each defaulting to this fleet's
layout. A run elsewhere sets the three and nothing else changes.

| Knob | Default | Holds |
|---|---|---|
| `KB_STATE` | `~/.local/state/scry/kb-groups` | the lanes, `slices.tsv`, `status.tsv`, `logs/`, `unreadable.txt`, the one-off records |
| `KB_SOURCES` | `~/.local/state/scry` | the working copy of the material: `sources/mame-mame0289`, `sources/rbil61`, `documents/` |
| `KB_TREES` | `~/Code` | the three knowledge worktrees and `dosbox-x-presence` |

The shell scripts source `harness/lib.sh`; the Python ones import `harness/kb_paths.py`. Both
resolve the same layout, so a change to one is a change to the other. `harness/README.md`
describes each script.

## What the state folder holds, and what it does not

The archived material lives in this repository. The state folder holds only what a run needs
while it runs: the captures and Ralf Brown's list under `KB_SOURCES`, the lanes under
`KB_STATE`, and the three worktrees under `KB_TREES`. It does not keep the MAME source tree: the
tree is rebuilt from the tarball with `fetch.py --materialise`. A run's model transcripts are
written under `KB_STATE`, one folder per step; they are the run's scratch and are pruned once a
phase's reports are archived.

To run the rows tool against MAME, rebuild the tree where `KB_SOURCES` expects it:

```sh
python3 fetch.py --materialise ~/.local/state/scry/sources
harness/rows.sh check --partial <dictionary>
```

A run that points `KB_SOURCES` at a folder holding `documents/`, `sources/rbil61/` and
`sources/mame-mame0289/` needs nothing more: `harness/rows.sh` reads those three.

## Checking the harness

```sh
zsh harness/smoke/run.sh
(cd ../scry-core-knowledge && PYTHONPATH=src uv run --no-sync python -m pytest \
    "$OLDPWD/harness/test_restamp.py" -q -p no:reply_shapes -p no:cacheprovider)
```

The smoke cases run one case per script and print `PASS` or `FAIL` for each; the run exits
non-zero if any failed. Most use a throwaway state and fake trees, and the few that need the
shared package read the three real worktrees, Ralf Brown's list and the captures read-only, so
the whole run needs this fleet's layout and `uv`. It starts no model. `harness/restamp.py`
carries its own cases, which build their fixtures with the shared package's `stamp`; that is why
they run from the scry-core worktree, whose pytest guard is disabled for this run so it does not
judge a tree other than its own.
