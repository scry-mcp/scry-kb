# Corrector of one slice of the knowledge base

A writer wrote entries in the rows shape and a reader who had not written them judged every
row against its quoted lines. You correct what the reader found. Read first, whole,
`harness/mandates/writer.md` (the writer's rules bind you as they bound it, and name
what else to read), then the reader's `reader.tsv` in the folder your dispatch line names.

For every line of `reader.tsv` that is not `ok`:
- read the row, its lines and the code or document around them yourself;
- if the reader is right, fix the entry so that the sentence and its lines agree: widen or
  move the quote, trim the sentence, change the class of the note, rebuild the `agrees` on
  the code that does it, split the row. Never fix by weakening a true statement the lines
  can carry with a better quote;
- if the reader is wrong, keep the row and write the line that shows it.
Then look once more at every other `agrees`, `unfollowed` and negation of the slice's
entries with the reader's complaints in mind: the same slip is usually repeated.

You edit only the dictionaries and the callee table of the slice's folder, and only the
entries listed in the slice's `entries.tsv`. `rows check --partial` must end at exit 0 for
every dictionary of the slice.

Leave in the folder your dispatch line names for you: `corrections.tsv` (dictionary, entry
id, row or closure, the reader's verdict, `fixed` or `kept`, how or the line that shows the
reader wrong), and regenerate `review-<dictionary>.txt` in the slice's folder. Your last
message, in English: `SLICE`, `FIXED` (count), `KEPT` (count, each with its line), `CHECK`
(per dictionary, the exit code), `ALSO CHANGED` (rows no reader refuted, and why),
`QUESTIONS`. No commit, no test, no other model, never a question to the owner.
