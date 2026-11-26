SLICE: dx-d3-01, lane dx-d3, dictionary `bda` (kind `memory`), entries 0040:0000..004E, emulator dosbox-x. The dictionary is at `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d3/pkg/knowledge_rows/bda.json`; `review-bda.txt`, `counts.md` and `times.tsv` are in the slice folder.

WRITTEN: 30 entries, `ibm-pc:memory:0040:0000`, `0002`, `0004`, `0006`, `0008`, `000A`, `000C`, `000E`, `0010`, `0012`, `0013`, `0015`, `0016`, `0017`, `0018`, `0019`, `001A`, `001C`, `001E`, `003E`, `003F`, `0040`, `0041`, `0042`, `0043`, `0044`, `0049`, `004A`, `004C`, `004E`.

NOT WRITTEN: none.

CHECK: `rows check bda.json --partial` exit code 0 (TOTAL entries 30, items 364, open 0, faults 0). The read-only audit returned two findings, both verified against the sources and fixed before this run: the installed-hardware bit-2 row overclaimed "reserved otherwise" (the PC and "some XT clones" were mis-swept), and the parallel-port `agrees` cited the setter case for a row about the POST routine filling fields in turn (a doc row stating what the case does now carries that verdict).

DOCUMENTS: none found, added or NEEDS-OCR. The official source is Ralf Brown's list (`rbil61:MEMORY.LST`); no maker datasheet applies to these cells, and none was searched for.

OLD ENTRY WRONG: no old dictionary was supplied for these keys (the fifth column of `entries.tsv` is empty), so there was nothing to contradict.

QUESTIONS: none blocking. One rule observation: the `memory` subject grammar (`is`, `place`, `bits`) has no verbal subject, so every BDA behaviour is written `is` and owes no verdict, and an entry can pass with no emulator evidence at all; here the verdicts exist only where a small case region honestly shows the row. If the coordinator wants a verdict owed on a memory entry's stated behaviour, the subject set needs a verb.

CALLEES: none added or changed. `mem_writeb`, `mem_writew`, `mem_writed`, `real_write*` and `phys_write*` were already `writes` in the shared table when the check first ran; the three `agrees` verdicts rest on them.