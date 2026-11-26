SLICE dx-g7-gus-03 (dictionary `gus`, entries `ibm-pc:register:0x8E` and `ibm-pc:register:0x8F`)

- Rows read: 12 (0x8E 4, 0x8F 8)
- Closures read: 8 agrees/unfollowed places (13 closures in all; 3 structure/layout and 2 parent closures verified as legal and left without a verdict line, as the sibling readers do)
- Verdicts: ok 13, over 6, vs 1, wrong 0, party 0, agrees-no 0, unfollowed-no 0, unreadable 0

Every line that is not `ok`:

1. `0x8E` row 1 `over`: line 1099 gives 8E beside Active Voices with Width 8 and (Voice independent), but "read register" and "eight bits wide" are the table's Read and Width columns (true around: datasheet:GUS-Lowlevel-Toolkit-222.raw.txt:1067-1069).
2. `0x8E` row 2 `over`: line 1099 names no direction; that 8E is the read address rests on the table's Read column (true around: datasheet:GUS-Lowlevel-Toolkit-222.raw.txt:1067-1069).
3. `0x8E` row 3 `vs`: line 913 does 0xE0 and ActiveChannelsUser-1 as the sentence says, but 2.6.2.15 (datasheet:1295-1301, already in the official ranges and the source of 0x0E rows 2-3) gives bits 7-6 as 1 and bits 5-0 as the count less one, so an official line speaks of the subject and the note is a `differs` on that doc row (bit 5 departs), not an `extra`.
4. `0x8E` row 4 `over`: 716-717 set both counts to 14 but show nothing returned; 0xED is 0xE0|(14-1) at 911-913 (true around: dosbox-x:src/hardware/gus.cpp:911-913).
5. `0x8F` row 1 `over`: 1303 gives IRQ Source Register (F,8F) and 1101 gives IRQ Status (Voice independent), but "eight bits wide" is the table's Width column (true around: datasheet:GUS-Lowlevel-Toolkit-222.raw.txt:1067-1069).
6. `0x8F` row 4 `over`: 1337 clears the associated IRQ bits in the voice's control and/or volume control registers; that these are the ramp and wavetable pending bits is at 1291 and 1147 (true around: datasheet:GUS-Lowlevel-Toolkit-222.raw.txt:1147,1291).
7. `0x8F` row 8 `over`: 984 clears bits 5-6 of IRQStatus but shows neither that this is the 0x8F read (976-986) nor that IRQStatus is the 2X6 register (1501-1535, the bits set at 870-871) (true around: dosbox-x:src/hardware/gus.cpp:976-986,1501-1535).

Files written: `reader/reader.tsv` (20 lines, per row and per agrees/unfollowed place) and `reader/times.tsv`.