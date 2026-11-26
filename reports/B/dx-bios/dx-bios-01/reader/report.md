SLICE dx-bios-01 (dictionaries int13, int15). Per-row evidence is in `reader/reader.tsv`; times are in `times.tsv`.

**Read:** 739 items, every row and every closure.
- 581 rows.
- 158 closures: 133 `agrees` and 25 `unfollowed`.
- I checked the count against the review files by script, and the two match with no row missing or duplicated.

**Verdicts:**

| Verdict | Count |
|---|---|
| ok | 645 |
| over | 69 |
| agrees-no | 16 |
| vs | 6 |
| wrong | 3 |
| party | 0 |
| unfollowed-no | 0 |
| unreadable | 0 |

I did not run the emulator. Where I judged "true around" or "found", I read the source at `/Users/marcos/Code/dosbox-x-presence`.

**Patterns behind most of the `over` and `agrees-no` lines:**
- A numeric status (0x01, 0x80, 0x06, 0x10, 0x04) is stated, but the lines show only the enum name. The values are at `include/bios_disk.h:77-92`.
- The condition behind a bare `reg_ah = 0xff` is not cited. Examples: `driveInactive`, the packet test, the `buffer < 0x1A` test.
- "Only", "never" or "no maximum" claims are made over a whole case, but only a few lines of it are cited.
- The claim "any other DL is not an active drive" needs the switch default at `bios_int13.cpp:59-60` and `driveInactive` at 65-69.
- `sectbuf[2048]` (line 461) and `sector_buffer` (lines 267 and 370) are the size sources, and they are not cited.

**Lines that are not ok** (entry, then row or closure). The `(true around: …)` fix is in the TSV.

**INT 13h AH=00h**
- Row 10 `over`: the `case 0x0` label is at 490, but only 489 is cited.
- Row 12 `over`: the values 0x00 and 0x01 are in the enum, and "stores no reg_ah" is a negation over the case.
- Row 14 `over`: numeric 0x01.
- Row 15 `over`: "on those machines" is at 496-500.

**AH=02h**
- Rows 29, 37, 38, 40, 41 `over`: condition at 363, condition at 341-342, line 370, DataError 0x10, SectorNotFound 0x04 and the exit at 444-446.
- `agrees` row 8 `agrees-no`: the drive-number half is at 467.

**AH=03h**
- Rows 21, 23, 27, 28 `over`: condition at 533, negation over the case, `sectbuf` at 461 (twice).
- `agrees` row 8 `agrees-no`: same as AH=02h (drive selection is at 467).

**AH=04h**
- Rows 20, 21, 22, 27, 29 `over`: "access timing" is in the callees, and rows 22 and 29 need negation and default lines.
- Rows 24 `wrong`: row 24 says a floppy uses DH as the head, but `FLOPPY_INT13_Access` starts with `(void)head;` at `floppy.cpp:2741` and never reads it. Row 27 `over` is the same defect from the other side.

**AH=05h**
- Rows 16, 18, 21 `over`.
- Row 19 `wrong`: same `(void)head;` at `floppy.cpp:2741`.

**AH=06h**
- Rows 11, 12, 13 `over`.

**AH=07h**
- Rows 12, 13, 14 `over`.

**AH=08h**
- Rows 32, 33, 37, 38, 39, 40, 41 `over`: examples are `driveInactive` and 0x07, the early exit, `MAX_DISK_IMAGES` at `bios_disk.h:440`, and last_status read by AH=01h.
- `agrees` 5, 10, 13, 15 `agrees-no`: the 0x07 value, `tmpcyl` as the maximum cylinder, `tmpheads` as the maximum head, and "floppies only".

**AH=0Ch**
- Rows 12, 15 `over`.
- Row 14 `vs`: "only an IDE hard disk gets a seek, any other drive succeeds" departs from official row 2. It is `differs`, not `extra`.

**AH=11h**
- Rows 8, 9 `vs`:
  - Row 8: a fixed success for any drive is `differs` row 3, not `absent`.
  - Row 9: "only an IDE hard disk is recalibrated, others succeed" departs from the document's rows 6 and 3. It is `differs`, not `extra`.
- Row 10 `over`: this case never calls `driveInactive`.

**AH=15h**
- Rows 14, 15, 16 `over`.

**AH=16h**
- Rows 12, 13, 14 `over`.
- `agrees` row 7 `agrees-no`: the 80h value and the `driveInactive` test.

**AH=17h**
- Row 11 `over`: the failing exit is at 444-446.
- Row 15 `vs`: a fixed answer (AH 0x00, CF clear) is `differs` row 6, not `absent`.

**AH=41h**
- Row 18 `over`.
- Row 20 `vs`: the CF-set half agrees with row 4, and the AH 0xFF half belongs to row 5, already in row 19.

**AH=42h**
- Rows 17, 18, 20, 21, 22, 24, 25, 26, 27 `over`.
- `agrees` row 12 `agrees-no`: offset 04h needs lines 98-100 and 281.

**AH=43h**
- Row 21 `over`.

**AH=44h**
- Rows 11, 12, 13 `over`.

**AH=47h**
- Row 11 `over`.
- Row 12 `vs`: "only an IDE hard disk gets a seek, any other drive succeeds" departs from official rows 2 and 9. It is `differs`, not `extra`.

**AH=48h**
- Rows 36, 37 `over`.
- Row 38 `wrong`: "a size of 30 or less gets 0x1A", but a size below 0x1A fails at 960-963.
- `agrees` 13, 14, 15 `agrees-no`: physical cylinders, heads and sectors per track come from engine callees at 969-970.

**AH=4Bh**
- Rows 39, 42, 43 `over`.
- `agrees` 7, 9, 17, 11, 18 `agrees-no`:
  - Row 7: "still in emulation mode" is not shown.
  - Rows 9 and 17: the fields at offsets 0x0A to 0x12 (lines 1004-1009) are not cited.
  - Row 11: the test that AL is 01h is at 990.
  - Row 18: "does not terminate" needs the whole case.

**INT 15h AH=06h**
- Row 5 `over`: reaching the main switch needs the Amstrad block's exit, lines 6653-6708.

**INT 15h AH=24h**
- Row 3 `over`: "AL of 4 or more" needs cases 0 to 3, lines 6711-6730.

**INT 15h AH=C0h**
- Rows 12, 13 `over`: "every machine type gets the table", but the table is built only under `if (!IS_PC98_ARCH)` (`bios.cpp:10660`) and `if (biosConfigSeg != 0)` (10663). I did not establish whether a PC-98 machine reaches this case.
- Row 14 `over`: "no address asked" and "at BIOS init" are not shown at line 10662.