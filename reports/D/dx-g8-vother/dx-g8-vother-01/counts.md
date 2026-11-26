# vother, slice dx-g8-vother-01

Written on 2026-11-25. Dictionary: `dx-g8-vother/pkg/knowledge_rows/vother.json`.

## Entries

- Written: 28 of 28 listed in `entries.tsv` (0x3B0-0x3BF, 0x3D0-0x3DF, 0x188; the 0x3DA entry is the Tandy write side).
- Not written: none.
- Official source entries: 0x3B4 and 0x3B5 (IBM PS/2 Video Subsystems guide), 0x3D8 and 0x3D9 (Tandy 1000 SL Technical Reference).
- Emulator source entries: the other 24, each with the five search places in the header's `searched`.

## Rows

By party: doc 13, dosbox-x 115, mame 0 (the dictionary declares dosbox-x only).
By `vs`: extra 112, place 3, differs 0, absent 0; `doc` rows 13, of which 4 are advice rows (`on: is`).
Verdict closures: `agrees` 10, `unfollowed` 0. Other closures: layout 2, parent 2, unseen 3.
`rows check --partial`: 28 entries, 665 items listed, 0 open, 0 faults, exit 0.

## Callees

27 decisions added to `callees.json`. One of them, VGA_SetBlinking, was first decided `engine` and changed to `open` after the audit: the bit 5 row's effect lives in that body, and a call to an `engine` callee cannot show it.

- `engine`: VGA_StartResize, VGA_ATTR_SetPalette, VGA_SetMode, VGA_SetModeNow, VGA_SetCGA2Table, VGA_SetCGA4Table, VGA_SetupHandlers, VGA_SetupDrawing, VGA_DAC_SetEntry, VGA_DAC_CombineColor, ttf_switch_on, ttf_switch_off, TANDY_FindMode, PCJr_FindMode, TandyCheckLineMask, tandy_update_palette, cga16_color_select, update_cga16_color, IO_RegisterWriteHandler, IO_RegisterReadHandler.
- `open`: write_cga, write_crtc_data_other, write_cga_color_select, read_crtc_data_other, read_crtc_index_other, VGA_SetBlinking (each of their bodies is a region of one of this dictionary's entries).
- `none:libc`: fmod.

## Documents

- Found in the table already: IBM Personal System/2 Hardware Interface Technical Reference, Video Subsystems (42G2193), as `IBM-VideoSubsystems-42G2193.raw.txt`; Tandy 1000 SL Technical Reference Manual, as `Tandy1000SL-Technical-Reference.raw.txt` (both rows copied into this lane's `pkg/knowledge_index/datasheets.json`, both verified by the capture's SHA-256).
- Added to the lane's document table: those two rows; no capture was downloaded by this slice.
- Missing: no maker document was found for the Hercules mode, enable and status registers (03B8, 03BF, 03BA), the light pen latch (03DB, 03DC), the Amstrad and Olivetti registers at 03DD-03DF, the 3270 PC status at 0188, or the mirror addresses of the CRTC. Searched: MAME's tree at the pinned tag, IBM's PS/2 guide, bitsavers (the Hercules folder answers 403 from this host), archive.org (only later Hercules display cards), and a web search (third-party summaries and clone datasheets only). Their entries are `source: emulator`.
- NEEDS-OCR: none. The Tandy capture is a text layer with wide letter spacing, readable at the lines quoted.
