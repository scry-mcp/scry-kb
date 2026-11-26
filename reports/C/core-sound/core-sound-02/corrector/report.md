**SLICE**: core-sound-02, lane core-sound. Only `ymf262` was written. The `sn76496-device` and `sn76496` dictionaries were never written (the writer found no text layer for the SN76489 scan), so the reader had nothing to judge and I had nothing to correct.

**FIXED**: 44 of the 44 reader lines that were not `ok` (`corrections.tsv`).
- `0x20..0x35`: removed "of a slot" from row 7. Rebuilt the DOSBox-X EGT `agrees` on the sustain/release code (`dbopl.cpp` 420-426, new region) next to the `rateZero` lines.
- `0xE0..0xF5`: the reader was right that the build compiles the table arm. `dbopl.h:30` defines `DBOPL_WAVE` as `WAVE_TABLEMUL`. I rewrote row 101 on lines 517 and 522-524 and closed the uncompiled `WaveHandlerTable` lookup as `unseen` with that reason.
- `0x104`: added an `extra` note for the bit 7 that DOSBox-X forces on (line 1136).
- `0x105`: MAME and DOSBox-X now have a `differs` note on row 3 that carries both halves: the NEW-set half (the address keeps bit 8) and the NEW-clear departure. The two `agrees` on row 3 are gone, because the data write is not in those lines. The quotes now include the function head. In `0x105`, `case 2` is at `dbopl.cpp` 1194, not 1192 as the reader wrote.
- `0xC0..0xC8`:
  - The MAME `extra` note became `differs` notes on rows 7 and 8.
  - The DOSBox-X `extra` note, which only repeated 788-789, was deleted.
  - The DOSBox-X pairing `agrees` now cites the `fourMask` stores (1321-1326) and the register-to-channel mapping line 1459.
- Bank 2 (8 entries):
  - I trimmed the address range from the row texts. The tool lets only one entry own a line, so the bank-2 rows cannot quote the address lines of the array-0 entries.
  - I rebuilt the `agrees` on the field accessors for MAME and on the dispatch line plus the Write function body for DOSBox-X.

**KEPT**: 0. The reader was right on every line. Two of its line numbers were off, but it was right in substance: `0x105` `case 2` (see above), and the `0xC0` DOSBox-X note, which duplicated an existing `agrees` rather than being the wrong class.

**CHECK** (`rows check --partial`):
- `ymf262`: exit 0. 25 entries, 2385 items, open 0, faults 0.
- `sn76496-device`: exit 3. The file does not exist, so there is nothing to check.
- `sn76496`: exit 3. Same.
- `review-ymf262.txt` is regenerated in the slice folder (`rows review`, exit 0).

**ALSO CHANGED** (not refuted by a reader):
- `0xE0..0xF5`: dropped the duplicate `agrees` 518-524 on row 2, since 517-524 already covers it.
- `0x140..0x155`: removed duplicate closures left by my own trial edit.
- `0x1B0..0x1B8`: cited line 715 as the store of the KON bit, rather than the `KeyOn`/`KeyOff` bodies. I did this to avoid opening those callees in the twin entry.

**QUESTIONS**:
- `rows cover` reads the first arm of an `#if` it cannot decide (`DBOPL_WAVE` is defined in `dbopl.h`). It therefore lists `waveHandler =` (line 520) as the code and treats 522-524 as not compiled. I worked around it with the `unseen` closure on 280-283. A rule that follows the header's define would make the workaround unnecessary.
- `rows quote` for `datasheet:` refs from this folder fails with "YMF262.raw.txt is no datasheet of the table". `check`, `review` and `--stamp` work, so I read the capture directly to verify the quotes.