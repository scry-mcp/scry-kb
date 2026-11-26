SLICE
`dx-g10-vga_s3` slice `dx-g10-vga_s3-01`, dictionary `vga_s3` (kind `register`, scope `vga_s3`), covering the S3 registers reached through the CRT controller index at 03D4h and data port 03D5h.

WRITTEN
24 entries, covering all 28 keys of `entries.tsv`:
`vga_s3:register:0x3D5`, `0x3C5`, `0x3C0`, `0x3C1`, `0x24..0x26`, `0x2D`, `0x2E`, `0x2F`, `0x30`, `0x31`, `0x35`, `0x36..0x37`, `0x38`, `0x39`, `0x3A`, `0x40`, `0x41`, `0x42`, `0x43`, `0x45`, `0x46..0x47`, `0x48..0x49`, `0x4A`, `0x4B`.
Four entries are ranged because the document gives one description for the keys together (24H/26H, 36H/37H, 46H/47H, 48H/49H); every listed key lies inside its range, so no `merged.tsv` line is owed and none is written.

NOT WRITTEN
None of this slice's list. The 0x4C+ entries belong to slice `dx-g10-vga_s3-02` and are not touched.

CHECK
`vga_s3.json`: `rows check --partial` exit 0 — 24 entries, 690 items, 0 open, 0 faults; 495 declared official lines, 493 owned by entries, 2 closed in the dictionary, 0 owned by none.

DOCUMENTS
Found and added to `pkg/knowledge_index/datasheets.json`:
- S3 86C928 GUI Accelerator data book, DB02-C, Sep 1992 (PDF `09f6ce97…`, capture `5093f692…`), maker datasheet, OCR text layer, `pdftotext -raw` 26.10.0.
- S3 Trio32/Trio64 data book, DB014-B, Mar 1995 (PDF `7528eefe…`, capture `966e0f07…`), maker datasheet, OCR text layer, same tool.

The 928 book does not describe CR2D, CR2E or CR2F, so those three entries are written against the Trio book. No document is missing and none is NEEDS-OCR.

OLD ENTRY WRONG
No old dictionary file was present in the lane; `entries.tsv` and `candidates.md` were used only as pointers. Every line pointer in `candidates.md` was checked against `vga_s3.cpp` and matched. Two names were refined against the documents without contradiction: 0x3A is the Miscellaneous 1 register and 0x36/0x37 are the Configuration 1/2 registers (the dispatch names "Reset state read 1/2" describe the same registers). The 86C928 default of CR30 is 90H on ISA/EISA and 0B0H on PCI in DOSBox-X, not one value.

QUESTIONS
One rule of the format: a ranged register key cannot describe two non-adjacent indices without also covering the gap — `0x24..0x26` answers a query for 0x25, which the chip does not define and neither document nor the dispatch lists. The alternative would be two entries quoting one official region, which rule 1 of the check forbids. No row is blocked by it; it is a property of the format, not of this dictionary.

CALLEES
Added, none changed:
- `engine`: `VGA_DetermineMode`, `VGA_SetupHandlers`, `VGA_StartResize`, `VGA_CheckScanLength`, `VGA_ActivateHardwareCursor`, `VGA_StartUpdateLFB`, `VGA_RenderOnDemandUpTo`, `VGA_SetMode`, `SD3_Reset`; and the six port hooks `vga_crtc.cpp write_p3d5`/`read_p3d5`, `vga_seq.cpp write_p3c5`/`read_p3c5`, `vga_attr.cpp write_p3c0`/`read_p3c1`.
- `none:accessor`: `has_pcibus_enable`, `crtc`, `seq`, `attr`.

The read-only audit ran over `rows review` and returned seven findings; each was verified against the cited lines and fixed (a wrong card list for CR2E, evidence of CR36's construction added from `vga_s3.cpp` 712-748, the AFF word and the noun of CR24/26 brought into their quotes, CR35's lock-list head and "lock bits" wording, and the CR43 read-back line added). `review-vga_s3.txt`, `counts.md` and `times.tsv` are in the slice folder.