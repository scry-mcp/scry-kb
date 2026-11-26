SLICE
dx-int10-04 of lane dx-int10 (dictionary `int10`, 22 entries of its list).

WRITTEN
22 entries, all of the list: `0x10/0x51`, `0x10/0x51/0x00`, `0x10/0x51/0x01`, `0x10/0x52`, `0x10/0x52/0x00`, `0x10/0x52/0x01`, `0x10/0x82`, `0x10/0x82/0x00`, `0x10/0x83`, `0x10/0x83/0x00`, `0x10/0x85`, `0x10/0x88`, `0x10/0xDB`, `0x10/0xF0`, `0x10/0xF1`, `0x10/0xF2`, `0x10/0xF3`, `0x10/0xF4`, `0x10/0xF5`, `0x10/0xFA`, `0x10/0xFE`, `0x10/0xFF`. 160 rows: 81 `doc`, 79 `dosbox-x`; 29 `agrees` closures, 20 `unfollowed`, notes 47 `extra`, 22 `place`, 6 `absent`, 4 `differs`. The counts and the command behind each are in `counts.md`; the review is `review-int10.txt`.

NOT WRITTEN
None.

CHECK
`rows check --partial pkg/knowledge_rows/int10.json`: exit 0, `TOTAL entries 104, items 4750, open 0, faults 0`. The 82 entries of earlier slices and of the pilot are byte-identical to the file I received; the only shared edits are the header's `engine` list and `callees.json` (below). The audit (`opt-postwork-auditor`, sonnet) returned 19 findings; each was checked against the cited lines, the substantive ones were fixed (the `ES:BX` claim of 0xFA and 0xFF, the DX and DH range halves of the two 0x51 variants, four citations that did not show their row, the dropped RSIS qualifier), and the check was re-run green.

DOCUMENTS
None found, none added. The 15 entries with a Ralf Brown section quote `rbil61:INTERRUP.A` or `INTERRUP.B`, already in the table. The 7 without one are `source: emulator` with `searched` filled: the four family dispatches (their two variants each have a section, the dispatch itself has none) and `0x85`, `0x88`, `0xDB`, which the list does not carry. No `NEEDS-OCR`.

OLD ENTRY WRONG
`0x10/0x83` and `0x10/0x83/0x00`: the old behaviour says `ES:BX = the virtual text RAM`. The lines show `RealMakeSeg(es, vtram_seg >> 4)` as a statement whose return value is discarded (`include/regs.h:122` returns a `RealPt`), so ES is never written; only BX becomes `vtram_seg << 4`. The entry now marks that half `differs`.
Nothing else of the old entries met a contradicting line: their "mode 74h" condition matches `J3_IsJapanese()` (`int_dosv.cpp:2699`).

QUESTIONS
1. A row whose whole effect is a port write cannot be `agrees`. `IO_Write` is `engine`, and a call counts for an `agrees` only when it `writes`; so the `in` rows of `0xF0`–`0xF5`, whose value lands on a register port, are closed `unfollowed`, which the review prints as "what it does there was not established" about a behaviour I did establish. Either `writes` should cover a port write, or `unfollowed` needs a reading for "the engine carries it".
2. A callee decided `engine` is OPEN unless its bare name is also in the dictionary header's `engine` list (`closure.py:145`). I added six names to `int10.json`'s header for that reason. Should the callee table own that list, so one edit sets both?

CALLEES
Added, none changed: `open` for `INT10_EGA_RIL_ReadRegister`, `INT10_EGA_RIL_WriteRegister`, `INT10_EGA_RIL_ReadRegisterRange`, `INT10_EGA_RIL_WriteRegisterRange`, `INT10_EGA_RIL_ReadRegisterSet`, `INT10_EGA_RIL_WriteRegisterSet`, `INT10_EGA_RIL_GetVersionPt`; `engine` for `EGA_RIL`, `SetVTRAMChar`, `GetKanjiAttr`, `GetGaijiSeg`, `GetTextSeg`, `WriteCharTopView`; `none:accessor` for `GetTrueVideoMode`.