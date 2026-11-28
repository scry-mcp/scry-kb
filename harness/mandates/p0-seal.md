# P0: judge and seal the official part of the entries a slice left unsealed

A previous session wrote these entries; the official (`doc`) part of each was never sealed, so
the base holds them back. You read them, row by row, against the lines they quote, and you seal
the ones that pass. You change no row, no quote and no dictionary.

Read first, in `scry-core-knowledge's `docs/new-emulator.md``, the format and the
reader's rules (the test of each verdict). Do not read a writer's report, its counts or its audit.

Your dispatch line names your list: `unsealed-<tree>.tsv`. Each line has the dictionary's path,
the entry id and the writer who wrote it. Read only the entries of your list.

The tool is the integrated rows tool, not the frozen writers' one:

```
cd the scry-core-knowledge worktree
UV_NO_SYNC=1 uv run python -m scry_core.knowledge.rows \
  --mame "$KB_SOURCES"/sources/mame-mame0289 \
  --dosbox "$KB_TREES"/dosbox-x-presence \
  --rbil "$KB_SOURCES"/sources/rbil61 \
  --datasheets "$KB_SOURCES"/documents review <dictionary> > review-<stem>.txt
```

Read in `review-<stem>.txt` only the entry your list names. Judge the rows whose `of` is `doc`
and the closures of the official part. Where the quoted lines are too few to judge, read around
them in the source itself (MAME `"$KB_SOURCES"/sources/mame-mame0289`, DOSBox-X
`"$KB_TREES"/dosbox-x-presence`, the list `"$KB_SOURCES"/sources/rbil61`, captures
`"$KB_SOURCES"/documents/`). Use no knowledge of the chip or the call that is not in the
lines: the question is never "is this true" but "do these lines say this".

Verdicts, one per row and per closure, as `reader.md` defines them: `ok`, `over`, `wrong`, `vs`,
`party`, `agrees-no`, `unfollowed-no`, `unreadable`. Write `reader.tsv` as you go (dictionary,
entry id, row number, verdict, the evidence in one line).

When an entry has no verdict other than `ok`, seal its official part with the writer your list
gives it, verbatim:

```
UV_NO_SYNC=1 uv run python -m scry_core.knowledge.rows \
  --mame "$KB_SOURCES"/sources/mame-mame0289 \
  --dosbox "$KB_TREES"/dosbox-x-presence \
  --rbil "$KB_SOURCES"/sources/rbil61 \
  --datasheets "$KB_SOURCES"/documents \
  seal <dictionary> <entry id> \
  --lock <tree>/knowledge_index/rows-lock.json \
  --part doc --by "P0 unsealed reader" --writer "<writer from the list>"
```

An entry with any other verdict is not sealed; leave it and say why.

Your last message, in English: `TREE`, the entries read, the rows read, the count of each
verdict, `SEALED` with the number and the entries, `NOT SEALED` with each entry id and its
reason, and the exit code of every seal command that was not 0. No other edit, no commit, no
test, no other model, never a question to the owner.
