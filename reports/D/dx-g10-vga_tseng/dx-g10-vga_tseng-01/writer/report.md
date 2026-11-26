SLICE
`dx-g10-vga_tseng-01`, lane `dx-g10-vga_tseng`, dictionary `vga_tseng` (register), emulator `dosbox-x`. Files written in the slice folder: `merged.tsv`, `counts.md`, `times.tsv`, `review-vga_tseng.txt`; the dictionary is `pkg/knowledge_rows/vga_tseng.json`.

WRITTEN
22 entries, covering all 28 listed keys:
`vga_tseng:register:0x3CD`, `0x31`, `0x32`, `0x33`, `0x34`, `0x35`, `0x36`, `0x37`, `0x3F`, `0x06`, `0x07`, `0x16`, `0x17`, `0x3C6`, `0x3C7`, `0x3C8`, `0x3C9`, `0x3C2`, `0x1B..0x21`, `0x23`, `0x24`, `0x25`.
The seven listed zoom keys (0x1B, 0x1C, 0x1D, 0x1E, 0x1F, 0x20, 0x21) are one ranged entry, recorded line by line in `merged.tsv`. Rows: 117 (66 doc, 51 dosbox-x); verdicts on the 46 doc rows that owe one: 20 agrees, 6 unfollowed, 24 differs, beside 27 extra notes.

NOT WRITTEN
None.

CHECK
`rows check --partial …/vga_tseng.json` → exit 0 (`TOTAL entries 22, items 380, open 0, faults 0`). `rows check` without `--partial` also exits 0.

DOCUMENTS
Found and added: Tseng Labs ET4000 Graphics Controller data book (1990), `maker-datasheet`, text layer, captured with `pdftotext -raw` 26.10.0; PDF and capture in `~/.local/state/scry/documents/`, row added to `pkg/knowledge_index/datasheets.json` (canonical URL bitsavers.trailing-edge.com, archive ftpmirror.your.org). Found and not usable: ET4000/W32 (1994) data book, image-only scan; the dosdays SAB82C176 file is the ET3000 board's RAMDAC, not the chip. Missing: an ET3000 data book; the ET4000 registers the 1990 book omits are `source: emulator` entries with `searched`. NEEDS-OCR: none.

OLD ENTRY WRONG
- `0x3CD`: the old "64k read/write bank number" is the ET4000 layout only; the ET3000 handler takes bits 0-2/3-5 and bit 6 selects 64K vs 128K segments (lines 852-858).
- `0x37`: the old "(memory size)" is not the register's meaning; the book gives bus width (bits 0-1) and chip depth (bit 3, with the bit table also calling bits 2-3 depth), and DOSBox-X is what turns them into an emulated memory mask.
- `0x06`: the old "font width select" is not the book's wording; bits 1-2 are the timing sequencer state whose value with TS Mode bit 0 fixes the dots per character (5975-5986).
- `0x06`, `0x07`, `0x16`, `0x17`: the old refs name only the ET4000 handlers; the ET3000 handlers at 814-890 store the same indices and are cited too.
- `0x31`, `0x3F`, `0x17`, `0x23`-`0x25`: the old entries' names and bit meanings rest on DOSBox-X comments only; no official document I could capture carries them, so they are entries `source: emulator`.

QUESTIONS
The check refuses an `unfollowed` closure on a line that is a bare `return base_handler(...)` (3C8/3C9 reads): the call is not listed as an item, so "not established here" cannot be expressed and the row had to become a `differs` naming the clear that precedes the return. If that is intended, fine; if a returned unfollowed call should be closable as `unfollowed`, the rules need a sentence for it.

CALLEES
Added 11 decisions, all `engine`, none changed: `VGA_SetupHandlers`, `VGA_StartResize`, `DetermineMode_ET4K`, `write_p3c6`, `read_p3c6`, `write_p3c7`, `read_p3c7`, `write_p3c8`, `read_p3c8`, `write_p3c9`, `read_p3c9`. `IO_Write` was already `engine` and is now also named in the header's `engine`.