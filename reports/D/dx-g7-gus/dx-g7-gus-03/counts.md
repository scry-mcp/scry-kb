# Slice dx-g7-gus-03, dictionary gus

- Entries written: 2 — `ibm-pc:register:0x8E` (active voices, read) and
  `ibm-pc:register:0x8F` (IRQ source, read), listed in `entries.tsv` as
  `gus:register:0x8E` and `gus:register:0x8F` (the tool derives the id from the
  dictionary's scope, `ibm-pc`, not from its name).
- Entries not written: none.
- Rows: 12 (0x8E 4, 0x8F 8). By party: doc 9 rows, dosbox-x 3 rows.
- Verdicts on doc rows: agrees 4 (0x8E row 2; 0x8F rows 2, 3, 4 — row 3 carries one
  agrees place marked `nothing` over the write default case), unfollowed 1 (0x8F row 5,
  through CheckVoiceIrq).
- Emulator notes: extra 3 (0x8E rows 3 and 4; 0x8F row 8), differs 0, absent 0.
- Callees added: `dosbox-x:CheckVoiceIrq` as `engine` in `callees.json`; the dictionary
  header's `engine` list gained `CheckVoiceIrq`, which the tool requires for an `engine`
  decision to close a call.
- Dictionary header edited: the official ranges of GUS-Lowlevel-Toolkit-222.raw.txt gained
  1099, 1101 and 1303-1341; `covers` now says the read aliases are 0x80-0x8F.
- Documents: the Lowlevel ToolKit 2.22 capture already in
  `~/.local/state/scry/documents/` and in the document table; none added, none NEEDS-OCR.
- Audit: one read-only pass (opt-postwork-auditor, sonnet) over `rows review` of both
  entries returned 3 findings. One stood (0x8E row 2 said more than its quoted line and
  called the returned byte "the count"); the row now reads "A read of 0x8E reports the
  Active Voices register." One was rejected: 0x8F row 3's two halves are shown by one
  verdict of two agrees places together (977 and 986 for global, 1196-1200 with `nothing`
  for read-only), which the check and the reader's rule accept.
- `times.tsv`: the start is the epoch of this session's first file written; `date +%s` was
  not captured when the reading began.
