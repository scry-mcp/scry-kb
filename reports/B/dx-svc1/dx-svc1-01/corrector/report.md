SLICE: dx-svc1-01 (dictionary `int2f`, 28 entries)

FIXED: 16 of 16 reader lines. None was kept: the reader was right on every one.
- `0x13/0x00` row 16: the Novell DOS 7 AX bug (INTERRUP.K 5544-5547) is now a doc row (17), and row 16 is a `differs` naming it.
- `0x12/0x16` rows 10, 13, 15:
  - Row 10 no longer says "nothing else set". It now says CF is cleared for BX 16 and above and for a closed handle.
  - Row 13 states only what lines 347, 359 and 371 show.
  - Row 15 is split by branch into rows 15, 17 and 18.
- `0x16/0x00` closure `agrees` on row 2:
  - Row 2 is narrowed to the 00h and 01h statuses.
  - 80h and FFh are a new doc row 10, with a `differs` row 11 over the whole case.
  - The `agrees` cites 496-500 and 498-499.
- `0x16/0x05` rows 5 and 17: row 5 says "should not load", as the source does; the "Only" claim is dropped from row 17.
- `0x16/0x07` rows 8 and 9: row 8 now cites line 587 (the BX==0x15 condition); row 9 became closures `agrees` on row 4.
- `0x16/0x0A` row 6: the quote now covers 629-635, with the stores.
- `0x16/0x11` row 11, `0x16/0x12` row 7, `0x16/0x13` row 10: the "answered only from DOS 7" gate is now a `differs` on the doc row for AX. This follows the pattern the reader accepted in `0x16/0x14` row 5. The `agrees` on the AX store moved into that `differs`. `0x16/0x11` row 11 keeps only the DOSSETUP/KRNL386 hack, and `0x16/0x13` row 10 only the initial path.
- `0x17/0x03` rows 10 and 12 and the closure `agrees` on row 5:
  - Row 10 now says each arm takes the byte count from CX, without claiming SI is never read.
  - Row 12 now says SDL2 calls `SDL_SetClipboardText` and other builds call `SetClipboard`.
  - The `agrees` cites 710 and the place 742-746.

KEPT: 0

CHECK:
- `int2f`: exit 0 from `rows check --partial` (848 items, 0 open, 0 faults), run by me on the final file.
- The rows tool was at commit 652442b. It briefly had a newer `state` check, which fell back by itself while I worked. If that returns, `0x17/0x04` and `0x17/0x05` will fail again on the same-named locals `head`, `extra` and `last`, which are separate variables in each case.

ALSO CHANGED (rows no reader refuted):
- `0x16/0x05` row 18: dropped "otherwise left as the caller passed it". It is the same negation over a partial body that the reader flagged in row 17. It now says only that this block stores nothing in DS:SI.
- `0x17/0x01`: the `agrees` on row 2 cited only the non-Windows arm (677). It now cites the place 670-678, so both arms show.

QUESTIONS:
1. The 12-line cap on quotes also applies to an `absent` note. The only whole bodies that could show "BX is never stored" (`0x12/0x16`, 120 lines) or "SI is never read" (`0x17/0x03`, 57 lines) are over the cap. I dropped both negations, so rows 13 and 10 say less than the reader asked for. If you want them, the cap must allow a whole case for `absent`.
2. For `#if` arms, `rows` lists items only in the arm it compiles, so the Windows arm of `0x17/0x03` (line 728) cannot be cited in the `agrees` on row 5. It stays shown for SDL2 and macOS only. The Windows arms in `0x17/0x05` row 4 (line 817) are in the same position, and the reader did not flag them.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-svc1/dx-svc1-01/`: `corrector/corrections.tsv` and a regenerated `review-int2f.txt`. The edited dictionary is `pkg/knowledge_rows/int2f.json` in the lane's folder. Backups of the originals and my edit scripts are in `corrector/`.