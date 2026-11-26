# dx-g10-vga_xga-06 — counts

Dictionary: `vga_xga` (register), `pkg/knowledge_rows/vga_xga.json`. Emulator: dosbox-x.
Documents: the three S3 captures already in the lane's table (Trio64, Trio64V+, ViRGE); none
found, none added, no NEEDS-OCR.

## Entries

Listed keys: 28. Written: 25 entries holding 25 keys. Merged into an existing entry: 3
(`merged.tsv`): the read selects 0x07, 0x08 and 0x09 into 0xBEE8, whose read half already
states that DOSBox-X returns zero for read indices 7, 8 and 9.

- Read-back entries (`access: read`), one per S3d 2D register offset, each resting on Table
  19-1 of the ViRGE capture and on the case of `XGA_ViRGE_Read2D`: 0xD4, 0xD8, 0xDC, 0xE0,
  0xE4, 0xE8, 0xEC, 0xF0, 0xF4, 0xF8, 0xFC, 0x100, 0x104, 0x108, 0x10C, 0x168, 0x16C, 0x170,
  0x174, 0x178, 0x17C.
- Port entries: 0x42E8 (Subsystem Status read and Subsystem Control write), 0x46E8 (Video
  Subsystem Enable), 0x4AE8 (Advanced Function Control) and 0x82E9 (upper byte of the current
  V-position).

Not written: none.

## Rows

- `doc` rows: 58 — 27 `is`, 23 `read`, 8 `write`.
- dosbox-x notes: 18 — 8 `extra`, 9 `differs`, 1 `absent`.
- Closures: 26 `agrees` (over the 21 read rows, five of them with two places) and 5
  `structure` (the four handler-installing lines and the default branch of XGA_Write for 82E9).

## Verdicts

31 `doc` rows owe a verdict.

- agrees: 21 rows (the read rows of the read-back entries; 26 places).
- differs: 9 rows (the two read rows and the seven write rows of the port entries: XGA_Write
  sends 42E8H, 46E8H and 4AE8H to the image transfer port on a ViRGE and only logs them on a
  Trio64V+, and XGA_Read returns 0FFFFFFFFH for 42E8H and 82E9H).
- absent: 1 row (0x82E9 write: the default branch logs the write and stores nothing).
- extra: 8 notes (the 2D Line and 2D Polygon groups whose offset the table gives another
  register, and which `XGA_ViRGE_Read2D` still reads back as the 2D register).

## Callees

None added, none changed.

## Header changes

- `official` ranges gained the lines this slice claims: S3-ViRGE 8988-8991, 8997-9011 and
  9034-9039; S3-Trio64VPlus 8540-8545, 8551-8577, 8578-8582, 8586-8618, 8619-8623, 8624-8650
  and 8656-8665; S3-Trio64 6828-6830 and 6851-6863. No existing range was changed.
- `covers` now names the four I/O ports the dictionary holds.

## Shape notes

- The document is a memory map: for the read-back entries the official region is the Table
  19-1 row (plus the map's prose at 8988-8991), because the register sections themselves are
  owned by the write entries of slices 03 and 04 and a line belongs to one entry.
- The port entries rest on the Trio64V+ and Trio64 captures, not the ViRGE one: the three
  registers and the current V-position are documented there.
