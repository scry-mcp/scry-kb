**SLICE** dx-g9-fdc-01, dictionary fdc (8 entries: 0x00, 0x01, 0x02, 0x04, 0x05, 0x07, 0xBE, 0x4BE).

**FIXED** 13

- 0x00 row 2 (`over`): widened the quote to 597-602 so it carries "(SRA, PS/2 MODE)" beside "part of the register set".
- 0x00 `agrees dosbox-x 1` (`vs`): removed the three `agrees` from the `is` row; 2437-2440 closed `structure`, 2442-2445 and 2447-2448 remain held by notes 103 and 102, and 2447-2448 keeps its `agrees` on row 4.
- 0x01 `agrees dosbox-x 1` (`vs`): same; 2452-2453 closed `structure`, 2455-2459 and 2461-2462 held by notes 103 and 102.
- 0x04 row 2 (`over`): added quote 788-790, the table putting ROM at bit 7, DIO at bit 6, NON DMA at bit 5.
- 0x04 row 3 (`over`): added quote 831-836 and the official range, the table putting CMD BSY at bit 4 and DRV3-0 at 3-0.
- 0x04 row 4 (`over`): added quote 575-584 and the official range, the map where A2A1A0=100 reads as MSR and writes as DSR.
- 0x04 `agrees dosbox-x 4` (`agrees-no`): added closes 2653-2656 (a read of offset 4 reaches `main_status`, so no read reaches the DSR) and 663-671 (`data_rate` drives the step and head-load times).
- 0x04 `agrees dosbox-x 5` (`agrees-no`): added close 1146-1151, the DOR reset branch calling `on_reset` at 1150.
- 0x05 row 101 (`over`): added quote and region 2381-2383, the parameter store `in_cmd[in_cmd_pos++] = b`.
- 0x07 row 2 (`over`): added quote 909-911 and the official range, the table putting DRATE SEL1-0 at bits 2-1.
- 0x07 row 3 (`over`): added quote 909-911, which puts HIGH DENS at bit 0.
- 0x07 `agrees dosbox-x 3` (`agrees-no`): added close 393, the field comment mapping `data_rate` 0 to 500K and 3 to 1M.
- 0x07 `agrees dosbox-x 5` (`agrees-no`): added close 2670-2672, case 7 of `fdc_baseio_r`, which returns the DIR and never the CCR.

**KEPT** 0

**CHECK** fdc rc=0 (`rows check --partial`: 8 entries, 387 items, open 0, faults 0; official lines 168, owned by an entry 168, owned by none 0).

**ALSO CHANGED** No row was changed beyond the reader's lines. Two things outside the rows moved because the fixes needed them: three official ranges were added to the header (575-584, 831-836, 909-911), since a `doc` quote must sit inside the official region and the missing positions live there; and the two header/local spans 2437-2440 and 2452-2453 became `structure` closures so their items stay held while no verdict rests on an `is` row. The callee table is untouched.

**QUESTIONS** None.

Files left: `corrector/corrections.tsv` (in my folder), `review-fdc.txt` regenerated at the slice root and copied into `corrector/` because the mandate names only one location for it.