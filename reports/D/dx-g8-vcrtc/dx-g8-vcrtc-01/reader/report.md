SLICE dx-g8-vcrtc-01 (dictionary `vcrtc`, 27 entries, DOSBox-X against the IBM Video Subsystems capture).

Rows read: 112. Closures read: 26 `agrees` (there is no `unfollowed`; the `closed ... as key/structure/parent` lines carry no row number and no verdict form in the schema, so they were not judged).

Verdicts: 125 ok, 7 over, 5 vs, 1 agrees-no.

Every line that is not `ok`:

```
vcrtc:register:0x3D4  agrees dosbox-x 5  agrees-no  vga_crtc.cpp 65 stores all eight bits and line 88 switches on crtc(index) unmasked, so bits 7-5 also pick the register; the row's "bits 4-0" is not shown
vcrtc:register:0x19   4   vs        vga_crtc.cpp 485-490 do that, but row 2 is a write row and no doc row speaks of reading an unlisted index; wrong row and class for a read
vcrtc:register:0x00   2   over      3111-3112 compare the register value with "the horizontal width of the character"; "the horizontal character count" is in no line of 3110-3114
vcrtc:register:0x03   2   over      (true around: datasheet:IBM-VideoSubsystems-42G2193.raw.txt 3161-3171) 3150-3160 give the skew as one character clock; the zero-to-three range is the figure at 3161-3171
vcrtc:register:0x06   3   over      (true around: datasheet:IBM-VideoSubsystems-42G2193.raw.txt 3233) "the low eight bits" is line 3233, outside the cited 3234-3236
vcrtc:register:0x07   3   vs        official line 3414-3417 (entry 0x11 row 1) already says the line compare bit in the Overflow register is not protected; differs naming that row, not extra
vcrtc:register:0x09   5   vs        row 2 (3316-3317) already says bit 6 is bit 9 of the Line Compare register, so the first clause is the document's; not extra
vcrtc:register:0x0A   4   vs        row 1 (3336-3337) already says bit 5 set disables the cursor; the clear-enables half is the document's, not extra
vcrtc:register:0x11   6   over      (true around: datasheet:IBM-VideoSubsystems-42G2193.raw.txt 3425-3435) the interrupt fields named are bits 5 and 4, at 3425-3435, outside the cited 3414-3424 and 3436-3444
vcrtc:register:0x11   7   vs        rows 1 (3414-3417) and 4 (3431-3435) already state the bit-7 lock and the bit-4 clear; a differs naming them, not extra
vcrtc:register:0x12   3   over      (true around: datasheet:IBM-VideoSubsystems-42G2193.raw.txt 3453-3454) "minus 1" is line 3454, outside the cited 3450-3452
vcrtc:register:0x17   2   over      (true around: datasheet:IBM-VideoSubsystems-42G2193.raw.txt 3547-3549) the cited 3537-3546 give word mode on clear only; the byte mode when set is 3547-3549
vcrtc:register:0x17   4   over      (true around: datasheet:IBM-VideoSubsystems-42G2193.raw.txt 3601-3605) bit 3 is CB2 at 3596-3600, cited; the bit-2 clause is HRS at 3601-3605, uncited
```

Written to `reader/reader.tsv` and `reader/times.tsv`. Every quoted line was read at its pin (capture `IBM-VideoSubsystems-42G2193.raw.txt` lines 3040-3650, `src/hardware/vga_crtc.cpp` lines 60-420), not taken from the candidates file. No other file was touched.