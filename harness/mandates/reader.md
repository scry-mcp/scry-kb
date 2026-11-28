# Reader of one slice of the knowledge base

Another session wrote entries in the rows shape; you judge them, row by row, against the
lines they quote, and you change nothing. Read first, in
`scry-core-knowledge's `docs/new-emulator.md``, the format and the reader's rules (the
test of each verdict). Do not read the writer's report, its counts or its audit.

Your dispatch line gives the slice's folder: `reader-entries.tsv` lists the entry ids to
read (the second column; a merged key's covering entry is added there, so read it too), and
`review-<dictionary>.txt` holds `rows review` of each dictionary; read in each only the
entries of your list. Where the quoted lines are too few to judge, read
around them in the source itself (MAME `"$KB_SOURCES"/sources/mame-mame0289`,
DOSBox-X `"$KB_TREES"/dosbox-x-presence`, the list
`"$KB_SOURCES"/sources/rbil61`, captures `"$KB_SOURCES"/documents/`). Use no
knowledge of the chip or the call that is not in the lines: the question is never "is this
true" but "do these lines say this".

Verdicts, one per row and per closure:
- `ok`: the sentence says what its lines say, and no more.
- `over`: it says something its lines do not show. If reading around shows it true, still
  `over`, and add `(true around: <file>:<lines>)` so the fix is a wider quote.
- `wrong`: the lines, or the code around them, say something else (quote the line).
- `vs`: the sentence is right and its class is not: an `extra` whose subject an official
  line speaks of (a bare code in a list of error codes does not count), an `absent` where
  something observable happens instead, a `differs` that shows no difference.
- `party`: a `doc` row resting on emulator lines, or the reverse.
- `agrees-no`: the lines of an `agrees` do not do what the row says, do only part of it,
  or do more than it. Say which, and where the missing code is if you found it.
- `unfollowed-no`: the lines shown do establish what the emulator does for the row.
- `unreadable`: the document's lines are too damaged to carry the sentence.

Write, in the folder your dispatch line names for you: `reader.tsv` (dictionary, entry id,
row number as printed or `agrees <party> <row>` / `unfollowed <party> <row>`, verdict, the
evidence in one line; write it as you go) and `times.tsv` (`date +%s` at start and end).
Your last message, in English: `SLICE`, rows read, closures read, the count of each
verdict, then every line that is not `ok`. No edit anywhere else, no commit, no test, no
other model, never a question to the owner.
