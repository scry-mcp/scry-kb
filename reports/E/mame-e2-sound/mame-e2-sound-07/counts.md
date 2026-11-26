# k054539: what the slice holds

Entries written: 17 of 17 listed.

- k054539:register:0x00..0x02:write (pitch)
- k054539:register:0x03:write (volume)
- k054539:register:0x04:write (reverb volume)
- k054539:register:0x05:write (pan)
- k054539:register:0x06..0x07:write (reverb delay)
- k054539:register:0x08..0x0A:write (loop start)
- k054539:register:0x0C..0x0E:write (start position)
- k054539:register:0x200:write (sample type / reverse)
- k054539:register:0x201:write (loop enable)
- k054539:register:0x13F:write (analog input pan)
- k054539:register:0x214:write (key on)
- k054539:register:0x215:write (key off)
- k054539:register:0x227:write (timer frequency)
- k054539:register:0x22C:write (channel active)
- k054539:register:0x22D:write (data read/write port)
- k054539:register:0x22E:write (ROM/RAM select)
- k054539:register:0x22F:write (global control)

Entries not written: none.

Rows by party: mame 43 (18 `is`, 18 `write`, 2 `when`, 2 `read`, 1 `bit 5`, 1 `bits 2-3`, 1 `bit 7`), all `vs: extra`; no `doc` row, because no official document exists. 85 quotes.

Verdicts by class: none, and none owed: an emulator-source dictionary has no `doc` row for a verdict to close on.

Other closures: key 16 (the write's latch dispatch and `switch (offset)` lines), dead 7 (the `if(0)` block's `return`), structure 3 (a `break`, an `else` and the next case label), parent 1 (0x22D's bank and pointer, held by the 0x22E entry), unseen 1 (init_chip's reset of both, out of every register's reach).

Callees added: five. `mame:keyon` and `mame:keyoff` as `writes` (they store 0x22c in their own bodies); `mame:m_apan_cb`, `mame:m_timer_handler` as `engine` (board callbacks), and `mame:regupdate` as `none:accessor`. The header's `engine` list names `update`, `read_byte`, `put_int`, `from_hz`, `adjust`, `m_apan_cb` and `m_timer_handler`. No decision that was already there was changed.

Documents: none. The chip is a Konami custom ASIC with no published datasheet. The five places were searched and their results are in the header's `searched`. Nothing to add to the document table, no capture to make, no OCR owed.

Keys as listed: the listed spelling `0x003`, `0x004` and `0x005` (three hex digits) is not the tool's canonical register key (`0x03`, `0x04`, `0x05`); the three lines in `merged.tsv` record each listed key against the entry that holds it. Every other listed key matches its entry exactly, and the two ranged ones match by range.

Datasheet candidates: `candidates.md`'s line pointers were all checked against the source and all hold; nothing there disagreed with the lines.
