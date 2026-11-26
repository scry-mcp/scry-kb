SLICE core-board2-01: all 39 open `state` items are closed, and `rows check --partial` exits 0 for all four dictionaries. I ran no tests, no other model and made no commit. The `review-<dictionary>.txt` files in the slice folder are regenerated.

| Dictionary | Closed by a new row | By a note | By a closure | Exit |
|---|---|---|---|---|
| `ins8250-device` | 0 | 0 | 0 | 0 |
| `ins8250` | 0 | 6 | 13 | 0 |
| `mc146818-device` | 0 | 0 | 0 | 0 |
| `mc146818` | 0 | 11 | 9 | 0 |

(The two device dictionaries had no open items.)

**`ins8250` (19 items)**
- **Notes (6):** five new notes cover the NS16550 FIFO paths: `m_regs.iir` in `set_fcr`, and the receive, transmit and read paths of `m_regs.lsr`. A sixth closes `baud_divider` in `Write_IER` by adding the divisor-high lines to the existing differs note on row 6 of 0x00. I also added a new `extra` note on `set_fcr`.
- **`parent` closures (9):** `m_regs.rbr` in `rcv_complete` goes to the line-status entry; the reset writes of `ier`, `iir`, `lcr`, `mcr`, `lsr`, `msr` and the `Init_Registers` divisor go to the device entry's reset rows. I also added an `agrees` for row 3 on line 582 of 0x05.
- **`unseen` closures (4):** constructor zeros (`ier`, and the divisor in two entries) and the divisor-low write in 0x01.
- **Verdicts changed:** MAME's FIFO paths depart from rows 4, 5, 6, 7 and 13 of 0x05, so I turned those five MAME verdicts from `agrees` to `differs`; one class per row forced it. I edited no other row.

**`mc146818` (20 items)**
- **Notes (11):** `cmos_sync_time` sets each of the seven clock fields from the host clock, so each of those seven entries gets an `extra` note. The other four describe the month repair in the tick, the days-per-month wrap, the register select, and the register B selected after reset.
- **`parent` closures (5):** the tick's increments for seconds, minutes, hours, weekday and year go to 0x0B. There I added two `agrees` closures on row 4 over the carry chain.
- **`unseen` closures (4):** the century write, and three writes to `cmos.regs[0xc]` through the register A entry.

**QUESTIONS**
- `mc146818:register:0x0A` owes `cmos.regs[0xc]` written at `cmos.cpp` lines 148, 161 and 588. The lister runs `case 0x0a` into the `case 0x0c` body (438-452) because both branches of the block return. Register A never reads that member, so I closed all three `unseen`.
- `ins8250:register:0x00` owes the `baud_divider` write at `serialport.cpp:606`, and `0x01` owes the one at 511. Each write masks to keep the half its own entry hands out, so I think neither is owed. I closed 511 `unseen` and used 606 for row 6.
- `mc146818:register:0x0B` owes `cmos.reg` at lines 260 and 584 only because the default read indexes `cmos.regs[cmos.reg]`. That index is how a program reaches the entry, not data it hands out. I wrote notes for it anyway.
- An `agrees` closure over lines that are not listed items is refused ("closes no listed item"), so a state item's other lines can only carry a note or a row quote. Lines 534, 553 and 561 of `ins8250.cpp` are such lines. They repeat row 3 and row 16 of 0x05 in FIFO mode and got no verdict of their own.