The slice is complete. Final message:

**SLICE** — `dx-g10-vga_xga-03`, lane `dx-g10-vga_xga`, dictionary `vga_xga` (register), emulator `dosbox-x`. 28 listed keys, all S3 XGA write ports.

**WRITTEN** — 14 entries, 28 keys (13 listed keys are covered through `merged.tsv`, and 0x83D5 lies inside the range 0x83D4..0x83D5):

`0x8EE8`, `0xB2E8`, `0xB6E8` (with 0xBAE8), `0xBEE8`, `0xE2E8`, `0x83D4..0x83D5`, `0xA4D4` (with 0xA8D4, 0xACD4), `0xA4D8` (0xA8D8, 0xACD8), `0xA4DC` (0xA8DC, 0xACDC), `0xA4E0` (0xA8E0, 0xACE0), `0xA4E4` (0xA8E4, 0xACE4), `0xA4E8` (0xACE8), `0xA4EC` (0xACEC), `0xA4F0`.

45 `doc` rows (22 `on: is`), 5 emulator notes (2 `differs`, 3 `extra`), 35 `agrees` closures, 31 `structure` closures.

**NOT WRITTEN** — none.

**CHECK** — `rows check --partial` on `vga_xga`: **rc=0**. Total 52 entries, 956 items, open 0, faults 0; official lines 647, all owned. The one read-only audit (opt-postwork-auditor, sonnet) returned six findings; I verified each against its lines and all six stood, so all six were fixed (the 8x8 statement unquoted in the two mono-pattern rows, the bit range unquoted in 0xB6E8, the colour-depth mapping wrong in 0xA4F0, the 32-bpp half-true in the 0xB2E8 note, the missing "bits 15-12 reserved" in 0xA4E4). The check above is the post-fix run.

**DOCUMENTS** — found and added the S3 ViRGE Integrated 3D Accelerator datasheet (DB019-B, Aug 1996, from bitsavers/archive.org): `S3-ViRGE.pdf` and its `pdftotext -raw` capture in `~/.local/state/scry/documents/`, with its row (maker-datasheet, ocr, 26.10.0) in the package's `knowledge_index/datasheets.json`. Used `S3-Trio64.raw.txt` and `S3-Trio64VPlus.raw.txt`, already held. No NEEDS-OCR.

**OLD ENTRY WRONG** — no line contradicted the old dictionary. Two of its names are narrower than the documents: 0x8EE8 is not only DEST_X but the destination X-position/Diagonal Step Constant register, and 0xE2E8 is the Pixel Data Transfer register, not a draw-wait command (the emulator implements it through its draw-wait path, which is now an `extra` note).

**QUESTIONS**
1. The Trio64 capture's indexed-register descriptions (lines 8536-8584) are already owned by the packed-MMIO entries written in slices 01 and 02, so the 0xBEE8 entry had to quote the Trio64V+ capture for the same registers. The entry reads correctly, but two captures describing one register means a later reader sees the same facts owned by different documents. Is that the intended outcome of "a line belongs to one entry", or should the twins of one register share an owner?
2. 0xA4E8 and 0xA4EC both hold `set__mono_pat_dword` as a region: the two mono pattern dwords are one function indexed by port, and each entry needs the store to show its own half. The check accepts it, but the docs say a function has one line in the table and its body is one entry's region; worth stating whether two entries may hold one function's body.
3. The 30-word cap forced the 0xB2E8 note and the 0xA4F0 row into a compressed form ("4 in 4 bpp, 8 in 8 … by control1 bit 9"). Is that cap a hard limit for a row that maps three colour depths, or may such a row be split in two?

**CALLEES** — 12 decisions added, none existing changed: `XGA_VIRGE_2D_ALL` writes, `XGA_DrawWait` writes, `vga_write_p3d4` writes, `vga_write_p3d5` writes; `XGA_Write_Multifunc` open, and `set__src_base`, `set__dst_base`, `set__left_right_clip_00dc`, `set__top_bottom_clip_00e0`, `set__src_dest_stride_00e4`, `set__mono_pat_dword`, `set__mono_pat_bgcolor` open. The two decisions already in the table were used unchanged: `XGA_SetDualReg` (writes) and `XGA_DrawCmd` (engine).