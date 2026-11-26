SLICE
mame-snd2-02: dictionaries `ymopn-device` and `ym2203`, emulator mame. The audit was a single pass; I did not re-audit after the fixes.

WRITTEN
22 of 22:
- `ymopn-device` (4): `chip:device:ym2203`, `chip:device:ym2608`, `chip:device:ym2610`, `chip:device:ym2612`.
- `ym2203` (18): registers 0x00..0x05, 0x06, 0x07, 0x08..0x0A, 0x0B, 0x0C, 0x0D, 0x0E..0x0F, 0x21, 0x24, 0x25, 0x26, 0x27, 0x28, 0x2D, 0x2E, 0x2F, 0x30..0x3F.
- Rows: 83 doc, 49 mame.
- The `ym2203` header declares lines 185-228 and 246-394 of the datasheet as official. Registers 0x40 and up (slice 03) are still owed, so 69 official lines are open under `--partial`.

NOT WRITTEN
None.

CHECK
- `ym2203` with `--partial`: exit 0, 18 entries, 0 faults.
- `ymopn-device` with `--partial`: exit 0.
- `ymopn-device` without `--partial`: exit 0.

DOCUMENTS
- Added to the table in this lane's `knowledge_index/datasheets.json`:
  - YM2203 data sheet (Yamaha, 1989-11), `YM2203.raw.txt`, class `maker-datasheet`, text layer is OCR, 14 pages. Source is bitsavers.org and the archive copy is web.archive.org. The PDF and capture are in `~/.local/state/scry/documents/`.
  - YM2608 manual (`YM2608.raw.txt`): copied unchanged from the `mame-snd3` lane's table; another lane captured it.
- Missing: YM2610 and YM2612 have no document I could accept. In `ymopn-device`, `ym2610` and `ym2612` are `source: emulator` with `searched` filled.
- A Japanese YM3438 data sheet (the CMOS OPN2) exists in archive.org item `yamaha-chip-jpn`. I did not use it: different part number and a garbled Japanese text layer. The coordinator should confirm both `source: emulator` entries.
- NEEDS-OCR: none.

OLD ENTRY WRONG
None found. I read the old behaviour text of the 18 registers and the 4 devices against the lines and none contradicts them. I did not check the old claim that nothing in MAME reads register 0x21; my 0x21 rows do not state it.

QUESTIONS
- `rows review` cuts quoted source lines at about 120 characters. The audit read the cut line `ymfm_ssg.h` 137 (tone period) as a defective quote, but the digest and the row cover the whole line. I left it as is. A reader of the printout cannot see the 2n+1 part.
- A `place` or `extra` note needs `on` to be a subject such as `write` or `when`, never the word `extra` or `differs`. It cost me one failed run and blocks nothing.

CALLEES
No decision added or changed. `callees.json` is untouched, since line regions raised no call that needed one.

Fixes after the audit (3 of 14 findings did not stand):
- Rows that only quote an address line now say they rely on the heading quoted in another entry, and carry a `links` entry to it.
- Quotes widened where a negation or a bit decode needed the whole body: ym2612 reset, ym2610 offsets 2 and 3, the ym2608 0xFF read, the 0x10-and-above read in the ym2203 device, the `word()` helper for timer A, and the port bits for 0x0E..0x0F.
- The negation "not on the data write" is gone from the 0x2D, 0x2E and 0x2F notes.
- 0x27 row 5 now also cites the mode decode.
- Three findings are not fixed:
  - The cut quote above.
  - The `device_reset` finding, which I fixed by rewording only.
  - The 0x2D/0x2E/0x2F finding that nothing quoted ties lines 795-801 to the address-port function, which I only partly addressed by adding the function header at line 789 to the note.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-snd2/mame-snd2-02/`: `review-ymopn-device.txt`, `review-ym2203.txt`, `counts.md`, `times.tsv`. The builders are in `work/`.