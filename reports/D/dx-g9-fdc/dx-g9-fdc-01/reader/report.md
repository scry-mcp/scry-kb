SLICE dx-g9-fdc-01
Rows read: 62 (50 rows of the eight entries, 12 of them reprinted under their verdicts)
Closures read: 12
Verdicts: ok 49, over 7, agrees-no 4, vs 2

Not ok:

- `fdc:register:0x00` row 2 — over: quote 601-602 says "part of the register set"; "PS/2" is the section header only (true around: datasheet:82077SL.raw.txt:597-598)
- `fdc:register:0x00` agrees dosbox-x 1 — vs: row 1 is an `is` row and owes no verdict; the three places also reuse 2447-2448, which closes row 4
- `fdc:register:0x01` agrees dosbox-x 1 — vs: row 1 is an `is` row and owes no verdict; an emulator class here is one the row does not owe
- `fdc:register:0x04` row 2 — over: quote 796-805 gives the three functions; the bit numbers 7, 6 and 5 are the table at 788-790 (true around: datasheet:82077SL.raw.txt:788-790)
- `fdc:register:0x04` row 3 — over: quote 806-815 names COMMAND BUSY and DRV x BUSY but no positions; bits 4-0 are the table at 831-836 (true around: datasheet:82077SL.raw.txt:831-836)
- `fdc:register:0x04` row 4 — over: quote 687-699 describes the DSR but not that it shares the MSR address; the map at 583-584 has 100 R MSR and 100 W DSR (true around: datasheet:82077SL.raw.txt:583-584)
- `fdc:register:0x04` agrees dosbox-x 4 — agrees-no: 2598-2600 and 1201-1205 show only the store; write-only rests on the read path to main_status (dosbox-x:src/hardware/floppy.cpp:2653-2656) and the timings on data_rate in step_ms and head_load_ms (663-671), neither cited
- `fdc:register:0x04` agrees dosbox-x 5 — agrees-no: 2601-2606 and 676-692 show the DSR reset and on_reset; the DOR reset the row compares it to is the call at dosbox-x:src/hardware/floppy.cpp:1150 (1146-1151), not cited
- `fdc:register:0x05` row 101 — over: 2608-2617 and 2203-2210 show the command byte only; the parameter store is in_cmd[in_cmd_pos++] = b at 2381-2383 (true around: dosbox-x:src/hardware/floppy.cpp:2381-2383)
- `fdc:register:0x07` row 2 — over: quote 884-893 has DRATE SEL1-0 returning the rate but no positions; bits 2-1 are the table at 909-911 (true around: datasheet:82077SL.raw.txt:909-911)
- `fdc:register:0x07` row 3 — over: quote 894-896 gives HIGH DENS but not its position; the table at 909-911 puts HIGH DENS in bit 0 (true around: datasheet:82077SL.raw.txt:909-911)
- `fdc:register:0x07` agrees dosbox-x 3 — agrees-no: 2428-2432 give 0 in bit 0 for data_rate 0 or 3; that 0 is 500 Kbps and 3 is 1 Mbps is only the field comment at dosbox-x:src/hardware/floppy.cpp:393, not cited
- `fdc:register:0x07` agrees dosbox-x 5 — agrees-no: 2619-2621 and 1201-1205 show the write; that no read reaches the CCR rests on case 7 of fdc_baseio_r (dosbox-x:src/hardware/floppy.cpp:2670-2672), not cited

Files written: `reader/reader.tsv`, `reader/times.tsv`.