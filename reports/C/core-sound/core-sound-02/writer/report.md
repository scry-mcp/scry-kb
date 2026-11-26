**SLICE**: core-sound-02, lane core-sound. The slice is 19 of 22 entries written. The 3 `sn76496` entries need OCR first.

**WRITTEN** (19, all in `ymf262.json`):
- Array 0: `0x20..0x35`, `0x40..0x55`, `0x60..0x75`, `0x80..0x95`, `0xA0..0xA8`, `0xB0..0xB8`, `0xC0..0xC8`, `0xE0..0xF5`.
- Single registers: `0x104`, `0x105`, `0x101`.
- Array 1 twins: `0x120..0x135`, `0x140..0x155`, `0x160..0x175`, `0x180..0x195`, `0x1A0..0x1A8`, `0x1B0..0x1B8`, `0x1C0..0x1C8`, `0x1E0..0x1F5`.
- All ids are `ymf262:register:<key>`.

**NOT WRITTEN** (3):
- `sn76496-device` `chip:device:sn76496`, `sn76496` `0x00` and `0x01`.
- Reason: the only maker datasheet I found is the TI SN76489AN, and it is a scan with no text layer.
- The `smspower.org` page already on disk is not a maker document, so I did not use it.
- NEEDS-OCR SN76489 https://ftp.whtech.com/datasheets%20and%20manuals/Datasheets%20-%20TI/SN76489.pdf
- Second copy, 9 pages: http://www.vgmpf.com/Wiki/images/7/78/SN76489AN_-_Manual.pdf
- I kept the 6-page PDF as `~/.local/state/scry/documents/SN76489AN.orig.pdf`. It is not captured and not in the document table.
- `sn76496.json` and `sn76496-device.json` do not exist.

**CHECK**
- `rows check --partial` on `ymf262.json`: exit 0 (faults 0, open 0, 25 entries, no official line unowned). Output is in `check-ymf262.txt`.
- The two `sn76496` dictionaries were not created, so there is nothing to check.
- The single audit (sonnet, read-only) returned 16 findings, and I verified each one.
- Fixed:
  - 0x20 rows for AM, VIB and KSR.
  - 0x40 rows for KSL and TL.
  - 0x60 rows for AR and DR.
  - 0x80 row for SL and RR.
  - 0x101 rows 1 and 2.
  - 0x104 row 1.
  - 0x105 row 3 verdicts and the DOSBox-X note.
  - 0xC0 row 5 and the MAME note.
- The DOSBox-X verdicts cited only the raw-byte store, so I reworded the rows to "the register holds …" instead of changing the verdict class.
- Not a defect:
  - The `ymfm_opl.h` lines 227 and 230 were truncated only by the review printout.
  - The audit's finding on the 0x80 release rate was wrong: line 503 stores the whole byte.

**DOCUMENTS**
- None added to the table; `YMF262.raw.txt` was already there.
- NEEDS-OCR: the SN76489AN above.

**OLD ENTRY WRONG**
- The old dictionaries were not copied. In the old `ymf262.json`, each register was a single-array key (e.g. `0x20..0x35`), and the OPL3 datasheet's map repeats each field in two columns.
- The lines show the map has two register arrays, so I wrote the array 1 entries as separate twins.

**QUESTIONS**
- A register-map line holds two columns (array 0 and array 1), and `rows check` allows only one entry to own a line.
- It also requires every register entry to have an `is` row and a `write` row of its own.
- So I gave each array 1 twin the field-list line of its group, and left the address lines to the array 0 entry. The first twin, `0x120..0x135`, also owns the header lines 262-266.
- To give `0x101` its own line I had to narrow the region and row 2 of `0x01` (from slice core-sound-01) from lines 267-268 to 267.
- I believe `elsewhere` closures should let a twin quote lines it shares with its owner. That would avoid splitting the map lines between entries.
- Doc rows that are only tables or descriptions (the MULT/KSL/KSR tables, the FB steps and the channel-pair mapping) are `on: is`, so they owe no emulator verdict. I did this where the effect lives in `engine` code or the channel numbering differs by one between the datasheet and the emulators.

**CALLEES**
- No decision added to or changed in `callees.json`.
- I added `ymfm_set_busy_end` to the `engine` list in the `ymf262.json` header. The callee table already decided it as `engine`.
- I widened the header's `official` range for `YMF262.raw.txt` from 267-273, 281-283 and 305-306 to 262-314 (plus the existing 467-642). The extra lines are the register-map lines for the new entries.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/core-sound/core-sound-02`:
- `review-ymf262.txt`
- `check-ymf262.txt`
- `counts.md`
- `times.tsv`