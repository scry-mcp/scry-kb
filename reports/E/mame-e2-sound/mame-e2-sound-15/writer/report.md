Rebanada cerrada: 17 entradas, `rows check --partial` en 0, la auditoría aplicada. Informe en el formato del mandato:

SLICE
mame-e2-sound-15, dictionary `ymf278b` (`pkg/knowledge_rows/ymf278b.json`, `source: emulator`).

WRITTEN
17 entries: `ymf278b:register:0x02:write`, `0x03:write`, `0x04:write`, `0x05:write`, `0x06:write`, `0xF8:write`, `0xF9:write`, `0x08..0x1F:write`, `0x20..0x37:write`, `0x38..0x4F:write`, `0x50..0x67:write`, `0x68..0x7F:write`, `0x80..0x97:write`, `0x98..0xAF:write`, `0xB0..0xC7:write`, `0xC8..0xDF:write`, `0xE0..0xF7:write`. 80 rows, 90 quotes, 89 regions, all `of: mame`, all `vs: extra`; no `doc` row and no verdict.

NOT WRITTEN
None. No key is covered by another entry, so there is no `merged.tsv`.

CHECK
- `ymf278b.json`, `rows check --partial`: exit 0 (17 entries, 283 items, 0 open, 0 faults).
- `ymf278b.json`, `rows check` without `--partial`: exit 0.

DOCUMENTS
- Found, not added: a Yamaha YMF278B catalog (catalog LSI-4MF2782, 1993.12) already captured at `~/.local/state/scry/documents/YMF278B.raw.txt`, 20 pages, OCR by OCRmyPDF 17.14.2 + pdftotext -raw 26.10.0. Its register grid is damaged: addresses read `OOH~01H`, `O6H`, `O8H~1FH`, `BOH~C7H`, `FQH`, the bit columns are rejoined (`2 | 1 | 0 register`, `$2 | S1 Sie)`), and the `E0H~F7H` row is missing from the table. Not quotable line for line, hence `source: emulator`.
- Its download URL is recorded nowhere in the state. It is not in any document table, and I did not add it (that table is in the scry-core-knowledge tree, outside this slice's folder). It is not in `unreadable.txt` either; the coordinator may want it there.
- Also found: a 20-page Japanese scan of the same catalog on archive.org (`yamaha-chip-jpn/YMF278B.pdf`), and the 71-page English "OPL4 YMF278B Application Manual" at msxarchive.nl, which has no text layer.
- NEEDS-OCR: none written, since the mandate already records the chip as OCR-damaged.

OLD ENTRY WRONG
None. There is no old `ymf278b` dictionary in the lane.

QUESTIONS
- The `searched` rule allows exactly the five fixed places, each `gave` at most 30 words, which leaves no field for the documented `unreadable` form ("names the document, its URL and that its scan cannot be captured line for line"). I put the damaged-capture statement in `covers`. Row blocked: none; the rule blocks the field, not a row.

CALLEES
None added or changed. Every region is a `lines` span, so `rows cover` lists no `call` item and no callee decision is owed.