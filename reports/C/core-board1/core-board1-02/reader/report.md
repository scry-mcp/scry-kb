SLICE core-board1-02 (dictionaries `am9517a-device` and `am9517a`). I wrote `reader.tsv` and `times.tsv` in the reader folder.

- **Rows read:** 153 (doc rows, dosbox-x notes, mame notes). 20 of the 20 listed ids were covered.
- **Closures read:** 76 `agrees` closures (28 in the device entry, 48 in the register entries). There are no `unfollowed` closures. I did not give verdicts to the `closed ... as structure/unseen/parent` lines.
- **Verdicts:** ok 217, over 4, vs 5, agrees-no 3, wrong 0, party 0, unfollowed-no 0, unreadable 0. These add up to 229, the rows plus the closures.

**Not ok:**

- `chip:device:am9517a` dosbox-x 201: `over`. "DMA_Reset creates the controllers anew" names a function that none of the cited lines show. (true around: dosbox-x:src/hardware/dma.cpp:697-740)
- `chip:device:am9517a` dosbox-x 216: `vs`. This `differs` shows no difference from row 25, because skipping `DMA_BlockWrite4KB` in Verify mode is what row 25 says. "Counts" is also not in the cited lines (true around: dma.cpp:615).
- `chip:device:am9517a` dosbox-x 205: `over`. "or their EOP" appears in no cited line; case 0x8 (314-315) is an empty break.
- `chip:device:am9517a` dosbox-x 215: `vs`. It is an `extra`, but official lines 261-263 speak of masked and non-masked channels. It should be a `differs` or `absent` naming that row.
- `chip:device:am9517a` mame 104: `over`. "States S11 and S21" is not in the cited lines, which are only `m_current_channel = 0/1` at 699 and 719. (true around: am9517a.cpp:698-719)
- `chip:device:am9517a` agrees mame 28: `agrees-no`. The lines show `dma_read` into `m_temp` and `dma_write`, but not that channel 0's address is the source and channel 1's the destination. That sits at 699, 719 and the offset at 275, none of them cited.
- `chip:device:am9517a` agrees dosbox-x 23: `agrees-no`. The lines do only the memory half of "from an I/O device to memory by activating MEMW and IOR". Nothing shown reads the I/O device.
- `chip:device:am9517a` agrees dosbox-x 24: `agrees-no`. The lines do only the memory half of "from memory to an I/O device by activating MEMR and IOW". Nothing shown writes the I/O device.
- `am9517a:register:0x00..0x07` mame 101: `vs`. It is an `extra`, but the official flip-flop column (625-656) and row 3 speak of the flip-flop on reads.
- `am9517a:register:0x08:read` mame 101: `vs`. It is an `extra`, but official lines 566-567 say bits 0-3 are cleared on each Status Read. It should be a `differs` naming row 5.
- `am9517a:register:0x0B:write` dosbox-x 201: `vs`, low confidence. It is an `extra`, but line 505-506 speaks of a 6-bit Mode register and the code stores only bits 2-5. The bit table is an image, so I could not check it further.
- `am9517a:register:0x0E:write` doc row 1: `over`. "Clearing a mask bit enables its channel" generalises lines 597-598, which are about the Clear Mask Register command acting on all four channels. (true around: datasheet:8237A.raw.txt 530-532)

**Scope notes:**

- **Entry ids:** `entries.tsv` lists the old-shape ids. The eight channel ids map to the review entry `0x00..0x07`. I read "0x0F mask readback" as the review entry `0x0E..0x0F:read`, the only one that covers a read at 0x0F.
- **Not read:** the review entry `0x09..0x0C:read` has no id in my list, so I did not judge it.
- **Writer's counts:** I opened `check-am9517a.txt` once by mistake while listing the entries, which breaks the rule against reading the writer's counts. It showed the writer's counts, and I took nothing from it into my verdicts.