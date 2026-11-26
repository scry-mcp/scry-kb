# Integration: one callee table per tree, and every dictionary closing

The knowledge base's entries were written in slices under
`"$KB_STATE"/lanes/<lane>/pkg/`, each lane with its own callee table and
its document table. They are now copied into this tree's `knowledge_rows/` (the copy is
done). Two things are left, and both are yours:

1. **The callee table disagrees with itself.** Merging the lanes' tables, a key sometimes
   holds two different decisions (`real_writeb: none:accessor` in one lane, `writes` in
   another; `from_ticks: engine` and `none:libc`; `device_reset: open` and `engine`...).
   The merge kept whichever came first alphabetically, which is not a decision. For each
   key whose lanes disagree, read the function in the pinned source and settle it by what
   the code does: `writes` if it writes the guest's or the chip's state, `none:<how>` if it
   reads nothing and writes nothing, `engine` for the emulator's own machinery, `open` when
   this tree's entry holds its body as a region, `shared:<entry id>` when another entry
   does. The lanes' tables are beside each lane's dictionaries; list every key you settled
   and what the code shows.
2. **Every dictionary must close.** Run, for each dictionary of this tree:
   `uv run python -m scry_core.knowledge.rows --mame "$KB_SOURCES"/sources/mame-mame0289
   --dosbox "$KB_TREES"/dosbox-x-presence --rbil "$KB_SOURCES"/sources/rbil61
   --datasheets "$KB_SOURCES"/documents check --partial <dictionary>`
   (run from `the scry-core-knowledge worktree`, which holds the tool; that tree is
   not yours to change). Where your settled decision changes a dictionary's closure, fix
   the closure, not the sentence: if a call now writes, a row that cited it as an effect
   uses the call with `writes`, and one that had closed it `unfollowed` is opened and closed
   by what the code shows; if a call no longer writes, the reverse. Change a row's text only
   where its citation was wrong, and say so. Where a fault needs a document that is not in
   the table, or a decision between two correct behaviours, stop that dictionary and put it
   under QUESTIONS with the line and the two readings.
3. What is NOT yours: no new entry, no new row about something the entry never had, no
   change of the rules of `rows check`, no release. `docs/new-emulator.md` in this tree is
   the format's contract; read it first.

Leave in your scratch: `settled.tsv` (key, lanes' values, what the code shows, the value
chosen) and `check-<dictionary>.txt` per dictionary. Your last message, in English:
`TREE`, the number of keys settled, `CHECK` (each dictionary, its exit code and TOTAL line),
`QUESTIONS` (each dictionary left red, with why), `ROWS CHANGED` (count and the reason).
