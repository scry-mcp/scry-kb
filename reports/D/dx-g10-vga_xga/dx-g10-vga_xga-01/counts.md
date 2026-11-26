# vga_xga, slice dx-g10-vga_xga-01

## Entries

- Written: 20 entries, covering all 28 keys of `entries.tsv`. Eight entries are ranged over the
  two halves of one packed dword (`0x8100..0x8102`, `0x8104..0x8106`, `0x8108..0x810A`,
  `0x810C..0x810E`, `0x8134..0x8136`, `0x8138..0x813A`, `0x813C..0x813E`, `0x8148..0x814A`),
  holding sixteen keys between them; the other twelve entries hold one key each. No `merged.tsv`
  line is needed: every listed key lies inside the range of its covering entry.
- Not written: none.

## Rows

- By party: `doc` 74, `dosbox-x` 10, `mame` 0.
- By subject: `is` 20, `write` 63, `bits` 1.
- Quotes: 87, over 63 declared lines of the two captures.

## Verdicts of DOSBox-X

- `agrees` closures: 54.
- `differs` notes: 6: the 16-bit truncation of the colour and mask registers at 8120, 8124,
  8128 and 812C, and the two streams registers whose new values take effect at once instead of
  at the next VSYNC (8190, 8198).
- `extra` notes: 4: the dword write that carries the high word into the second register of a
  pair at 8104, 8108 and 810C, and the twelve-bit scale factors on a ViRGE/VX at 8198.
- `unfollowed`: 0. `absent`: 0. `place`: 0.
- Non-verdict closures: `structure` 21 (the `switch(port)` dispatch, once per entry, and the
  guard block of 8198).

## Callees

None added or changed: no region of these entries calls a function the table must decide.

## Documents

- Found and added, both from the maker (S3 Incorporated) through bitsavers:
  - `S3-Trio64.raw.txt`: DB014-B, "Trio32/Trio64 Integrated Graphics Accelerators", March 1995,
    used for the drawing registers (0x8100 to 0x814A).
  - `S3-Trio64VPlus.raw.txt`: DB018-A, "Trio64V+ Integrated Graphics/Video Accelerator", July
    1995, used for the five streams processor registers (0x8180 to 0x8198).
  Both were captured with `pdftotext -raw` 26.10.0; both PDFs and captures are in
  `~/.local/state/scry/documents/`, and both rows were added to this lane's
  `pkg/knowledge_index/datasheets.json`.
- NEEDS-OCR: none.

## OCR

Both captures carry OCR text with slips that the rows avoid or name: the Trio64 capture prints
"CUR_V" and "V-POSITION" where the current Y position is meant, "ReadNVrite" for "Read/Write",
"ME8" for the write mask's I/O address, "ALT peNT" for "ALT PCNT", and one row of Table 13-1
(0x813A) prints "SCISSORS R" where the left scissors is meant, which its row says. The
Trio64V+ capture prints "S190H" for 8190H, which its row says too.

## Times

`times.tsv` holds `date +%s` at the session's first artefact and at the close; the first value is
the birth time of the session's own stream file, read from the filesystem.
