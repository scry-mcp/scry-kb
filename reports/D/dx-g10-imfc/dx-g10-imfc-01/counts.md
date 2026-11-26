# imfc, slice dx-g10-imfc-01

## Entries

Written: 22 entries of the dictionary `imfc`, covering the 28 listed keys.

- 0x00, 0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07 (the card's ports)
- 0x08..0x0B (TCR, one ranged key for the four listed keys 0x08, 0x09, 0x0A, 0x0B)
- 0x0C..0x0F (TSR, one ranged key for the four listed keys 0x0C, 0x0D, 0x0E, 0x0F)
- 0x10, 0x11, 0x12, 0x14, 0x18, 0x19, 0x1B
- 0x20..0x27, 0x28..0x2F, 0x30..0x37, 0x38..0x3F, 0x40..0x4F

Not written: none of the listed keys.

Merges, in `merged.tsv`:

- The listed key 0x20..0x2F names one thing that the source splits in two: 0x20..0x27 is
  RL, feedback and connection, and 0x28..0x2F is the key code, which the list also names on
  its own. 0x20..0x2F is recorded against 0x20..0x27; 0x28..0x2F keeps its own entry.
- 0x08..0x0B and 0x0C..0x0F hold their listed keys by range, so they need no line.

## Rows and verdicts

- Rows: 113. Of the official document (IBM PC Music Feature Technical Reference): 39. Of
  DOSBox-X: 74.
- Quotes: 183.
- Emulator notes: `extra` 43, `place` 22, `differs` 9.
- Verdict closures `agrees`: 27, over 6 doc rows of the PCR entry, 7 of the TCWR entry, 10 of
  the TCR entry and 4 of the TSR entry, each row one verdict.
- Other closures: `structure` 23 (the switch labels of the OPP dispatcher), `layout` 1 (the
  OCR-garbled PIU2 write bit table at capture lines 577-584), `key` 1 and `see-also` 1 (the
  card's I/O register map at capture lines 443-479 and 482-493).

## Callees

22 decisions added to `callees.json`, none changed: the PD71055 port accessors (`readPort0`,
`readPort1`, `readPort2` as `none:accessor`; `writePort0`, `writePort1`, `writePort2`,
`setValue`, `clearAllData`, `updateInterruptLines`, the four `setGroup*` helpers as `writes`),
the counter accessors (`readCounterByte` and `writeCounterByte` as `open`, `getValue` as
`none:accessor`), the OPP helpers (`set_connect`, `refresh_EG`, `envelope_KONKOFF` as
`writes`) and the libc/log calls (`IMF_LOG` `none:log`, `SDL_LockMutex` and `SDL_UnlockMutex`
`none:libc`).

## Documents

- Found and added to the lane's document table: IBM PC Music Feature Technical Reference,
  first edition (March 1987), archive.org item `ibm-pc-music-feature-technical-reference`.
  Class `maker-guide`, text `ocr`, capture `IMFC-TechnicalReference.raw.txt` made with
  `pdftotext -raw` 26.10.0. The PDF and the capture are in `~/.local/state/scry/documents/`.
- The card's sixteen ports are `official` against that document.
- The OPP's register file is `source: emulator`: no YM2164 datasheet is published. The
  entries that cover it carry the five `searched` places. The YM2151 application manual is the
  nearest document and describes a different part; it was not used.
- NEEDS-OCR: none. unreadable.txt: the chip is not named there.
