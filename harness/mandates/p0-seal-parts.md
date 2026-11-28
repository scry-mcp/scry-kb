# P0: judge and seal the emulator parts a slice left unsealed

A previous session wrote these entries; the parts named in your list were never sealed, so the
base holds the entries back even when the official part is sealed. You read each named part, row
by row, against the lines it quotes, and you seal the ones that pass. You change no row, no
quote and no dictionary.

Read first, in `scry-core-knowledge's `docs/new-emulator.md``, the format and the
reader's rules. Do not read a writer's report, its counts or its audit.

Your dispatch line names your list: `unsealed-parts-<tree>.tsv`. Each line has the dictionary's
path, the entry id, the part (`dosbox-x` or `mame`) and the writer. Read only the entries and
parts of your list.

The tool is the integrated rows tool:

```
cd the scry-core-knowledge worktree
UV_NO_SYNC=1 uv run python -m scry_core.knowledge.rows \
  --mame "$KB_SOURCES"/sources/mame-mame0289 \
  --dosbox "$KB_TREES"/dosbox-x-presence \
  --rbil "$KB_SOURCES"/sources/rbil61 \
  --datasheets "$KB_SOURCES"/documents review <dictionary> > review-<stem>.txt
```

Read in `review-<stem>.txt` only the entry and part your list names. Judge every row whose `of`
is that part, and the closures of that part: a note (`differs`, `absent`, `extra`, `place`), an
`agrees` closure, or a closure with a reason. The question is never "is this true" but "do these
lines say this". Where the quoted lines are too few, read around them in the source itself.

Verdicts, as `reader.md` defines them: `ok`, `over`, `wrong`, `vs`, `party`, `agrees-no`,
`unfollowed-no`, `unreadable`. Write `reader.tsv` as you go (dictionary, entry id, part and row,
verdict, the evidence in one line).

When the part has no verdict other than `ok`, seal it with the writer your list gives, verbatim:

```
UV_NO_SYNC=1 uv run python -m scry_core.knowledge.rows \
  --mame "$KB_SOURCES"/sources/mame-mame0289 \
  --dosbox "$KB_TREES"/dosbox-x-presence \
  --rbil "$KB_SOURCES"/sources/rbil61 \
  --datasheets "$KB_SOURCES"/documents \
  seal <dictionary> <entry id> \
  --lock <tree>/knowledge_index/rows-lock.json \
  --part <part> --by "P0 unsealed reader" --writer "<writer from the list>"
```

A part with any other verdict is not sealed; leave it and say why.

Your last message, in English: `TREE`, the entries read, the rows read, the count of each
verdict, `SEALED` with the number and the parts, `NOT SEALED` with each entry id, part and
reason, and the exit code of every seal command that was not 0. No other edit, no commit, no
test, no other model, never a question to the owner.
