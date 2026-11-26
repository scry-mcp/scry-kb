# mame-vid-01 counts

Entries written: 19 of 22.
- sega315_5124-device: 1 (sega315_5124)
- sega315_5124 (ports): 6 (0x00 read, 0x00 write, 0x01 read, 0x01 write, 0x02, 0x03)
- sega315_5124-regs: 12 (R0 to R10 as 0x100 to 0x10A, R11 to R15 as 0x10B..0x10F)

Entries not written: 3, all of the chip 315-5313 (sega315_5313-device, and the two entries "data port read" and "data port write" of sega315_5313). Reason: NEEDS-OCR, see DOCUMENTS in the last message.

Rows by party: doc 138, mame 44 (dosbox-x none: the dictionaries declare only mame).

Verdicts by class:
- agrees closures: 103 (one per row and place; several on one row are one verdict)
- unfollowed closures: 0
- notes differs: 19, extra: 24, place: 1, absent: 0

Callees added to the lane table: 32 (std::begin, std::end, std::fill (writes), set_display_settings, PALETTE, sega315_5124_palette, DERIVED_CLOCK, SEGAPSG, add_route, LOGREGWRITE, LOGVIDMODE, tag, screen_hpos, load_vram_addr, check_pending_flags, write_memory, cram_write, vcount, hcount, hcount_latch, read_byte, write_byte (writes), space, side_effects_disabled, vpos, height, screen, m_n_int_cb, remaining, BIT, LOGVCOUNTREAD, frame_number). Changed: none of the ay8910 decisions; `std::fill` went from none:libc to writes while I was writing, before any dictionary relied on it, and `read_byte` stays engine.

Documents: found and added 1 (SegaMk3-SRM.raw.txt, Sega's Software Reference Manual for the Mark III, text layer). Missing: the 315-5313 (only a scan with an unusable OCR exists).

Checks: `rows check --partial` and `rows check` (no --partial) both exit 0 on the three dictionaries.
