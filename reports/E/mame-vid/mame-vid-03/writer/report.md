**SLICE**
mame-vid-03 of lane mame-vid, MAME only. I wrote none of its entries. `entries.tsv` has 41 lines, although the dispatch line said 16. Slices 01 and 02 hit the same blocker.

**WRITTEN**
0.

**NOT WRITTEN**
All 41, because the only official document of the 315-5313 is a scan whose text layer is unusable (NEEDS-OCR, see DOCUMENTS).
- `sega315_5313-device`: 1 entry, `chip:device:sega315_5313`.
- `sega315_5313`: 9 port entries, `0x00..0x03` read and write, `0x04..0x07` status and control port, `0x08..0x0F` HV counter and HV counter write, `0x10..0x17` PSG write and read, `0x18..0x1F` unmapped.
- `sega315_5313-regs`: 28 entries, `0x100` to `0x117`, `0x118..0x11F`, and the words `0x200`, `0x201`, `0x202`.
- `sega315_5313-commands`: 3 entries, `0x00..0x7F` (68k to VDP DMA), `0x80..0xBF` (VRAM fill), `0xC0..0xFF` (VRAM copy).

**CHECK**
`rows check --partial` on `sega315_5313-regs`, `sega315_5313-commands`, `sega315_5313-device` and `sega315_5313` exits 3 for each. The error is "file not found", because no dictionary exists. I ran no audit, since there are no rows to audit.

**DOCUMENTS**
- NEEDS-OCR sega315_5313 https://archive.org/details/sega-genesis-software-manual. This is the Genesis Software Manual. I checked the text capture slice 02 left in `/tmp/mv02-dl/t.txt` and it is still garbage on the register and DMA pages ("THis Comtrois REGPSTER", "ODMA", "ng DMA VRAM, CRAM and VSRAM occur"). I read those lines as before. Quoting them exactly is not possible.
- A web search for another readable capture found only community documents (Sega Retro and Sonic Retro wiki pages, YaVDP, Charles MacDonald's `genvdp.txt`). It also found a confidential Technical Overview on Scribd that was never published. None is an official document that can go in the table.
- Nothing was added to the document table. I did not re-OCR the scan, because the mandate says a writer does not capture a scan. `tesseract` is installed here, so a re-OCR is possible if the owner authorises it.

**OLD ENTRY WRONG**
Not checked, because I wrote no rows.

**QUESTIONS**
None about the rules of the check. For the lane coordinator: three slices (01, 02, 03) now wait on the same document. The choice is between authorising a `tesseract` re-OCR with its tool and version in the document table, and supplying another readable capture of the manual. Writing these dictionaries as `source: emulator` would claim that no official document exists, and one does exist, only unreadable.

**CALLEES**
None added or changed.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-vid/mame-vid-03/`: `counts.md`, `times.tsv`, and one `review-<dictionary>.txt` for each of the four dictionaries (each says no dictionary was written).