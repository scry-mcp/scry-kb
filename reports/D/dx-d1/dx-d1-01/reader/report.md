SLICE dx-d1-01 (dictionary irqs, emulator dosbox-x)

Rows read: 50. Closures read: 11 (`agrees`).

Verdicts: ok 44, over 13, agrees-no 4, wrong 0, vs 0, party 0, unfollowed-no 0, unreadable 0.

Lines that are not `ok`:

```
irqs	ibm-pc:irq:0	4	over	"on each event of counter 0" is not in 401-404 (true around: dosbox-x:src/hardware/timer.cpp 441,1096)
irqs	ibm-pc:irq:1	3	over	270-273 show the else and IRQ1 but not KEYBOARD_SetPort60 nor the aux condition (true around: dosbox-x:src/hardware/keyboard.cpp 261-275)
irqs	ibm-pc:irq:3	3	over	440 is the array alone; COM2 as index 1 is not shown (true around: dosbox-x:include/serialport.h 441-442, src/hardware/serialport/serialport.cpp 1134)
irqs	ibm-pc:irq:4	3	over	440 is the array alone; COM1 as index 0 is not shown (true around: dosbox-x:include/serialport.h 441-442, src/hardware/serialport/serialport.cpp 1134)
irqs	ibm-pc:irq:5	2	over	360-361 give the array but not which index is LPT1, LPT2 or LPT3 (true around: dosbox-x:src/hardware/parport/parport.cpp 81,367-370)
irqs	ibm-pc:irq:6	agrees dosbox-x 2	agrees-no	2683 shows raise_irq raises it, not that completion triggers it; completion at src/hardware/floppy.cpp 1413-1414 and 1321
irqs	ibm-pc:irq:7	1	over	985 says PARALLEL PRINTER, not LPT1 (true around: rbil61:INTERRUP.A 985-987)
irqs	ibm-pc:irq:7	3	over	360-361 give the array but not that index 0 is LPT1 (true around: dosbox-x:src/hardware/parport/parport.cpp 81,388-389)
irqs	ibm-pc:irq:9	3	over	3002 is passive and names no actor; "the BIOS" is not shown
irqs	ibm-pc:irq:9	4	over	"for INT 71h" is not in the quotes; the vector is set at dosbox-x:src/ints/bios.cpp 10451 (true around)
irqs	ibm-pc:irq:10	1	over	3011 says RESERVED and names no machine; no line of 3011-3015 says the AT
irqs	ibm-pc:irq:11	1	over	3018 says RESERVED and names no machine; no line of 3018-3022 says the AT
irqs	ibm-pc:irq:12	2	over	3026 is passive and names no actor; "the BIOS" is not shown
irqs	ibm-pc:irq:12	3	over	265-268 show the aux branch and IRQ12 but not KEYBOARD_SetPort60 nor what auxchanged means (true around: dosbox-x:src/hardware/keyboard.cpp 261-268)
irqs	ibm-pc:irq:12	agrees dosbox-x 1	agrees-no	265-268 show the raise but not INT 74h (set at src/ints/mouse.cpp 2436-2438 with MOUSE_IRQ 12) nor the PS/2 naming (src/hardware/keyboard.cpp 144)
irqs	ibm-pc:irq:14	agrees dosbox-x 1	agrees-no	the three places give IRQ14, the IDE controller and INT 76h but not the operation-complete trigger; completion raises it at dosbox-x:src/hardware/ide.cpp 3319-3326
irqs	ibm-pc:irq:15	agrees dosbox-x 2	agrees-no	the three places give IRQ15, the secondary IDE controller and INT 77h but not the operation-complete trigger; completion at dosbox-x:src/hardware/ide.cpp 3319-3326
```

Files written: `reader/reader.tsv`, `reader/times.tsv`. Nothing else touched.