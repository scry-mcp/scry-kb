SLICE: dx-g7-mpu401-01, lane dx-g7-mpu401, dictionary `mpu401` (22 listed keys), emulator dosbox-x.

WRITTEN: 7 entries, covering all 22 keys — `mpu401:register:0x330`, `mpu401:register:0x331`, `mpu401:register:0x2A20..0x2A2F` (the 16 IMF keys as one ranged entry), `mpu401:register:0xC8D2`, `mpu401:register:0xC9D2`, `mpu401:register:0xE0D0`, `mpu401:register:0xE0D2`. 37 rows: 10 `doc`, 27 `dosbox-x` (21 notes `extra`, 6 `place`, 12 closures `agrees`).

NOT WRITTEN: none.

CHECK: `mpu401` — `rows check --partial` exit 0; `rows check` exit 0 (111 items, 0 open, 0 faults; official lines 32, owned 24, closed 8, unowned 0).

DOCUMENTS: found and added Roland's MPU-401 Technical Reference Manual (version 1.5), captured with `pdftotext -raw` 26.10.0 and kept as `MPU401-TRM.{pdf,raw.txt}` in `~/.local/state/scry/documents/`; its row is in `pkg/knowledge_index/datasheets.json`. The port decode (lines 267-289) and the status bits with the reset read (2141-2149) are its declared programming model. No document missing, no NEEDS-OCR.

OLD ENTRY WRONG:
- The SB16 pair is misplaced. The old list puts the "SB16-style data port" at C8D2 and the command/status port at C9D2 (base+0x100). The code installs that pair only for bases 0x80D2-0x80DE (data base, command base+0x100); at a base of 0xC8D2 it takes the PC-98 branch instead and installs data at 0xC8D2 and command at 0xC8D4, and 0xC9D2 receives no handler at all. The source's own comment (`C8D2h, C9D2h`) contradicts the condition above it. The two entries now say this.
- The listed ids spell the ports with four digits (`0x0330`); the format's canonical key is `0x330`, so the written ids drop the leading zero.
- The IMF ports are named "IMF (MIDI instrument)" in the old list; the code says only `IMF_Write` and logs `IMF:Wr`, so the expansions are not in the lines.

QUESTIONS: the ownership rule that a line of the declared official model belongs to exactly one entry is what stops sibling entries quoting the same table. The manual's decode header (line 269, which names the A0/A1/RD*/WR* columns) sits in the data-port entry's region, so the command/status entry cannot quote it and its rows name STATPORT/COMPORT without the address bit; row 1 of `mpu401:register:0x331` is the row it shapes. Is that intended, or should a table header be quotable by every entry that reads the table?

CALLEES: four decisions added, all `engine` — `PIC_DeActivateIRQ`, `MPU401_WriteCommand`, `MPU401_WriteData`, `MPU401_EOIHandlerDispatch` (their behaviour is the command dictionary's or the MIDI engine's). None changed.

Files in the slice's folder: `review-mpu401.txt`, `counts.md`, `times.tsv`.