**SLICE**
dx-d3-02, lane dx-d3, dictionary `bda` (kind `memory`, the BIOS data area at segment 0040h), entries 0040:0050 through 0040:0087.

**WRITTEN**
30 of 30: `0040:0050`, `0040:0060`, `0040:0062`, `0040:0063`, `0040:0065`, `0040:0066`, `0040:0067`, `0040:0069`, `0040:006B`, `0040:006C`, `0040:0070`, `0040:0071`, `0040:0072`, `0040:0074`, `0040:0075`, `0040:0076`, `0040:0077`, `0040:0078`, `0040:0079`, `0040:007A`, `0040:007B`, `0040:007C`, `0040:007D`, `0040:007E`, `0040:007F`, `0040:0080`, `0040:0082`, `0040:0084`, `0040:0085`, `0040:0087`. Merged into `pkg/knowledge_rows/bda.json` (60 entries now). No key needed a merged/ranged entry, so no `merged.tsv`.

**NOT WRITTEN**
None.

**CHECK**
`bda`: `rows check --partial …/bda.json` exit code **0** — "TOTAL entries 60, items 671, open 0, faults 0". I also ran `rows quote --stamp` (91 quotes stamped) and `rows review` into `review-bda.txt`.

**DOCUMENTS**
None found, added or missing. Every entry's official document is Ralf Brown's Interrupt List, `MEMORY.LST`, already in the pinned source set `rbil61`. No datasheet applies to BDA cells; no NEEDS-OCR.

**OLD ENTRY WRONG**
Nothing to compare: `entries.tsv` carries no old-dictionary path (fifth column empty).

**QUESTIONS**
None. One judgement worth recording: RBIL line 852 between 0040:0085h and 0040:0087h is the literal text `!!!`, I could not determine what it marks, and I closed it `layout` as a fragment. The alternative reasons (`key`, `see-also`, `version`) fit it less; if the lane prefers another closure, that line is the one.

**CALLEES**
None added, changed, or needed. The only emulator code quoted beyond `include/bios.h` is `src/ints/bios.cpp` lines 7698-7700 and 7719 (the default IRQ handler's store at 0x46B), cited inside a `place` note, not through a callee.

Audit: one read-only pass over my 30 entries returned six findings. Three I verified and fixed (006B row 2 dropped the source's "on AT and later"; 0074 row 5 had dropped "number of"; 006B's place note asserted the in-service register without showing it, now quoting the handler's opening lines). Two I verified and reworded or refuted: 0074 row 4 now says "on PS/2 or extended BIOS only", and 0067 row 3's "after a specific 286 reset" is verbatim in the full `bios.h:92` comment, which the audit read truncated. The sixth, the `!!!` closure, stands as described above.