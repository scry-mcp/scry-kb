**SLICE**
mame-vid-02 of lane mame-vid, MAME only. I wrote none of the 22 entries, because the only official document of the 315-5313 is a scan whose text is unusable. This is the same blocker slice 01 hit for its three 5313 entries.

**WRITTEN**
0.

**NOT WRITTEN**
22, all with the same reason (NEEDS-OCR, see DOCUMENTS):
- `sega315_5313-device`: `chip:device:sega315_5313`.
- `sega315_5313` (9 entries): `0x00..0x03` data port read and write, `0x04..0x07` status and control port, `0x08..0x0F` HV counter and HV counter write, `0x10..0x17` PSG write and read, `0x18..0x1F` unmapped.
- `sega315_5313-regs` (15 entries): `0x100` to `0x10E`.

**CHECK**
No dictionary was created or touched, so no `rows check --partial` ran and there is no exit code to quote. I made no `Agent` audit because there were no rows to audit.

**DOCUMENTS**
- NEEDS-OCR sega315_5313 https://archive.org/details/sega-genesis-software-manual. This is the Genesis Software Manual. I ran `pdftotext -raw` on its `Sega Genesis Software Manual_text.pdf` and read the register and DMA pages. They come out as garbage ("S$¢C00000", "Same data fr", "VisRAM: act) om.e:c.0"), so I cannot quote them exactly. The archive.org DjVu text has the same defect.
- I did not re-OCR the scan myself, since the mandate says a scan is not captured by the writer. `tesseract` is installed on this machine, so a re-OCR is possible if you authorise it.
- Sega Retro's file pages (the Genesis Software Manual PDFs of 150 and 183 pages) are blocked by its anti-bot check, both directly and through a web.archive.org copy. I could not see whether they have a better text layer.
- The Genesis Technical Overview is marked confidential and was never published, so I did not use it.
- Nothing was added to the document table.
- I left a download directory, `/tmp/mv02-dl`, because the removal was refused by the safety check. The removal is yours to approve. It holds only my downloads (the text PDF, the DjVu text, and pages that the anti-bot check blocked).

**OLD ENTRY WRONG**
Not checked, because I wrote no rows.

**QUESTIONS**
None about the check's rules. For the lane: if no one supplies a usable capture of the manual, the three dictionaries cannot be written as `official`. As `source: emulator` they would need the coordinator's confirmation that no official document exists, and one does exist (it is only unreadable). Choose between authorising a `tesseract` re-OCR with a new capture tool in the document table, and letting the coordinator find another capture.

**CALLEES**
None added or changed.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-vid/mame-vid-02/`:
- `counts.md`
- `times.tsv`
- `review-sega315_5313.txt`
- `review-sega315_5313-regs.txt`
- `review-sega315_5313-device.txt`

The three review files each say that no dictionary was written.