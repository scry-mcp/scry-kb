Correcciones aplicadas y verificadas. El diccionario pasa `check --partial` en 0, el fichero `review-vga_xga.txt` está regenerado y `corrections.tsv` recoge las 26 líneas no-ok del lector.

SLICE: dx-g10-vga_xga-07 (lane dx-g10-vga_xga, dictionary vga_xga, 14 entries)

FIXED: 26
- 0x86E9 row 4 (over), row 5 (over)
- 0x8EE9 row 1 (wrong), row 2 (wrong), row 3 (wrong), row 4 (over), row 5 (over)
- 0x92E9 row 4, row 5 (over)
- 0x96E9 row 4, row 5 (over)
- 0x9EE8 row 2 (over; "first vector" dropped, the order is the BYTE SWAP bit's and 8875 is another entry's line), row 3 (over)
- 0x9EE9 row 3 (over)
- 0xA6E9 row 4, row 5 (over)
- 0xAAE9 row 4, row 5 (over)
- 0xAEE9 row 4, row 5 (over)
- 0xB2E9 row 4, row 5 (over)
- 0xBEE9 row 5, row 6 (over)
- 0xBAE9 row 4 (over), row 5 (vs: `extra` -> `differs` on row 2, since 9009 and 8538 speak of the reserved bits' read)

How: the read notes gained the quote `dosbox-x:src/hardware/iohandler.cpp:533` (the cast to `uint8_t`), where the truncation to `0FFH` happens. The write notes: the S3D_Write refusal cannot sit in an `absent` note (one whole body, one file), so the sentence was trimmed to what the cited default branch 3004-3029 does, "logs it and stores nothing", with the same net fact. 0x8EE9 rows 1-3: the parenthetical that assigned the constant to bits 15-14 is replaced by "bits 15-12 are reserved, and bits 15-14 when it holds the diagonal step constant".

KEPT: 0 (none)

CHECK: vga_xga `rows check --partial` -> rc=0 (TOTAL entries 119, items 4405, open 0, faults 0)

ALSO CHANGED: none. The sweep over the rest of the slice's `agrees` (there are none), closures and negations found no unflagged row to change: the `absent` "stores nothing" negations are backed by the whole default branch, and the doc rows the reader passed match their lines.

QUESTIONS: none that blocks a row. One note for the lane, not a check rule: the official region of 0x8EE9 (Trio64) holds only 8109-8111, 8118 and 8122, because 8112-8117 and 8121 are owned by entry `0x8108..0x810A` (outside my slice), so the upper-byte row can name the two reserved maps but cannot quote the field lines that distinguish them.