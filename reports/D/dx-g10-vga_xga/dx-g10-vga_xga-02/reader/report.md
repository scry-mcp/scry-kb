SLICE dx-g10-vga_xga-02

rows read: 132
closures read: 49 (40 `agrees`, 9 `unfollowed`)

verdict counts: ok 178, over 2, wrong 1 (0 agrees-no, 0 unfollowed-no, 0 vs, 0 party, 0 unreadable)

Lines that are not `ok`:

```
vga_xga	vga_xga:register:0x8118	1	over	5249 "CMD 9AE8 8118" gives the two numbers but not which column is I/O and which packed; that is in Table 15-1's header (true around: S3-Trio64VPlus.raw.txt:5243-5245)
vga_xga	vga_xga:register:0x8118	17	wrong	1263 sets cmd bit 3 from bit 11, so cmd is 8..15 and the switch falls to default "Unhandled draw command"; polygon fill is case 3 at 1336, reached by bits 15-13=011 with bit 11 clear, and only when s3Card == S3_Trio64
vga_xga	vga_xga:register:0x8148..0x814A	2	over	the quoted 8539 gives the height for rectangles and transfers but not "minor axis pixel count"; that name is the register heading (true around: S3-Trio64.raw.txt:8536-8537)
```

Files written: `reader/reader.tsv`, `reader/times.tsv`. Nothing else edited.