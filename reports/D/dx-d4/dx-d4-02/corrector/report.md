All work is done and verified. Final report:

**SLICE** — `dx-d4-02`, dictionaries: `ports` (folder `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d4/pkg/knowledge_rows`). 30 entries in `entries.tsv`, 17 read by the reader, 46 non-`ok` lines.

**FIXED** — 46, every non-`ok` line of `reader.tsv`; 0 left. Record: `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d4/dx-d4-02/corrector/corrections.tsv`.
- 17 read notes (`R`/`Q`/`U`/`S` of 0x90..0x9F): sentence narrowed to "When no device answers", and the quote now adds `iohandler.cpp` 183-184 and 239 (the handler pick and the call made only when nothing matched).
- 12 `absent` write notes: sentence narrowed the same way; the quote stays the one whole empty `IO_WriteBlocked` body (62-66), because an `absent` note may cite exactly one whole body.
- 7 `extra` write notes: sentence narrowed; quote adds 245-246 and 298.
- 0x85..0x86 `S`: `absent` → `extra`, since `0085 ?W ???` leaves the write effect open and no behaviour can fail.
- 0x90..0x9F `S`: range corrected to 0093h-009Fh (0093h was uncovered, "other than 0092h" was outside its range).
- Four title rows: quote widened to the roles the sentence names (8427-8428, 9109-9111, 9510-9511, 9396-9403).
- 0xA0..0xAF row 5 now keeps 8395's "except for OCW1"; row 6 names bits 6/5 as IRQ14/IRQ13 and only 7, 3, 2 as reserved.
- 0xC0..0xDF `P`/`X`/`Y`: quotes add `dma.cpp` 746-747 and 758-759 (loop bound, even-port install) and the routing at `iohandler.cpp` 239/298.
- 0xC0..0xDF `agrees dosbox-x 4`: added note `Z` (`extra`, `dma.cpp` 388-397) — the read also clears each channel's terminal count at line 394.

**KEPT** — 0. The reader was right on every line; no verdict was wrong.

**CHECK** — `ports` `--partial`: rc=0 (TOTAL entries 60, items 1218, open 0, faults 0). The same dictionary whole: rc=0, same totals.

**ALSO CHANGED** — 24 rows no reader refuted, the same slip repeated:
- 20 fallback notes in the nine entries the reader did not sample (0x72, 0x73, 0x75, 0x78, 0x7E, 0x7F, 0xB2, 0xB3, 0xE1, 0xE2 `R`/`S`): narrowed and given the dispatch lines as above, so the slice keeps one wording.
- 0x78 row 1: quote widened to 7786-7789, where "HP-HIL" is.
- 0x80 `R`: quote widened to `dma.cpp` 55 and 208-210, where "the default" and "last written" are.
- 0xA0 `P`: quote widened to `pic.cpp` 1093-1098, where the slave PIC's priority over the XT NMI mask is.
- 0xC0 `R`: added `iohandler.cpp` 239, the routing that makes the PCjr's 0xFF.

**QUESTIONS** — one, about the check's rule, not a wrong result: an `absent` note must cite exactly one whole body, so it cannot also cite the dispatch (iohandler.cpp 239/298) that the reader named as the true-around for "nothing answers a port". The resolution here, as in dx-d4-01, is a conditional sentence ("when no device answers"), which keeps the note true but no longer asserts the port is unanswered. Is that the intended answer, or should an `absent` note be allowed to cite the routing beside the empty body so the port can be named unconditionally?