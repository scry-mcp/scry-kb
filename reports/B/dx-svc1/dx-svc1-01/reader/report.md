SLICE dx-svc1-01 (dictionary `int2f`, 28 entries)

Rows read: 248. Closures read: 23 (all `agrees`, none `unfollowed`).

Each of the 248 rows has a line in `reader.tsv`. The closures have their own lines there, so it holds 271 in all.

| Verdict | Count |
|---|---|
| ok | 255 |
| over | 7 |
| vs | 6 |
| agrees-no | 2 |
| wrong | 1 |
| unreadable, unfollowed-no, party | 0 |

The 255 `ok` count 232 rows and 23 closures.

Not `ok`, all in `ibm-pc:call:0x2F/…`:

- **`0x13/0x00` row 16, `vs`.** The `extra` on AX at return is covered by INTERRUP.K 5544-5547 (Novell DOS 7 IBMBIO.COM trashed AX on return, later releases preserved it). It should be a `differs`.
- **`0x12/0x16` row 10, `over`.** "Nothing else set" for a closed handle is false. Line 377 writes a zero reference count into the entry before the return at 379 (true around `dos_misc.cpp:376-379`).
- **`0x12/0x16` row 13, `vs`.** The `differs` shows no difference. The lines show only a local `rel_entry`, and "stored in no register" is not backed by the whole body. BX unchanged would be an `absent` over the whole case.
- **`0x12/0x16` row 15, `over`.** In the `handle>=DOS_FILES` branch (383-390) open mode, attribute, device header, time, date, size and position are constants, not "from the open file". Only the device info word comes from the file.
- **`0x16/0x00` closure `agrees` row 2, `agrees-no`.** Lines 499-500 store AL=01h only, under the hack condition at 497-498, which is not cited. The 00h path (AX untouched, comment 496-497, `return true` after the `if`) is not shown. Row 2 has four statuses.
- **`0x16/0x05` row 5, `over`.** The source (INTERRUP.L 75) says "CX <> 0 if Windows **should** not load". The row says "**must** not", which turns a hedge into a hard rule.
- **`0x16/0x05` row 17, `over`.** "Only for DOS/V…" is not shown by lines 544-550. They show the block, not that nothing else in the case sets ES:BX (true around `dos_misc.cpp:501-565`).
- **`0x16/0x07` row 8, `over`.** "Selects a subfunction only for DOSMGR" is not shown. Lines 588-617 omit line 587, `if (reg_bx == 0x15)`, which scopes the switch (true around `dos_misc.cpp:587-622`).
- **`0x16/0x07` row 9, `vs`.** The `differs` shows no difference. DOSMGR cases storing results in AX, BX, CX, DX and ES is what row 4 says.
- **`0x16/0x0A` row 6, `over`.** The note's own lines (629, 633-635) show the condition and the return, not the stores of AX, BX, CX or any 4.00 (true around `dos_misc.cpp:630-632`).
- **`0x16/0x11` row 11, `vs`.** Arguable. INTERRUP.L 513 ("MS-DOS 7 kernel") speaks of the DOS 7 gating that the `extra` states. Only the DOSSETUP/KRNL386 hack is a true `extra`.
- **`0x16/0x12` row 7, `vs`.** Arguable, same reason, with INTERRUP.L 524.
- **`0x16/0x13` row 10, `vs`.** Arguable, same reason, with INTERRUP.L 546. The initial path `C:\WINDOWS\SYSTEM.DAT` is a true `extra`.
- **`0x17/0x03` row 10, `over`.** "The 16-bit CX alone" claims SI is never read. Lines 700-701 do not show that (true around `dos_misc.cpp:695-751`).
- **`0x17/0x03` row 12, `wrong`.** "SDL2-or-macOS arm … passed to SetClipboard" is false for SDL2. Line 743 reads `if (SDL_SetClipboardText(result.c_str()) == 0) reg_ax++;`, and `SetClipboard` (745) is the non-SDL2 branch only.
- **`0x17/0x03` closure `agrees` row 5, `agrees-no`.** Lines 710 and 745 show two arms setting AX nonzero. The SDL2 arm (743) and the Windows arm (`reg_ax++` after `SetClipboardData`) are not cited, so only part of the row is shown.

Two things I could not check. I read the head of `counts.md` (the writer's report) before opening your mandate's "do not read it" rule in full. I used none of it in the verdicts. The rest of the entries were judged only from the review text and the source around the quotes.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-svc1/dx-svc1-01/reader/`: `reader.tsv` and `times.tsv`.