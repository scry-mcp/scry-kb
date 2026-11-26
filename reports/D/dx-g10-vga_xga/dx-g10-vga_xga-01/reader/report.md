SLICE dx-g10-vga_xga-01 (lane dx-g10-vga_xga, dictionary vga_xga)

Rows read: 84. Closures read: 75. Verdicts: 141 ok, 16 over, 2 agrees-no.

Files written: `reader/reader.tsv` (159 lines) and `reader/times.tsv` (start/end). Every quoted line was verified against `src/hardware/vga_xga.cpp` (lines 2480-2660) and against `S3-Trio64.raw.txt` / `S3-Trio64VPlus.raw.txt` at the cited numbers.

Every line that is not `ok`:

```
vga_xga	vga_xga:register:0x8100..0x8102	1	over	4390 names the ALT address only; "packed" is the column header (true around: datasheet:S3-Trio64.raw.txt:4386-4389)
vga_xga	vga_xga:register:0x8104..0x8106	1	over	4391 names the ALT address only; "packed" is the column header (true around: datasheet:S3-Trio64.raw.txt:4386-4389)
vga_xga	vga_xga:register:0x8108..0x810A	1	over	4392 names the ALT address only; "packed" is the column header (true around: datasheet:S3-Trio64.raw.txt:4386-4389)
vga_xga	vga_xga:register:0x810C..0x810E	1	over	4393 names the ALT address only; "packed" is the column header (true around: datasheet:S3-Trio64.raw.txt:4386-4389)
vga_xga	vga_xga:register:0x8110	1	over	4394 names the ALT address only; "packed" is the column header (true around: datasheet:S3-Trio64.raw.txt:4386-4389)
vga_xga	vga_xga:register:0x8120	1	over	4397 names the ALT address only; "packed" is the column header (true around: datasheet:S3-Trio64.raw.txt:4386-4389)
vga_xga	vga_xga:register:0x8124	1	over	4398 names the ALT address only; "packed" is the column header (true around: datasheet:S3-Trio64.raw.txt:4386-4389)
vga_xga	vga_xga:register:0x8128	1	over	4399 names the ALT address only; "packed" is the column header (true around: datasheet:S3-Trio64.raw.txt:4386-4389)
vga_xga	vga_xga:register:0x812C	1	over	4400 names the ALT address only; "packed" is the column header (true around: datasheet:S3-Trio64.raw.txt:4386-4389)
vga_xga	vga_xga:register:0x8134..0x8136	1	over	4402 names the ALT address only; "packed" is the column header (true around: datasheet:S3-Trio64.raw.txt:4386-4389)
vga_xga	vga_xga:register:0x8138..0x813A	1	over	4403 names the ALT address only; "packed" is the column header (true around: datasheet:S3-Trio64.raw.txt:4386-4389)
vga_xga	vga_xga:register:0x813C..0x813E	1	over	4404 names the ALT address only; "packed" is the column header (true around: datasheet:S3-Trio64.raw.txt:4386-4389)
vga_xga	vga_xga:register:0x8140	1	over	4405 names the ALT address only; "packed" is the column header (true around: datasheet:S3-Trio64.raw.txt:4386-4389)
vga_xga	vga_xga:register:0x8144	1	over	4406 names the ALT address only; "packed" is the column header (true around: datasheet:S3-Trio64.raw.txt:4386-4389)
vga_xga	vga_xga:register:0x8148..0x814A	1	over	4407 names the ALT address only; "packed" is the column header (true around: datasheet:S3-Trio64.raw.txt:4386-4389)
vga_xga	vga_xga:register:0x8190	5	over	9263 says "this field" (the DDA accumulator) only; the general sentence needs 9274 and 9282, which repeat it for SDIF and SFC (true around: datasheet:S3-Trio64VPlus.raw.txt:9274,9282)
vga_xga	vga_xga:register:0x8198	agrees dosbox-x 2	agrees-no	2647 stores val&regmask, but regmask is a variable set to 0x7FF at 2634-2637; the 11 bits are not in the cited line
vga_xga	vga_xga:register:0x8198	agrees dosbox-x 3	agrees-no	2648-2650 shift and sign-extend by regmask, whose 11-bit value is set at 2634-2637; not in the cited lines
```