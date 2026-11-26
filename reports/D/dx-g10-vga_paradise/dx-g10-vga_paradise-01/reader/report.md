SLICE dx-g10-vga_paradise-01
rows read: 118
closures read: 16
verdicts: ok 129, over 0, wrong 0, vs 2, party 0, agrees-no 3, unfollowed-no 0, unreadable 0

Not `ok`:

- vga_paradise:register:0x09 row 103 `vs` — the note's subject is spoken of by this entry's own lines 3974 (64KB partition) and 3995-3996 (4KB segments), so it is a differs naming row 6 or 4, not extra.
- vga_paradise:register:0x09 agrees dosbox-x 3 `agrees-no` — vga_paradise.cpp 56-62 show PR0A setting the bank when PR1 bit 3 is 0 but no 64KB window; the size is vga.cpp 985-987, cited only by note 103.
- vga_paradise:register:0x09 agrees dosbox-x 4 `agrees-no` — vga_paradise.cpp 61 casts PR0A to uint8_t, eight offset bits where the row says six; the comment at 51-55 records the assumption, so the code does more than the row.
- vga_paradise:register:0x0B row 110 `vs` — doc row 6 of this entry, 4142-4146, speaks of the size field and its four values, so this is a differs naming row 6, not extra.
- vga_paradise:register:0x0B agrees dosbox-x 5 `agrees-no` — vga_paradise.cpp 232-240 set bits 6-7 from the configured size (the size sets the bits) and line 87 lets a guest write keep every bit but 3, so no write extends the buffer as the row says.

Written: `reader/reader.tsv` (134 lines) and `reader/times.tsv`. Nothing else edited.