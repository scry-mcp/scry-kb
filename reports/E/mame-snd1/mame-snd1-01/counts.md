# Counts, slice mame-snd1-01

Entries of the list: 22. Written by this writer: 9 (ids below). Already in the folder
(pilot, mapped onto the list, brought to the rules, not written again): ay8910-device (1)
and ay8910 (7 entries standing for the 13 list lines, see OLD ENTRY note in the report).
Not written: none.

Written: okim6295:device:okim6295, okim6295:register:0x00:read, okim6295:register:0x00:write,
okim6295:command:0x00..0x7F, okim6295:command:0x80..0xFF, msm5205:device:msm5205,
msm5205:register:0x00, msm5205:register:0x01, msm5205:register:0x02.

Rows (the 9 written entries): doc 60, mame 29.
Notes by vs: differs 7, extra 18, place 4, absent 0.
Verdict closures: agrees 25, unfollowed 2 (a verdict per doc row is one class; several
agrees on one row count once).
Pilot entries touched in passing: 8 (ay8910-device 1, ay8910 7): rows doc 79, mame 18.

Callees added: mame:started, device_clock_changed, generate_adpcm, logerror, timer_alloc,
toggle_vck, update_adpcm, m_vck_legacy_cb, m_vck_cb, sample_t, fill, compute_tables, BIT, bind,
from_ticks, get_prescaler (open:msm5205_device::get_prescaler), adjust, clocks_to_attotime,
adpcm_capture_divisor. No existing decision changed.

Documents: found and added 1: OKI-VoiceSynthesis-1994.raw.txt (OKI 1994 voice synthesis
data book, bitsavers copy, OCR layer) for MSM6295 and MSM5205. Missing: none. NEEDS-OCR: none.
