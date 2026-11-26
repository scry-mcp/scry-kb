# pas, slice dx-g10-pas-02

## Entries

- Written: 13 of 13 (every key of `entries.tsv`).
- Not written: none.
- Merged: none; no listed key is covered by a ranged entry, so there is no `merged.tsv`.
- From the official document: 2 entries. 0x1802 quotes the MV101's MIDI Compare Time
  register (1B8Ah), 4 doc rows; 0x8001 quotes the Sample Size Configuration register
  (8389h), 7 doc rows. Both carry the document's names, with the old names as aliases.
- Notes of the emulator only: 11 (0x1803, 0x8000, 0x8002, 0x8003, 0xF000, 0xF001,
  0xF002, 0xF003, 0xF400, 0xF401, 0xF802).

## Rows

- Total: 87 rows, 113 quotes.
- By party: doc 11, dosbox-x 76.
- Doc rows by subject: is 9, write 2.
- Emulator notes by class: extra 72, differs 4. Verdict closures (`agrees`): none.
- Closures: structure 30, parent 2, layout 1.
- Official lines added to the dictionary's declared ranges: 41 (2096-2120 for 8389h,
  3759-3774 for 1B8Ah), every one owned by an entry (the dictionary goes from 598 to 639).

## Callees

- Added: 1 decision, `dosbox-x:PAS_ApplySBCompat` = `engine` in `callees.json`, and the
  name in the dictionary's `engine` list. No existing decision was changed.

## Documents

- Found by this slice: none. The capture the two documented entries use,
  `PASTECH-DeveloperToolkitReference.raw.txt`, was already in the lane's document table
  from slice 01 (maker-guide, text `ocr`, `pdftotext -raw` 26.10.0).
- NEEDS-OCR: none.
- Not in the document, and so written from the emulator: the YM3802's own registers 0x1802
  and 0x1803 on the original board (the document says Yamaha 3802 programming is not
  covered), and the whole 0x8000, 0xF000, 0xF400 and 0xF802 groups. The document's
  register chapter stops at 8389h; it has no section for 8388h, 838Ah, 838Bh, F388h-F38Bh,
  F788h, F789h or FB8Ah.

## Where the old entry and the lines disagree

- 0x1802 was named "YM3802 register 6 (banked)". The document names the offset 1B8Ah the
  MIDI Compare Time register and says in so many words that "Yamaha 3802 programming is
  not covered in this chapter". The entry carries the document's name; YM3802 register 6
  is an alias, and the note that the original board stores a banked byte there is `extra`.
- The document's registers are addressed from the 388h base, so the listed offsets are
  1B88h-1B8Ah at 0x1800-0x1802 and 8389h at 0x8001. 0x1803 (1B8Bh) has no section at all.
- 0x8001 was named "system configuration 1". The document calls 8389h the Sample Size
  Configuration register, with D2 selecting 8- or 16-bit audio and D1-D0 over-sampling.
  DOSBox-X does use D2 (and gives reserved D3 and D4 their own meanings), but selects no
  compression ratio and applies no over-sampling.
- The document gives 8389h's addresses for 16-bit products, so its rows are
  `variant: mv101`; on the original PAS the offset is not handled.
