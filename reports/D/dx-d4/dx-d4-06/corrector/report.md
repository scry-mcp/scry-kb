SLICE: dx-d4-06, lane dx-d4, dictionary `ports` (30 entries, ports 02C0h-0331h), corrected in place at `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d4/pkg/knowledge_rows/ports.json`.

FIXED: 8 (6 `over`, 2 `vs`). Detail per line in `corrector/corrections.tsv`.

- `0x2E0..0x2E8` row 2 and `0x2F0..0x2F8` row 2: quote widened to the line that names the UniRAM card (PORTS.B 1606-1607 and 1648-1649), so "The card's base address" has its line.
- `0x300..0x31F` row 2: added ne2000.cpp 1676, `base_address=(uint32_t)base`, the link from the `nicbase` the sentence names to the base the handlers are installed at.
- `0x30C..0x30F` R: the sentence now speaks of the read of 020Eh that doc row 3 is about, instead of a read of 030Ch-030Fh; the cited fallback lines are unchanged.
- `0x320..0x323` row 1: dropped "the fixed disk's" (line 421 is another entry's region); the sentence now states only the SeeAlso to 01F0h-01F7h.
- `0x320..0x323` row 4: added PORTS.B 2139, the "read controller hardware status" line that places the read at 0321h.
- `0x320..0x323` S: `extra` changed to `absent` on row 2, citing the one whole empty body 62-66; new note T is `absent` on row 3 for the 0322h-0323h writes. The entry gained the iohandler.cpp 62-66 region that an `absent` note must cite inside.
- `0x330..0x331` row 4: quote widened to 2180-2188, which carries "Bitfields for MPU-401 status register:", and the layout closure 2179-2180 removed because row 4 now claims 2180.

KEPT: 0.

CHECK: `ports` — `rows check --partial` rc=0 (TOTAL entries 180, items 3671, open 0, faults 0). `rows review` rc=0; `review-ports.txt` regenerated in the slice folder.

ALSO CHANGED: none. The sweep over the slice's other `agrees`, `unfollowed` and negations found no further occurrence: the only `agrees` (0x330..0x331 row 4) was judged ok; there is no `unfollowed` or `nothing` closure; the "With no device at these ports" and "stores nothing" notes in the other entries rest on doc rows that do not speak of a read or write effect, so `extra` still holds there.

QUESTIONS: the reader's closing note lists seven slice entries (`0x2E8`, `0x2EA`, `0x2EB`, `0x2EC`, `0x300`, `0x32B`, `0x32C`) that sit in `ports.json` but in no `reader-entries.tsv`, so no reader judged them. I left them as written; should they be handed to a reader before the lane seals this group?

Files left in `corrector/`: `corrections.tsv`, `changes.diff`, `check-after-corrector.txt`, `edit_ports.py`, `review-stderr.txt` (empty). No scratch directory left.