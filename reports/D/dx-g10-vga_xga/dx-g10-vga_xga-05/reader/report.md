SLICE dx-g10-vga_xga-05 (dictionary vga_xga, 15 entries): 143 rows read, 63 closures read (34 agrees, 29 unfollowed).

Verdicts: 198 ok, 4 vs, 4 agrees-no.

Every line that is not ok:

```
vga_xga	0xAD7C	agrees dosbox-x 4	agrees-no	2958 only stores bits 28-29 into polyycount; nothing updates an edge; the use that does is vga_xga.cpp:2325-2326
vga_xga	0x850C	11	vs	extra's subject (bits 9-6 FIFO status) is doc row 5, quoted 11201-11210; it should be differs or absent naming row 5
vga_xga	0x8504	agrees dosbox-x 5	agrees-no	2425-2430 act only on 10b (reset); nothing acts on 01b 'S3d Engine enabled'
vga_xga	0x8504:read	8	vs	extra's subjects are doc row 4 (slots free, 11073-11078) and row 5 (engine status, 11079-11081); it should be differs or absent naming one
vga_xga	0x8590	agrees dosbox-x 2	agrees-no	2980 only stores bit 1 in cmd_dma_base; the buffer-size selection the row names is vga_xga.cpp:2441-2442
vga_xga	0x8594	6	vs	official lines speak of bit 16 (11299-11300) and of bits 1-0 (11295); the read-back note should be differs naming one of them, not extra
vga_xga	0x8118	18	vs	row 1 is the 8118/9AE8 mapping; the note's subject is AE, doc row 4 (8755-8757), which already closes agrees on 3127
vga_xga	0xBEE8	agrees dosbox-x 11	agrees-no	362 shows only case 10 returning control2; the increment half of the row is line 351 (read_sel++), not cited
```

Files written in the reader folder: `reader.tsv`, `times.tsv`.