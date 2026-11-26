SLICE: dx-g10-innova-01 (innova, 13 entries; 92 reader lines: 88 `ok`, 4 not `ok`)

FIXED: 4
- `innova:register:0x04` row 6 (`over`): the sentence's "accumulator and shift register" appear nowhere in MOS6581.raw.txt:351-359. Rewritten to the manual's own words: "The register stores bit 3 as TEST; a write with the bit set resets oscillator 1 at zero and resets the noise output."
- `innova:register:0x04` agrees dosbox-x on row 6 (`agrees-no`): the closure now cites wave.cpp:97-108 (which holds `reg8 test_next = control & 0x08;`), 109-118 and 121, so the bit identity is shown. My first attempt cited wave.h:138-141 and wave.h:290; `rows check --partial` refused both (faults 5: closures over lines closing no listed item).
- `innova:register:0x07..0x0D` row 1 (`over`): quote widened 474-475 to 474-480, which carries the SYNC/RING MOD names; digest restamped by the tool.
- `innova:register:0x0E..0x14` row 1 (`over`): quote widened 481-483 to 481-488, same reason; digest restamped.

KEPT: 0 (the reader was right on all four).

CHECK: innova rc=0 (`TOTAL entries 13, items 459, open 0, faults 0`).

ALSO CHANGED: none. I re-read every other `agrees`, `unfollowed` and negation of the 13 entries for the two slips the reader names (a sentence naming content outside its quote; a closure not showing the bit or register it claims). The other control-register closures already carry their mask lines (wave.cpp:93, 94, 95, 91-97, envelope.cpp:182); the range entries' next closures cite the `sid.cpp` case dispatch that fixes the register; no other doc row names material outside its quote.

QUESTIONS: the check refuses a closure over a local and over a file that is not one of the entry's regions, so `innova:register:0x04` row 6 cannot claim the manual's "locks ... at zero until cleared" or "pulse output held at DC": DOSBox-X does both (wave.h:138-141, wave.h:290), but those lines close no listed item and wave.h is not a region. The row now states only the reset half. If the intent is that such a row may cite the chip's clockwork, the check rule needs widening; otherwise the writer must add a region (and its items) to claim it.