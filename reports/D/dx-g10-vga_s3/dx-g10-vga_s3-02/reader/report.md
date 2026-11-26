SLICE dx-g10-vga_s3-02 (lane dx-g10-vga_s3, dictionary vga_s3)

Rows read: 158 (130 doc rows, 28 dosbox-x notes)
Closures read: 77 (all `agrees`; one of them agrees by doing nothing)

Verdicts: ok 229, over 5, vs 1 (235 total). Written to `reader/reader.tsv`; `reader/times.tsv` holds start/end.

Every line that is not `ok`:

- `vga_s3:register:0x50` 102 **vs** — class `extra` is wrong: row 5 (datasheet 4145-4149) speaks of bits 7-6 selecting the screen width and the mapping departs there (01H gives 1152 where row 5 gives 640; 81H gives 1600 where 800); it is a `differs` on row 5. The values it states rest on vga.h 95-101.
- `vga_s3:register:0x51` 5 **over** — datasheet 4165 is quoted, but "bits 5-4" and "If the value of these bits is not zero" are in 4163-4164 (true around: datasheet 4163-4165).
- `vga_s3:register:0x69` 3 **over** — quote 7874-7876 starts at "programmed in this field"; the "non-zero value" condition is line 7873 (true around: datasheet 7873-7876).
- `vga_s3:register:0x6A` 3 **over** — quote 7888-7893 starts at "programmed in this field"; the "non-zero value" condition is line 7887 (true around: datasheet 7887-7893).
- `vga_s3:register:0x12` 102 **over** — lines 820-826 show the clock-chip writes but not "when a VGA mode asks for a frequency" (true around: vga_s3.cpp 702,795; vga.cpp 392-395; int10_modes.cpp 2052).
- `vga_s3:register:0x13` 102 **over** — line 823 alone shows the M write; the setter and the mode trigger are outside it (true around: vga_s3.cpp 795,702; vga.cpp 392-395; int10_modes.cpp 2052).

Every quoted line (1,357 quoted lines across 412 quote blocks) was checked against its source at the pin and matches.