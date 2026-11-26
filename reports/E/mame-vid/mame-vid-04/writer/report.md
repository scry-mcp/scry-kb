**SLICE**
mame-vid-04 of lane mame-vid, MAME only.

**WRITTEN**
41 of 41. I did not write them as `source: emulator` because the slice is unreadable; they are `source: emulator` because `unreadable.txt` lists the 315-5313 manual.
- `sega315_5313-device`: `chip:device:sega315_5313`.
- `sega315_5313`: 9 entries (data port read/write, status, control port, HV counter and its write, PSG write/read, unmapped).
- `sega315_5313-regs`: 28 entries, `0x100`..`0x117`, `0x118..0x11F`, `0x200`..`0x202`.
- `sega315_5313-commands`: `0x00..0x7F`, `0x80..0xBF`, `0xC0..0xFF`.

All 179 rows are MAME notes of class `extra`, with no `doc` rows.

**NOT WRITTEN**
None. The earlier slices 01 to 03 wrote nothing (NEEDS-OCR) because they ran before the manual was listed in `unreadable.txt`.

**CHECK**
`rows check` without `--partial` exits 0 for all four (each run after the last edit):
- `sega315_5313-device`: rc=0, 109 items, 0 open.
- `sega315_5313`: rc=0, 289 items, 0 open.
- `sega315_5313-regs`: rc=0, 104 items, 0 open.
- `sega315_5313-commands`: rc=0, 122 items, 0 open.

The audit was one `opt-postwork-auditor` pass over `rows review`. I could not verify finding 9 (values hidden by the print's line truncation) from the review print; I checked them against the source lines and left them as written.

I checked the other findings by reading the source lines and fixed all that stood:
- 0x114 bit range for a 68k transfer.
- The register-count claim on a transfer abandoned at VSRAM address 0x80.
- Stores of registers above 0x0A, which depend on bit 2 of register 0x01.
- The HV counter horizontal position (480 and the no-frame-rate case).
- Decimal numbers changed to hex.
- Bit 13 of the control word versus bit 5 of the register number.
- The `CODE_*` macros, now quoted from `315_5313.h`.
- The V counter table starts.
- The backdrop fill, the CRAM pens and the 0x10A line conditions.

I wrote `review-<dictionary>.txt` for each of the four dictionaries, `counts.md` and `times.tsv`.

**DOCUMENTS**
None added to the document table; no NEEDS-OCR. `searched` names the Genesis Software Manual scan on archive.org, and says it cannot be captured line for line. I ran one web search for a bitsavers copy and found none.

**OLD ENTRY WRONG**
- The old regs entries say registers 0x06, 0x08, 0x09 and 0x0E are "stored and unused". The code's only link to them is the comments `6?`, `8?`, `9?`, `e?` and a store the bit 2 test can skip, so the rows say that and no more.
- The old commands entries say fill and copy start "when the code is 1, 3 or 5" or similar. The code tests the low four bits of the code, because the DMA bit 0x20 is also set, so the rows say that.
- I did not copy sentences from the old entries; any other old claim that the quoted lines do not show was dropped.

**QUESTIONS**
- The `quote` limit of 12 lines made me quote a whole `switch` by its case labels (unmapped read, `0x18..0x1F`). A negation over a body longer than 12 lines cannot be shown whole, so rows like that name the cases instead.
- Several dictionaries now share `callees.json`. Another writer may add the same callee with another decision; I added only new lines.

**CALLEES**
55 decisions added to the shared `callees.json`, none changed. One of my additions, `screen_hpos`, was already there as `none:accessor`, so I kept it.
- `open`: `get_hposition`, `get_scanline_counter`, `get_hres`, `update_code_and_address`, `vdp_vram_write`, `vdp_cram_write`, `vdp_vsram_write`, `write_cram_value`, `handle_dma_bits`, `vdp_set_register`, `vdp_vram_r`, `vdp_vsram_r`, `vdp_cram_r`, `vdp_address_inc`, `insta_68k_to_vram_dma`, `insta_68k_to_cram_dma`, `insta_68k_to_vsram_dma`, `insta_vram_copy`, `vdp_get_word_from_68k_mem`.
- `writes`: `vram_w`.
- `engine`: `rand`, `set_pen_color`, `psg_w`, `replace`, `set_entries`, `device_add_mconfig`, `device_reset`, `m_sndirqline_callback`, `m_32x_interrupt_func`, `configure`, `adjust`, `m_lv4irqline_callback`, `m_lv6irqline_callback`, `spin_until_time`, `read_word`.
- `none:*`: the logging calls, the `CODE_*` macros, `swapendian_int16`, `pen`, `get_framerate`, `elapsed`, `attoseconds`, `hpos`, `from_usec`, `from_ticks`, `from_nsec`, `isnull`, `set`, `frame_period`, `MEGADRIV_VDP_VRAM`.

The generator scripts that wrote the dictionaries stay in `writer/work/`.