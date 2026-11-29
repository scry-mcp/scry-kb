---
name: kb-update
description: Turn a move of the emulator's pin into a plan for the owner. Run restamp.py against the emulator's tree at the new ref, read its report, and say which dictionaries reopen, which rows need a reader and what the move costs, with the commands that carry it out. Use when DOSBox-X or MAME moves and the lines the knowledge base cites move with it.
---

# Updating the knowledge base for a pin move

A row's evidence is the text at a place in the emulator's source, and its digest is of that text.
The line numbers are only where the text sits today. So a pin move leaves each cited span in one
of three states, and `restamp.py` writes them into a report:

- `unchanged`: the same text at the same lines. Nothing to do.
- `moved`: the same text at other lines. The digest still holds, so only the quote's `lines` are
  rewritten: no reopen, no reader, no seal.
- `changed`: the text at the cited place is not the text the row cites. The row reopens and a
  person reads it again.

The owner gets one plan: which dictionaries reopen, which rows change, what each kind costs, and
the commands. Never regenerate a capture and never edit the emulator's tree: a capture that
changes invalidates every citation resting on it.

## 1. Read the pin and the new ref

The pin is `PINS` in the package that holds the shared dictionaries
(`src/scry_core/knowledge/shared.py`): a commit for `dosbox-x`, a tag for `mame`. The new ref is
the release the owner is moving to, named by the emulator's release notes or changelog. The
changelog is what tells the owner a move is wanted; it is not parsed, because a line moved or
changed is decided by the text, not by what the release says.

The tree at the new ref:

- `dosbox-x`: a checkout that holds both refs (`git fetch` in the checkout the harness names).
  Both are read with `git show <ref>:<file>`.
- `mame`: the files of the new tag at their own paths, as `KB_MAME_SRC` holds the current tag's.

## 2. Run restamp

```sh
python3 harness/restamp.py dosbox-x \
    --pin <pin> --new-ref <new ref> --tree <checkout> --report-dir <report directory>
```

```sh
python3 harness/restamp.py mame \
    --pin <tag> --new-ref <new tag> --tree <tree of the new tag> --report-dir <report directory>
```

Exit 0 is a report, 1 is a report that also holds a fault of the base, 3 is INVALID: no dictionary
cites the emulator, or a source or a dictionary could not be read. A fault means a quote does not
give its digest at the *old* pin, so the base was stale before the move: fix that first, and the
move is not the cause.

The report is `<report directory>/<emulator>-<pin7>-to-<ref7>.md`. Its header counts the quotes,
the files and the three outcomes; `## Which need a person` is one row per dictionary with its
moved and changed counts; each dictionary's section groups the findings by entry and row, and a
changed row shows the cited text and what stands there now.

## 3. The plan for the owner

Write it from the report and keep it to what the owner decides:

- **Which dictionaries reopen**, one line each: the dictionary, the changed rows it holds, and the
  rows' subjects. Only a dictionary with a changed quote reopens.
- **Which rows need a reader**, by id and row number, with the sentence the row says, so the
  owner can see what is at stake.
- **What it costs**: the moved quotes are one mechanical `lines` rewrite each, no reader; the
  changed rows are one reader each; the seal needs a reader other than the writer. Quote the
  report's own counts; do not estimate.
- **What is not touched**: the captures, the official documents, the rows of the other emulator.

If the report has zero findings, say so and stop: the pin moves without a row changing.

Before the plan goes out, regenerate the inventory and run its check:

```sh
python3 harness/inventory.py --write
python3 harness/inventory.py
```

## 4. Carry it out

**Moves.** For each moved quote, rewrite its `lines` to the report's new span; the digest does not
change, because the text did not. Then prove it:

```sh
python3 harness/rows.sh check <dictionary>
```

**Index.** The rows contract holds every quote to the tree's committed index
(`knowledge_index/quotes.json`), so after a pin move write it again:

```sh
python3 harness/rows.sh index <package>/knowledge_rows --out <package>/knowledge_index/quotes.json
```

**Changes.** Reopen the rows at fault, then read each one again against the code at the new pin
and rewrite its `lines`, `text` and digest, or its note, as the code now says. The digest is the
one `harness/rows.sh quote <ref> <lines>` prints for the span; `rows.sh check` reports "no longer
gives its digest" until it is written, and `--stamp` only fills a missing digest, never a stale
one:

```sh
python3 harness/rows.sh reopen <dictionary> <entry>... \
    --lock <tree>/knowledge_index/rows-lock.json --part <emulator> \
    --row <n> --by <who> --why "<what the pin move changed>"
```

**Seal.** A reader who did not write the part seals it, after the rows are rewritten:

```sh
python3 harness/rows.sh seal <dictionary> <entry>... \
    --lock <tree>/knowledge_index/rows-lock.json --part <emulator> \
    --by <reader> --writer <writer>
```

**The report covers row quotes only.** A region or a closure carries no digest: a move that
shifts its `lines` is red in `rows check` as items no row closes, so those spans are rewritten
from the check's own output, not from the report.

**Check.** Without `--partial`, every dictionary of the tree:

```sh
python3 harness/rows.sh check <dictionary>
```

Exit 0 is closed. A quote that "no longer gives its digest" after a move is a span the report
should have listed: rerun restamp and compare before editing the row again.

Then regenerate the inventory and run its check:

```sh
python3 harness/inventory.py --write
python3 harness/inventory.py
```
