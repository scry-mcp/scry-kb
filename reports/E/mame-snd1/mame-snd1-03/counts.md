# Counts, slice mame-snd1-03

Entries of the list: 14. Written: 14. Not written: 0.

Written: chip:device:ym3526 (dictionary ym3526-device); ym3526:register:0x01, 0x02, 0x03, 0x04,
0x08, 0xBD, 0xA0..0xA8, 0xB0..0xB8, 0xC0..0xC8, 0x20..0x35, 0x40..0x55, 0x60..0x75, 0x80..0x95.
All sources are official (the Yamaha YM3526 data sheet); none is `source: emulator`.

Rows: doc 58, mame 22. Notes by vs: extra 17, place 1, differs 2, absent 2.
Verdict closures: agrees 34 verdicts (87 closure places), unfollowed 0.
Doc rows by subject: is 21, when 8, reset 2, write 27.

Callees added to the pilot's table (none changed): bitfield, intf, clock_prescale, status_mask,
log_fm_write, ymfm_sync_mode_write, ymfm_sync_check_interrupts, keyonoff, set_reset_status,
update_timer, ymfm_set_timer, ymfm_set_busy_end, ymfm_update_irq, read_status, status, fill_n,
write_address, write_data, the accessors of ymfm_opl.h (irq_reset, reset_timer_a/b, load_timer_a/b,
enable_timer_a/b, timer_a_value, timer_b_value, csm, note_select, rhythm_enable, lfo_am_depth,
lfo_pm_depth, ch_*, op_*, waveform_enable), plus three file-specific keys for names the pilot
decided for another chip: `write` in ymfm_opl.cpp and in ymfm_fm.ipp (writes), `reset` in
ymfm_opl.cpp (writes).

Documents: found and added 1: YM3526.raw.txt (Yamaha YM3526 data sheet, catalog LSI-2135260,
10 pages, archive.org text layer, class maker-datasheet, text ocr). Missing: none.
