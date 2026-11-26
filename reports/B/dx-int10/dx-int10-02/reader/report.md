SLICE dx-int10-02 (dictionary int10)

Rows read: 212 (doc rows and dosbox-x notes). Closures read: 105. Of those, 81 are verdicts (`agrees` or `unfollowed`) and 24 are other closures (`build`, `version`, `parent`, plus the `searched` claims of the 0x11 entry).

The 28 entries of my list were all read. The seed folder held none of them, so I started none from a pilot entry.

Counts per verdict, over 317 lines in `reader.tsv`: `ok` 305, `over` 9, `vs` 2, `agrees-no` 1. There are no `wrong`, `party`, `unfollowed-no` or `unreadable`.

Lines that are not `ok`:

- **int10 ibm-pc:call:0x10/0x11/0x10 row 17, 0x11/0x11 row 5, 0x11/0x12 row 4, 0x11/0x14 row 4, 0x11 row 2: `over`.** The sentence says the handler calls `Mouse_AfterNewVideoMode` "after it" (the switch on AL). The quoted lines 312 and 462 do not show that 462 comes after the end of the switch (true around: `int10.cpp:461-462`).
- **0x11/0x21, 0x11/0x22, 0x11/0x23, 0x11/0x24 row Q: `over`.** The sentence says `graphics_chars` "sets the row count from BL". The quoted lines are only 359 or equivalent, 373 and 381, and the row-count setting is not among them (true around: `int10.cpp:374-380`).
- **0x11/0x21 agrees doc row 4: `agrees-no`.** Lines 374-380 map BL 0, 1, 3 and 2 to rows. The `default` at line 379 also sends every other BL to 24 (25 rows). That is more than the row's four values, and there is no `extra` note for it.
- **0x11/0x30 row 16: `vs`.** The note is `extra`, but official lines 3042-3043 speak of the CX and DL outputs, and the Tseng BH above 7 condition (lines 453-456) is a part of that output. It should be a note naming row 9 or 10.
- **0x11/0x30 closure `version` over 3044-3047: `vs`.** Lines 3046-3047 are a BUG note on IBM EGA and other EGA cards about DL, which is the same output as row 10. The emulator models an EGA machine (`IS_EGA_ARCH`, lines 432 and 443). That is a hardware variant, not another product, so only 3044-3045 (UltraVision) fit `version`.

Points I noted as `ok` that someone may want to look at:

- **`build` closures at 236-238 and 245-247:** every 0x11 entry except 0x20-0x24 and 0x30, which also carry them. They hold `USE_TTF` lines of the AH=10h palette cases, outside these calls' path.
- **`build` closure at 325-334:** in 0x11/0x02 and 0x11/0x12, it hides observable behaviour for AL=0x12 under TTF (rows set to 50, `ttf_reset`).
- **Truncated line in the review output:** the text prints line 221 of `int10.cpp` cut short. I read the source and it ends at `reg_al == 0x19`, so the 0x1B `differs` row stands.
- **`searched index` claim of the 0x11 entry:** I checked it in rbil61 (`INTERRUP.A` lines 2755, 2763 and 2838). The three AH=11h sections are BIOS Window Extension, Tandy 2000 and Realtek RTVGA, as the entry says.

Both files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-int10/dx-int10-02/reader`. `times.tsv` holds `1795369688` and `1795369985`. I wrote only those two files there, plus a helper script at `/tmp/rd_add.sh` (outside the folder).