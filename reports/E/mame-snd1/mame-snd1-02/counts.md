# Counts, slice mame-snd1-02

Entries of the list: 22. Written: 17. Not written: 5 (ym3526-device, ym3526 0x01 to 0x04: NEEDS-OCR).

Written: upd7759:device:upd7759; upd7759:register:0x00 to 0x04; upd7759:command:0x00,
0x01..0x3F, 0x40..0x7F, 0x80..0xBF, 0xC0..0xFF; msm5205:register:0x03 to 0x08.
Sources: official 7 (device, 5 registers, msm5205 0x04), emulator 10 (5 commands, msm5205 0x03,
0x05, 0x06, 0x07, 0x08).

Rows: doc 48, mame 53. Notes by vs: extra 31, place 13, differs 4, absent 5.
Verdict closures: agrees 11 (one per row; several places on a row count once), unfollowed 1.

Callees added: mame:scheduler, synchronize, timer_expired_delegate, internal_reset_w,
internal_start_w, internal_port_w, internal_md_w, device_reset (open:upd775x_device::device_reset),
device_start (open:upd775x_device::device_start), LOG_STATE, from_hz, drq_update, m_drqcallback,
notify_clock_changed. No existing decision changed.

Documents: found and added 1: NEC-DSP-Speech-1992.raw.txt (NEC 1992 DSP and speech processor
products data book, bitsavers copy, OCR layer) for the uPD7759. Missing: an accepted YM3526
document with a text layer. NEEDS-OCR: ym3526.
