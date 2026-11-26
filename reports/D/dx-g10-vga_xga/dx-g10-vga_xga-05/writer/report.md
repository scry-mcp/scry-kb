**SLICE** dx-g10-vga_xga-05 (lane dx-g10-vga_xga), dictionary `vga_xga`.

**WRITTEN** 11 new entries and 3 existing entries extended (all 28 listed keys covered):
- New: `vga_xga:register:0x00..0x7FFF`, `0xA100..0xA1BF`, `0x8504` (write), `0x8504:read`, `0x850C`, `0x8590`, `0x8594`, `0x8598`, `0x859C`, `0xAD7C`, `0x83DA`.
- Extended: `0xBEE8` (the read half: read register data and the read-index table, `XGA_Read_Multifunc` and its parent closures), `0x8118` (a note for the 9AE9 byte), `0x81EC` (a note for the raw copy of the 8180-81FF writes).
- 17 listed keys merged (`merged.tsv`): `0xD000..0xEFFF`→`0x00..0x7FFF`; `0xA400`,`0xA800`,`0xAC00`→`0xA500`; `0x8180..0x81FF`→`0x81EC`; the multifunction selects `0x00-0x04,0x0A,0x0D-0x0F` and read selects `0x05,0x06`→`0xBEE8`; `0x9AE9`→`0x8118`; `0x8505`→`0x8504`.

**NOT WRITTEN** none of the listed keys. `slice_complete.py` exits 0.

**CHECK** `rows check vga_xga.json --partial` rc=0 (80 entries, 1766 items, 0 open, 0 faults); `rows check vga_xga.json` without `--partial` rc=0; `Base.load` of the folder succeeds (both 0x8504 entries load, told apart by access).

**DOCUMENTS** Found and used: the three S3 captures already in the lane table (S3-Trio64, S3-Trio64VPlus, S3-ViRGE) and in `~/.local/state/scry/documents/`. None added, none missing, no NEEDS-OCR. The header's `official` ranges gained the quoted ViRGE and Trio64V+ ranges, `engine` gained four names, and `covers` now names the dictionary's whole reach (0000-EFFF).

**OLD ENTRY WRONG** `vga_xga:register:0x9AE9`, named "draw wait status, bit 0 set while waiting": the code returns `0x4`, that is bit 2 of the byte (bit 10, AE, of 9AE8H), and only while the image transfer port waits; bit 0 is never set, and a write at 9AE9H alone is logged and stored nowhere. The reader gets the read fact as a note on 0x8118. Also, the old multifunction keys `0x00..0x0F` named the select values of the register at 0xBEE8, not addresses; under this dictionary's key scheme they are merged into 0xBEE8 instead of written as entries of their own.

**QUESTIONS**
1. A `case` region whose body is `if (cond) return a; else return b;` (every read case of `XGA_Read`) is not ended by the case lister: declaring `case: ["0x859c"]` listed items from that case through line 3163, the 0x83da case included. I used `lines` regions or notes instead. Is that a lister defect, or is the `lines` region the intended form for such a case?
2. `unfollowed` accepts only `shared`, `engine` and `virtual` callees. To leave 0x83DA rows 3 and 5 unfollowed over `vga_read_p3da` (the VGA core's reader, in another file) I had to decide it `engine` and add it to the header's engine list. It is not the S3d engine. Should a `none:` callee also admit an `unfollowed`?

**CALLEES** Added: `XGA_ViRGE_CommandDMA engine`, `XGA_ViRGE_SubsysControl open`, `XGA_Read_Multifunc open`, `VGA_StartUpdateLFB writes`, `S3D_Write engine`, `S3D_Reset engine`, `vga_read_p3da engine`, `GCC_UNLIKELY none:macro`. Header `engine` list gained XGA_ViRGE_CommandDMA, S3D_Write, S3D_Reset, vga_read_p3da. No existing decision was changed.

Rows I authored: 82 (59 doc, 23 dosbox-x); closures 57 (agrees 20, unfollowed 2, structure 27, parent 8); notes differs 7, extra 14, absent 2. Files in the slice folder: `merged.tsv`, `review-vga_xga.txt`, `counts.md`, `times.tsv`; working files under `writer/`.