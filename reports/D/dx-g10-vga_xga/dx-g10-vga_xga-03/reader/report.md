SLICE dx-g10-vga_xga-03

rows read: 50
closures read: 22 (agrees dosbox-x; none unfollowed)
verdicts: ok 69, over 2, agrees-no 1

Not ok:

vga_xga:register:0xB2E8	row 3	over	8481-8486 condition the 32-bit form on bit 9 (programmed I/O) and RSF half selection on 32 bpp; the sentence states both unconditionally.

vga_xga:register:0x83D4..0x83D5	row 1	over	5294 names CRT VGA 3D? at 83D0-83Dx; the Trio64V+ and new-MMIO context is not in the line (true around: datasheet:S3-Trio64VPlus.raw.txt 5285-5299).

vga_xga:register:0xE2E8	agrees dosbox-x 2	agrees-no	2818 is only the call: XGA_DrawWait returns without drawing when waitcmd.wait is false (897) and feeds bits 31-16 on dword transfers (962-966), more than the row's bits 15-0.