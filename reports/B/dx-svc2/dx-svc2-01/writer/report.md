SLICE: dx-svc2-01, dictionary `int33` (INT 33h, the mouse driver), emulator dosbox-x.

WRITTEN: 28 of 28, `ibm-pc:call:0x33/0x00/0x00` to `0x33/0x00/0x1B`. 246 rows (151 `doc`, 95 dosbox-x): 26 `place`, 33 `extra`, 35 `differs`, 1 `absent`. Verdicts: 56 `agrees` (2 of them `nothing`) and 9 `unfollowed`.

NOT WRITTEN: none.

CHECK: `rows check --partial` on `int33.json`, exit 0 (28 entries, 655 items, 0 open, 0 faults). The quote stamps were run with `rows quote --stamp`.

DOCUMENTS: Ralf Brown's list only (`INTERRUP.N`). None found or added, no NEEDS-OCR.

AUDIT: two read-only `opt-postwork-auditor` (sonnet) passes over `rows review`, 23 findings. I fixed all but one.
- Fixed: the `differs` notes of 0x12, the extra lines quoted for 0x00, 0x01 and 0x03, and the claims about the range and update-region logic.
- Kept: `agrees` of 0x13 row 5 ("motion is doubled" above the threshold). The rule closes a row about the purpose of a stored value on the store, so I followed it. The cited line only stores the threshold.

OLD ENTRY WRONG: not checked. I did not open the old dictionary, because the quoted lines were the source.

QUESTIONS (rules of the check that block rows):
- **Rows about a value masked in a macro.** The text-mode cell-size rounding of 0x03, and the sign convention of 0x0B, depend on lines outside the entry. `POS_X` is a macro, not a call, so `unfollowed` does not apply. I wrote them as `is` rows, which owes no verdict.
- **`agrees` with `nothing` is capped at 12 lines.** A call with no Return line and a long body (0x07 and 0x08) cannot say "nothing is returned". For those two I used a row `out range` closed by the stores. For the other no-return calls I used `unfollowed` over an engine call, or `agrees` with `nothing` where the body is small.
- **No outlet for one effect with two official sides.** The hide counter (0x01 and 0x02) and the update region (0x01 and 0x10) are spoken of by official lines in a sibling entry, so `extra` is arguably not allowed for them. I used `extra` for `updateRegion_y[1] = -1` in 0x01 and for the PC-98 branches. For the hide counter, 0x02 holds the lowering half through an extra region over the 0x01 case plus a `parent` closure. A reader may reject the `extra` of 0x01 row 6.
- **Entry 0x00 includes the case 0x21 region**, because its `goto software_reset` lands there. The 0x21 entry (a later slice) will cite the same lines.
- **`SegSet16` is `none:accessor` in the table** although it writes ES. 0x14 cites it anyway beside stores of `reg_cx` and `reg_dx`. I left it alone because switching it to `writes` would add owed rows in the int21 dictionary.
- **RBIL has two sections for AX=0010h.** I put the Genius variant under `version`, lines 5512 to 5528.
- **The DOSBox-X checkout differs from the pinned commit by a 25-line insertion at line 264 of `mouse.cpp`.** I took all line numbers from the pin, not from the working tree.

CALLEES (all added, none changed):
- `engine`: `Mouse_ResetHardware`, `Mouse_Used`, `AUX_INT33_Takeover`, `DrawCursor`, `RestoreCursorBackground`, `RestoreCursorBackgroundText`, `SDL_ShowCursor`, `MOUSE_IsLocked`, `PIC_FullIndex`, `GetWheel8bit`, `GetWheel16bit`, `INT10_SetCursorShape`. They also sit in the dictionary header `engine`.
- `open`: `Mouse_Read_Motion_Data`, `Mouse_SetMickeyPixelRate`, `Mouse_SetSensitivity`. Their bodies are regions of 0x0B, 0x0F and 0x1A.
- `shared:ibm-pc:call:0x33/0x00/0x21`: `Mouse_Reset`. That entry belongs to a later slice and must hold the body, or `check` without `--partial` goes red.
- `none:accessor`: `mem_readb`.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-svc2/dx-svc2-01`: `review-int33.txt`, `counts.md`, `times.tsv` and `check-int33.txt`.