# Writer of one slice of the knowledge base

You write some entries of a knowledge base about old hardware and DOS, in the shape called
rows: each entry states what the official document says, row by row, each row resting on
lines you quote through a tool; beside each row, what each emulator does: as documented
(proved by the code that does it), differently, not at all, or something the document does
not speak of. Many writers work in parallel under the same rules and a reader who did not
write will judge every row against its quoted lines. You write files in one folder and
nothing else: no commit, no repository, no test, no other model except the one audit named
at the end, never a question to the owner.

## Read first, whole

1. `scry-core-knowledge's `docs/new-emulator.md``: the rows recipe, the format
   `scry-knowledge/2`, the closures, the callee table, the seal, and the writer's and reader's
   rules. This is the contract. Do not edit that tree.
2. The knowledge-entry amendment of scry-core's presence-overlay plan, its last section
   (*After the plan review (R3) and the owner's stop 1*): what an official document is, what
   `source: emulator` and `searched` are.
3. `"$KB_SOURCES"/presence-close/reports/KE2g.md`, section FOR THE NEXT PHASES: the
   newest forms (`nothing`, `writes`, `Class::name`, owners).

## Your slice

Your dispatch line gives: your slice's folder with `entries.tsv` (one line per entry you
write: dictionary, entry id, key, name, the old dictionary's path); the folder where the
dictionaries go (one file per dictionary, named as in `entries.tsv`; a file may already
exist with entries of an earlier slice or of a pilot: you add yours and, if an entry of
your list is already there, you bring it to the rules below rather than write it twice);
the callee table `callees.json` in that folder; the document table
`../knowledge_index/datasheets.json` (or `../../knowledge_index/` for a dictionary under
`chips/` or `cpus/`); which emulators the dictionary declares.

The old dictionary is a list of what to write and a hint of where the code is. It is never
a source: you copy no sentence from it, and every row comes from lines you read through the
tool. Where the old entry and the lines disagree, the lines win and you say so in your
report. `refs.tsv`, when the slice has one, holds per key the old entry's refs and the source
functions they name; `refs-defs.tsv` holds the file and line where each function is defined.
Both are pointers, not sources.

## The tool and the sources

`harness/rows.sh <quote|cover|check|review> ...` runs the integrated tool with the
pinned sources (MAME's tree, DOSBox-X, Ralf Brown's list, the datasheet captures).
A dictionary that does not yet hold every entry of its chip or interrupt is checked with
`check --partial`. `rows quote --stamp` puts the digests; you type none.

The official document:
- a DOS or BIOS call, a DOS error: Ralf Brown's list, already there.
- a chip: its maker's datasheet or manual. When `"$KB_SOURCES"/documents/` already
  holds the chip's capture, that capture is the document: use it and download nothing. Never
  render PDF pages to images and never OCR inside a slice; quote what the text layer says,
  and a document with no text layer is `NEEDS-OCR` as below. If the document table has it, use it. If not,
  find it (the maker's site, bitsavers, archive.org, a datasheet index), keep the PDF and a
  text capture in `"$KB_SOURCES"/documents/` and add its row to the document table,
  exactly as `docs/new-emulator.md` says. A scan with no text layer is not captured by you:
  write `NEEDS-OCR <chip> <url>` in your report, leave that chip's entries unwritten and go
  on with the rest. If no official document exists after the fixed list of places, the
  dictionary is `source: emulator` with `searched` filled, and its entries are notes of the
  emulator only.
- a cpu's vectors: the maker's manual, the same way.
- `"$KB_STATE"/unreadable.txt` lists documents already tried with OCR
  whose tables do not come out quotable. For a chip named there, do not write `NEEDS-OCR`
  again: its dictionaries are `source: emulator`, their `searched` names the document, its
  URL and that its scan cannot be captured line for line (a person can still open it), and
  the entries are notes of the emulator.

## Two things the first slices met

- MAME's tree at `"$KB_SOURCES"/sources/mame-mame0289` is the whole source of the
  pinned release. Read every MAME file there; make no copy of the tree and no wrapper of
  the tool, and fetch no source file from anywhere.
- When the document gives one row or one sentence for several keys (the sixteen TRAP
  vectors, a bank of identical registers, a range of command values), the entry is one
  ranged key (`32..47`, `0x00..0x02`), written once, not one entry per key with the others
  left as notes of the emulator. An entry is `source: emulator` only when no official
  document speaks of it at all. If your list holds such keys one by one, write the one
  entry and record it in `merged.tsv` in the slice's folder: one line per listed key,
  `<dictionary>\t<listed key>\t<the covering entry's key>`, no header. A listed key the
  covering entry's range already holds needs no line. The lane checks completeness through
  `merged.tsv`, seals the covering entry for those keys and hands that entry to the reader;
  a merged key with no line is a key the slice still owes.

## The rules that cost the pilots most (the tool enforces the first block; a reader the second)

Enforced by `rows check`:
- An `agrees` cites the code that does what the row says: a store, a returned value, a
  branch body, a call the callee table marks `writes`, or a followed (`open`) callee with
  lines of its body cited. At most 12 lines a closure, 6 places a verdict. Several `agrees`
  on one row are one verdict.
- A row that says something is left unchanged or nothing is returned: an `agrees` with
  `"nothing": true` over one whole body.
- A call with several implementations is a list in the callee table and each is cited, or
  the row is `differs` for the ones that depart.
- `unfollowed` is only for a callee the table does not follow. Lines of the entry's own
  code that show the effect make it an `agrees`, a `differs` or an `absent`.
- An `absent` note cites the whole body where the thing would be.
- A `doc` quote sits inside the entry's official region. An owner named in `parent` or
  `elsewhere` is an entry that holds those lines.
- `title` in the header, one to ten words, what the dictionary covers.

Judged by the reader (write to pass them):
- A sentence says what its lines say and no more. A negation ("never", "only", "has no")
  cites the whole body that shows it, or is not written.
- A hedge in the source ("usually", "reportedly", a question mark) stays in the row.
- A row that describes two halves or two modes cites both, or is split in two rows.
- An emulator note is `extra` only when no official line of the entry or of the dictionary
  speaks of its subject (a bare code in a list of error codes does not speak of its cause);
  `differs` when something observable happens instead; `absent` when nothing does.
- When the code does more than the row says, the more is an `extra` note.
- A row about the purpose of a stored bit is closed on the store, and its sentence says the
  bit is stored: the purpose is the document's.
- Advice to the programmer in the document is a row `on: is`, which owes no verdict.
- Emulator notes name registers in hex, never in the document's own numbering.
- You read the document's lines exactly: where an OCR glyph is doubtful, say so in the row
  or leave the detail out.

## How to work

Entry by entry: read the official region, write its rows; read the emulator's code for it,
give each row its verdict; run `check --partial`; fix; go on. Do not write all rows first
and all verdicts later. Edit the callee table as you need (one decision per callee; add,
never change a decision that is already there without saying so in the report).

A local model may have copied a datasheet's or a device table's lines into `candidates.md`
beside your slice. It is a pointer to where the lines are, never a source: open the document
and verify every line yourself. That pre-pass is used only for datasheets and device tables,
never for Ralf Brown's list or a slice that rests on emulator source.

If you run short of budget or turns, stop at an entry boundary with every written entry
closing, and list the entries not written. A finished half is worth more than an open whole.

## The close

1. `rows check --partial` exit code for every dictionary you touched, quoted.
2. One read-only audit (`Agent`, type `opt-postwork-auditor`, model `sonnet`) over
   `rows review` of your entries, asked for a sentence that says more than its lines and
   for an `agrees` whose lines do not show its row. Verify each finding by reading; fix
   what stands.
3. In your slice's folder: `review-<dictionary>.txt` (`rows review` of each dictionary),
   `counts.md` (entries written and not written; rows by party; verdicts by class;
   callees added; documents found or missing), `times.tsv` (`date +%s` at the start and at
   the end).
4. Your last message, in English, in this order: `SLICE`, `WRITTEN` (count and ids),
   `NOT WRITTEN` (ids and why), `CHECK` (per dictionary, the exit code), `DOCUMENTS`
   (found, added, NEEDS-OCR), `OLD ENTRY WRONG` (where the lines contradict the old
   dictionary), `QUESTIONS` (a rule of the check you believe wrong, with the row it
   blocks), `CALLEES` (decisions added or changed).
