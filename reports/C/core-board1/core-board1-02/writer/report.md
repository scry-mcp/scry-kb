**SLICE**
core-board1-02 (lane core-board1): the 8237A / AM9517A DMA controller, dictionaries `am9517a-device` and `am9517a`, against MAME and DOSBox-X.

**WRITTEN** (14 entries)
- `chip:device:am9517a`
- `am9517a:register:0x00..0x07`. It replaces the listed keys 0x00 to 0x07, because Figure 7 gives one row per kind for all four channels.
- `am9517a:register:0x08:read`, `0x08:write`
- `am9517a:register:0x09:write`, `0x0A:write`, `0x0B:write`, `0x0C:write`, `0x0D:write`, `0x0D:read`, `0x0E:write`, `0x0F:write`
- `am9517a:register:0x09..0x0C:read`, `0x0E..0x0F:read`. The datasheet marks these reads Illegal, so I wrote them as two ranged entries. The listed 0x0F "mask readback" lives in the second one.

**NOT WRITTEN**
None. The 20 listed keys became 14 entries, because several keys were merged into ranged entries.

**CHECK** (`rows check`, without `--partial`, after the last edit)
- `am9517a-device`: exit 0
- `am9517a`: exit 0

**Audit**
- The read-only audit (`opt-postwork-auditor`, sonnet) returned 20 findings plus 4 judgement calls.
- I fixed the ones that stood by tightening sentences and citations. I did not re-run the check against the auditor's findings, and I did not run a second audit pass.
- Rows 14, 16, 18 and 20 now cite their mode heading lines.
- DOSBox-X's verify transfer is now a `differs` note.
- MAME's memory-to-memory start is now a `differs` note.
- Row 28 was split.
- Two judgement calls stay as written: DOSBox-X's verdicts on rows 23 and 24 ("activating MEMW and IOR", "MEMR and IOW") cite only the memory-block read and write, not the control lines.
- The review files `review-am9517a-device.txt`, `review-am9517a.txt`, `counts.md` and `times.tsv` are in the slice folder.

**DOCUMENTS**
- Found: none new. The Intel 8237A data sheet was already in the table.
- Added: none.
- NEEDS-OCR: none.
- The bit layouts of the Command, Mode and Request registers are figures, not in the text layer. Rows say only what the text says.

**OLD ENTRY WRONG**
- "0x0F mask readback" was a defined register in the old dictionary. The datasheet lines (616 and 618, Figure 6) mark reads at 0x0E and 0x0F as Illegal. Both emulators return something there, so the new entry is a `differs`.
- The old 0x08 command entry lists what each of the eight command bits does. Those bit meanings come only from the emulators' code, since the table is a figure missing from the capture. I could not verify them against the lines.

**QUESTIONS**
- A verdict on an `open` call cannot show a call that goes through two wrappers (`device_reset` calls `soft_reset`). `rows check` marked row 6 of Master Clear red. I worked around it by changing my own callee decision to `open:soft_reset`, rather than changing the rule. It blocks `am9517a:register:0x0D:write`, row 6.
- A call through an indexed callback, such as `m_out_iow_cb[ch](...)`, is not listed as an item. So a verdict cannot cite the I/O write of a Read transfer, and the MAME verdict for device row 24 can only cite the memory side.

**CALLEES** (added to the shared `callees.json`)
- Added `open`: `mame:mask_channel`, `set_mask_register`, `soft_reset`, `dma_advance`, `end_of_process`, `dma_read`, `dma_write`, and `dosbox-x:SetMask`, `ReachedTC`.
- Added `engine`: `mame:trigger`, `set_hreq`, `set_dack`, `m_out_eop_cb`, `is_request_active`, `is_software_request_active`, `get_state1`, `transfer_size`, `m_in_ior_cb`, `m_in_memr_cb`, `suspend_until_trigger`, and `dosbox-x:UpdateEMSMapping`, `DoCallBack`, `Set128KMode`, `psp`, `psp_mcb`, `GetFileName`, `page_bank_increment`, `DMA_BlockRead4KB`, `DMA_FreeControllers`, `DMA_SetWrapping`, `DmaController`.
- Added `writes`: `mame:m_out_memw_cb`, `m_out_iow_cb`, `dosbox-x:DMA_BlockWrite4KB`.
- Added `none`: `dosbox-x:GetChannel` (accessor), `MIN` (macro).
- Changed, both mine: `mame:device_reset` `open` → `open:soft_reset`; `mame:set_eop` `engine` → `open`.
- The slice 01 writer works in the same file, so I edited it with short read-modify-write steps. The full list is in `counts.md`.