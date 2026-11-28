# Closing the `state` items of entries already written

The tool gained one kind of owed item after these entries were written. Read first, in
`scry-core-knowledge's `docs/new-emulator.md``, what a `state` item is and how it closes,
then `harness/mandates/writer.md` (its rules bind you).

A `state` item says: this entry's code hands out a member (returns it, or puts it in a
guest register), and another function of the same file writes that member. The fact the
entry may be missing lives in that other function: the count that reads 0xFFFF after
terminal count, the flag set only with its enable bit. For each open `state` item of the
dictionaries your dispatch line names:
- read the function it names, where it writes the member, and when;
- if what it does is something the document's rows speak of, give the row its verdict from
  that code or add the lines to the verdict it has; if the document does not speak of it,
  write an `extra` note that says what the function does to the member, citing it; if it
  departs from a row, a `differs` note;
- if the write changes nothing a program can see through this entry (a reset to the same
  power-on value another row already states, a save-state restore), close it with the
  reason the format gives for code that shows nothing new, never with a sentence.
An open `lookup` item is the other new kind and is yours too: the entry's code reads a table
by an index it computes, and the table's definition is owed. Close it with the row or note
that says what the table gives (quoting the table's lines), or, when another entry of the
dictionaries beside this one already holds those lines, with a `parent` closure naming it.

Change no row for any other reason. `rows check --partial` must end at exit 0 for each
dictionary. Regenerate `review-<dictionary>.txt` in the slice's folder.

Your last message, in English: `SLICE`, per dictionary the items closed by a new row, by a
note, by a closure, and the exit code; `QUESTIONS` for an item you believe the tool should
not owe, with its line. No commit, no test, no other model, never a question to the owner.
