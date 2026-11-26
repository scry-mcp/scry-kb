SLICE dx-g10-vga_xga-06 (lane dx-g10-vga_xga, dictionary vga_xga, 26 entries)

- rows read: 93
- closures read: 45 (30 `agrees`, 15 `closed`)
- verdicts: ok 119, over 18, vs 1; wrong 0, agrees-no 0, unfollowed-no 0, party 0, unreadable 0

Files written: `reader/reader.tsv`, `reader/times.tsv`.

Every line that is not `ok`:

```
vga_xga:register:0xBEE8  row 15  over  363 shows only the default return; "past the ten" and "keeps incrementing" need the cases 0-10 and the switch's read_sel++ (true around: dosbox-x:src/hardware/vga_xga.cpp 351-363)
vga_xga:register:0xBEE8  row 18  vs    class extra is wrong: 9035, 9041, 9049 and 9055 state Power-On Default: Undefined for these scissors, so the power-on value is spoken of; the note belongs as differs on row 3.
vga_xga:register:0xE8:read   row 3  over  3079 shows only case 0x0E8 returning r.mono_pat; "of the 2D Line group" needs the block selection r is chosen by (true around: dosbox-x:src/hardware/vga_xga.cpp 3070-3079); the empty Line column is datasheet:S3-ViRGE.raw.txt:9002 read with its layout.
vga_xga:register:0xEC:read   row 3  over  3080 shows only case 0x0EC returning the high dword; "of the 2D Line group" needs the block selection r is chosen by (true around: dosbox-x:src/hardware/vga_xga.cpp 3070-3080).
vga_xga:register:0xF0:read   row 3  over  3081 shows only case 0x0F0 returning r.mono_pat_bgcolor; "of the 2D Line group" needs the block selection r is chosen by (true around: dosbox-x:src/hardware/vga_xga.cpp 3070-3081).
vga_xga:register:0xF8:read   row 3  over  3083 shows only case 0x0F8 returning r.src_bgcolor; the two named groups need the block selection r is chosen by (true around: dosbox-x:src/hardware/vga_xga.cpp 3070-3083).
vga_xga:register:0xFC:read   row 3  over  3084 shows only case 0x0FC returning r.src_fgcolor; the two named groups need the block selection r is chosen by (true around: dosbox-x:src/hardware/vga_xga.cpp 3070-3084).
vga_xga:register:0x104:read  row 3  over  3086 shows only case 0x104 returning the width/height; the two named groups need the block selection r is chosen by (true around: dosbox-x:src/hardware/vga_xga.cpp 3070-3086).
vga_xga:register:0x108:read  row 3  over  3087 shows only case 0x108 returning r.rect_src_x/r.rect_src_y; the two named groups need the block selection r is chosen by (true around: dosbox-x:src/hardware/vga_xga.cpp 3070-3087).
vga_xga:register:0x10C:read  row 3  over  3088 shows only case 0x10C returning r.rect_dst_x/r.rect_dst_y; the two named groups need the block selection r is chosen by (true around: dosbox-x:src/hardware/vga_xga.cpp 3070-3088).
vga_xga:register:0x42E8  row 6  over  3185 and 3196-3198 show the default and the 0xFFFFFFFF return; that a read at 42E8 reaches it needs the switch, which has no 0x42e8 case (true around: dosbox-x:src/hardware/vga_xga.cpp 3124-3198).
vga_xga:register:0x42E8  row 7  over  3004-3011 and 3028 show what the default branch does; that a write at 42E8 lands there needs the switch, which has no 0x42e8 case (true around: dosbox-x:src/hardware/vga_xga.cpp 2491-3030).
vga_xga:register:0x42E8  row 8  over  3004-3011 and 3028 show what the default branch does; that a write at 42E8 lands there needs the switch, which has no 0x42e8 case (true around: dosbox-x:src/hardware/vga_xga.cpp 2491-3030).
vga_xga:register:0x46E8  row 4  over  3004-3011 and 3028 show what the default branch does; that a write at 46E8 lands there needs the switch, which has no 0x46e8 case (true around: dosbox-x:src/hardware/vga_xga.cpp 2491-3030).
vga_xga:register:0x46E8  row 5  over  3004-3011 and 3028 show what the default branch does; that a write at 46E8 lands there needs the switch, which has no 0x46e8 case (true around: dosbox-x:src/hardware/vga_xga.cpp 2491-3030).
vga_xga:register:0x4AE8  row 6  over  3004-3011 and 3028 show what the default branch does; that a write at 4AE8 lands there needs the switch, which has no 0x4ae8 case (true around: dosbox-x:src/hardware/vga_xga.cpp 2491-3030).
vga_xga:register:0x4AE8  row 7  over  3004-3011 and 3028 show what the default branch does; that a write at 4AE8 lands there needs the switch, which has no 0x4ae8 case (true around: dosbox-x:src/hardware/vga_xga.cpp 2491-3030).
vga_xga:register:0x4AE8  row 8  over  3004-3011 and 3028 show what the default branch does; that a write at 4AE8 lands there needs the switch, which has no 0x4ae8 case (true around: dosbox-x:src/hardware/vga_xga.cpp 2491-3030).
vga_xga:register:0x82E9  row 4  over  3185 and 3196-3198 show the default and the 0xFFFFFFFF return; that a read at 82E9 reaches it needs the switch, which has no 0x82e9 case (true around: dosbox-x:src/hardware/vga_xga.cpp 3124-3198).
```