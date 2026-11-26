SLICE dx-g10-vga_xga-07

Rows read: 63 (across 14 entries of vga_xga)
Closures read: 42 (three `structure` closures per entry)

Verdict counts: ok 79, over 22, wrong 3, vs 1

Every line that is not `ok`:

```
vga_xga:register:0x86E9  row 4  over   the cites show default and return 0xffffffff under 32 bits with len 4; the truncation to 0FFH for a byte access is not in them (true around: src/hardware/iohandler.cpp:533).
vga_xga:register:0x86E9  row 5  over   3022-3028 show the non-ViRGE log; 3018 only calls S3D_Write, whose refusal for this port is not shown (true around: src/hardware/vga_s3d.cpp:919-921).
vga_xga:register:0x8EE9  row 1  wrong  8122 says "Bits 15-14 Reserved" and 8121 "Bits 13-0 LINE PARAMETER DIAGONAL STEP CONSTANT"; the parenthetical assigns the constant to bits 15-14.
vga_xga:register:0x8EE9  row 2  wrong  the cited 8118/8122 both say reserved; the diagonal step constant is bits 13-0 at 8121, not 15-14.
vga_xga:register:0x8EE9  row 3  wrong  the cited 8118/8122 both say reserved; the diagonal step constant is bits 13-0 at 8121, not 15-14.
vga_xga:register:0x8EE9  row 4  over   the cites show default and return 0xffffffff; the truncation to 0FFH for a byte access is not in them (true around: src/hardware/iohandler.cpp:533).
vga_xga:register:0x8EE9  row 5  over   3022-3028 show the non-ViRGE log; 3018 only calls S3D_Write, whose refusal for this port is not shown (true around: src/hardware/vga_s3d.cpp:919-921).
vga_xga:register:0x92E9  row 4  over   the cites show default and return 0xffffffff; the truncation to 0FFH for a byte access is not in them (true around: src/hardware/iohandler.cpp:533).
vga_xga:register:0x92E9  row 5  over   3022-3028 show the non-ViRGE log; 3018 only calls S3D_Write, whose refusal for this port is not shown (true around: src/hardware/vga_s3d.cpp:919-921).
vga_xga:register:0x96E9  row 4  over   the cites show default and return 0xffffffff; the truncation to 0FFH for a byte access is not in them (true around: src/hardware/iohandler.cpp:533).
vga_xga:register:0x96E9  row 5  over   3022-3028 show the non-ViRGE log; 3018 only calls S3D_Write, whose refusal for this port is not shown (true around: src/hardware/vga_s3d.cpp:919-921).
vga_xga:register:0x9EE8  row 2  over   8855-8873 give the low-byte field layout only; no cited line calls that byte the first vector (true around: datasheet:S3-Trio64VPlus.raw.txt:8875, which calls bits 15-8 the second).
vga_xga:register:0x9EE8  row 3  over   3022-3028 show the non-ViRGE log; 3018 only calls S3D_Write, whose refusal for this port is not shown (true around: src/hardware/vga_s3d.cpp:919-921).
vga_xga:register:0x9EE9  row 3  over   3022-3028 show the non-ViRGE log; 3018 only calls S3D_Write, whose refusal for this port is not shown (true around: src/hardware/vga_s3d.cpp:919-921).
vga_xga:register:0xA6E9  row 4  over   the cites show default and return 0xffffffff; the truncation to 0FFH for a byte access is not in them (true around: src/hardware/iohandler.cpp:533).
vga_xga:register:0xA6E9  row 5  over   3022-3028 show the non-ViRGE log; 3018 only calls S3D_Write, whose refusal for this port is not shown (true around: src/hardware/vga_s3d.cpp:919-921).
vga_xga:register:0xAAE9  row 4  over   the cites show default and return 0xffffffff; the truncation to 0FFH for a byte access is not in them (true around: src/hardware/iohandler.cpp:533).
vga_xga:register:0xAAE9  row 5  over   3022-3028 show the non-ViRGE log; 3018 only calls S3D_Write, whose refusal for this port is not shown (true around: src/hardware/vga_s3d.cpp:919-921).
vga_xga:register:0xAEE9  row 4  over   the cites show default and return 0xffffffff; the truncation to 0FFH for a byte access is not in them (true around: src/hardware/iohandler.cpp:533).
vga_xga:register:0xAEE9  row 5  over   3022-3028 show the non-ViRGE log; 3018 only calls S3D_Write, whose refusal for this port is not shown (true around: src/hardware/vga_s3d.cpp:919-921).
vga_xga:register:0xB2E9  row 4  over   the cites show default and return 0xffffffff; the truncation to 0FFH for a byte access is not in them (true around: src/hardware/iohandler.cpp:533).
vga_xga:register:0xB2E9  row 5  over   3022-3028 show the non-ViRGE log; 3018 only calls S3D_Write, whose refusal for this port is not shown (true around: src/hardware/vga_s3d.cpp:919-921).
vga_xga:register:0xBEE9  row 5  over   3022-3028 show the non-ViRGE log; 3018 only calls S3D_Write, whose refusal for this port is not shown (true around: src/hardware/vga_s3d.cpp:919-921).
vga_xga:register:0xBEE9  row 6  over   the cites show default and return 0xffffffff; the truncation to 0FFH for a byte access is not in them (true around: src/hardware/iohandler.cpp:533).
vga_xga:register:0xBAE9  row 4  over   3022-3028 show the non-ViRGE log; 3018 only calls S3D_Write, whose refusal for this port is not shown (true around: src/hardware/vga_s3d.cpp:919-921).
vga_xga:register:0xBAE9  row 5  vs     9009 and 8538 speak of the reserved bits' read, so a fixed 0FFH is a differs on row 2, not an extra.
```