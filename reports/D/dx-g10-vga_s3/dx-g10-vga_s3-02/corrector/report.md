SLICE dx-g10-vga_s3-02 (lane dx-g10-vga_s3, dictionary vga_s3)

FIXED 6

- `vga_s3:register:0x50` row 102, reader `vs`: the reader is right. Row 5 gives bits 7-6 as 1024/2048, 640, 800, 1280, so an official line does speak of the width and the emulator's mapping (which also takes bit 0, for 1152 and 1600) is a `differs` on row 5, not an `extra`. The note now names row 5; its four `agrees` closures on row 5 (lines 179, 181, 182, 183) were removed, since the note is that row's one verdict; its sentence was restated to carry the agreeing half ("A write sets 1024, 640, 800 or 1280 from bits 7-6 and also reads bit 0: 01H gives 1152, 81H gives 1600, 41H and C1H give 1024."); and `include/vga.h` 95-101 was added to its quotes so the hex values it names are on the lines.
- `vga_s3:register:0x51` row 5, reader `over`: quote widened from 4165 to 4163-4165; "Bits 5-4 LOG-SCR-W" and "If the value of these bits is" are 4163-4164.
- `vga_s3:register:0x69` row 3, reader `over`: quote widened from 7874-7876 to 7873-7876; "When a non-zero value is" is 7873.
- `vga_s3:register:0x6A` row 3, reader `over`: quote widened from 7888-7893 to 7887-7893; "When a non-zero value is" is 7887.
- `vga_s3:register:0x12` row 102, reader `over`: the mode trigger was outside the quote. Kept vga_s3.cpp 820-826 and added vga_s3.cpp 795 (SetClock_S3), vga_s3.cpp 702 (`svga.set_clock = &SetClock_S3`), vga.cpp 392-395 (VGA_SetClock forwards to it), and ints/int10_modes.cpp 2043-2053 (the mode routine computes a clock from the mode's timings and calls VGA_SetClock(3,...)).
- `vga_s3:register:0x13` row 102, reader `over`: quote 823 replaced by vga_s3.cpp 822-826 (the M, R and N writes of SetClock_S3) plus the same setter and trigger chain added.

KEPT 0

CHECK (per dictionary, exit code)

- vga_s3: `rows check --partial` exit 0 (`TOTAL entries 49, items 1343, open 0, faults 0`).

ALSO CHANGED

- `vga_s3:register:0x50` closures, no reader refutation: the four `agrees` closures on row 5 (lines 179, 181, 182, 183) were dropped as part of the row-102 fix, because a `differs` note and `agrees` closures on one row are two classes and red; the note now claims the same lines.
- `vga_s3:register:0x50` row 102 quotes, no reader refutation of the values themselves: the reader's own line "The values rest on vga.h 95-101" was not a verdict on the sentence, but the sentence names hex constants that only vga.h defines, so that quote was added to make the sentence and its lines agree.
- The re-look over the slice found no further slip: only the three quotes the reader flagged start after the condition their sentence states (checked every doc quote's first line), and every emulator note's trigger is shown by the lines it now cites (0x12 and 0x13 were the only two that were not).

QUESTIONS

- None.