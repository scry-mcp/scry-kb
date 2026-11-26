SLICE
mame-vid-01 of lane mame-vid, MAME only. Written: 19 of 22 entries. The three 315-5313 entries are not written, because the only candidate manual is a scan with an unusable OCR.

WRITTEN (19)
- `sega315_5124-device`: `sega315_5124`.
- `sega315_5124`: the ports `0x00` read, `0x00` write, `0x01` read (status), `0x01` write (control), `0x02` (V counter) and `0x03` (H counter). The read and write entries carry the access in the key.
- `sega315_5124-regs`: `0x100` to `0x10A` (R0 to R10) and `0x10B..0x10F`.
- Rows: 138 `doc` and 44 `mame`.
- Verdicts: 103 `agrees`, 0 `unfollowed`, 19 `differs`, 24 `extra`, 1 `place`.

NOT WRITTEN (3)
- `sega315_5313-device`, and the `sega315_5313` entries "data port read" and "data port write". Reason: NEEDS-OCR (see DOCUMENTS). No 5313 dictionary file exists.

CHECK
- `rows check --partial`: exit 0 for `sega315_5124-device`, `sega315_5124` and `sega315_5124-regs`.
- I also ran `rows check` without `--partial` on the three: exit 0.

DOCUMENTS
- Added to the table in `lanes/mame-vid/pkg/knowledge_index/datasheets.json`: `SegaMk3-SRM.raw.txt`, Sega's Software Reference Manual for the Sega Mark III (Rev1). Class `maker-guide`, text layer, `pdftotext -raw` 26.10.0. The PDF and the capture are in `~/.local/state/scry/documents/`. URL https://segaretro.org/images/d/d6/SoftwareReferenceManualForSegaMarkIIIEU.pdf, archive copy http://web.archive.org/web/20260405062307/https://segaretro.org/images/d/d6/SoftwareReferenceManualForSegaMarkIIIEU.pdf.
- Coordinator to confirm: the document came from Sega Retro's "official documentation" category. I could not prove from the PDF itself that Sega published it, so please confirm it is accepted.
- NEEDS-OCR sega315_5313 https://archive.org/details/sega-genesis-software-manual (the Genesis Software Manual, PDF `Sega Genesis Software Manual_text.pdf`). It is a scan and the OCR is unusable: lines such as "S$¢C00000" and fragmented register tables. I left the three entries unwritten.
- The other Sega 5313 document, the "Genesis Technical Overview", is marked confidential and was never published, so I did not use it.
- Places searched for the 315-5124 and 315-5313 before choosing: MAME's header cites only unofficial notes, Sega has no site datasheet, bitsavers has no Sega VDP, archive.org gave the Genesis manual above.

OLD ENTRY WRONG
I read the old dictionary only for the list of what to write. These are the places where the lines differ from it or from the manual.
- Old R8 and R9 text: the lines show MAME starting earlier by R8 divided by 8 columns and adding R8's low bits to each tile position, so larger R8 values move the picture right. The manual says $01 moves it left. I wrote this as `differs` (R8 row 101).
- Power-on values: the manual gives R0 $36, R1 $A0, R2 to R5 $FF, R6 $FB. MAME's `device_reset` fills the registers with 0x00 and sets only R2 to 0x0E and R10 to 0xFF, so R0 to R6 are `differs`; R7 to R10 `agrees`.
- R10 in the manual: the table says $C0 to $FF give no interrupt, but Appendix A says $C1 to $FF. In MAME, 0xC0 fires on the first border line. I wrote this as `differs` against the table row.
- Manual internal contradiction: line 173 says the screen map is 1792 bytes, line 198 says 2048. It is not used in any row.

QUESTIONS
- None block a row. Two limits of the check worth knowing:
  - An `agrees` on a case label, a `break` or a local assignment is refused: "its lines hold no effect". That forced me to cite the data-port path for the mode rows of the control write (mode `01` and `11`) and to give some register rows only the store.
  - A closure over a local assignment (for example line 887) is refused as closing no listed item.

CALLEES
- 32 decisions added to the lane's `callees.json`, none changed from the existing ay8910 ones (list in `counts.md`).
- Changed while writing: `std::fill` from `none:libc` to `writes`, before any dictionary used the old value. I did this so a reset that zeroes the register file counts as an effect for the R7, R8 and R9 power-on rows.
- `write_byte` is `writes`, and `load_vram_addr`, `write_memory`, `cram_write`, `check_pending_flags`, `vcount`, `hcount` and `hcount_latch` are `open`.
- Audit: the sonnet auditor reported 13 findings. I read the code lines for each, and all stood in full or in part: overclaimed mode and bit sentences, missing preconditions (a status read, the R0/R1 interrupt update), `agrees` that cited too little for the control-write mode rows, and an "SN76489" name that no cited line shows. I fixed them. The cap of two review passes is reached.
- One finding I did not change: R0 row 1 and the R3 and R4 diagram rows are closed on the store of line 896 only, which is the accepted way to close a row about a stored value. A reader may still judge them thin.
- Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-vid/mame-vid-01/`: `review-<dictionary>.txt` for the three dictionaries, `counts.md`, `times.tsv`. The scripts that generate the JSON are in `writer/`.