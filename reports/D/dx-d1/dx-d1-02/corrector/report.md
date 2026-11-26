SLICE: dx-d1-02, dictionary `memory`, kind `memory`, scope `ibm-pc`, emulator dosbox-x. Slice folder: `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d1/dx-d1-02`; corrector folder holds `corrections.tsv`, and `review-memory.txt` was regenerated from the corrected dictionary.

FIXED: 1
- `ibm-pc:memory:0xB0000..0xB7FFF` row 2 (`over`). The reader was right: the sentence named a "Hercules card" while its only quote (`rbil61:MEMORY.LST` 2412-2413) says "HGC GRAPHICS BUFFER (PAGE 0)" and "Size: 32768 BYTEs". The quote was widened, not the sentence weakened: region and quote `rbil61:GLOSSARY.LST` 443-444 added ("HGC" / "(Hercules Graphics Card) A monochrome video adapter capable"), so "Hercules" now rests on the lines; the buffer, page 0 and 32768 bytes stay on 2412-2413.

KEPT: 0

CHECK
- `memory`, `rows check --partial`: rc=0 (8 entries, 56 items, 0 open, 0 faults)
- `memory`, `rows check` without `--partial`: rc=0

ALSO CHANGED: none. Re-read all 24 rows of the slice against their quoted lines for the reader's slip (a sentence saying more than its lines, or a negation): no other row overstates its quote, and the slice has no `agrees`, `unfollowed` or negation closures. No callee decision was touched.

QUESTIONS: none.