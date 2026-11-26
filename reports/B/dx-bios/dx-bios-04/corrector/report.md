All 29 reader complaints were checked against the lines and fixed; both dictionaries pass the check.

```
SLICE      dx-bios-04 (int16, int1a)
FIXED      29
KEPT       0
CHECK      int16 rc=0 (21 entries, 460 items, open 0, faults 0)
           int1a rc=0 (20 entries, 619 items, open 0, faults 0)
           rows quote --stamp: int16 0 stamped, int1a 19 stamped
ALSO CHANGED  none. The sweep for repeated slips found no other row
           whose sentence outruns its lines: the sweeping-word rows
           (0x16/0x51 r4, 0x16/0xF5 r2, 0x16/0xF6 r2, 0x1A/0x02 r8
           and r18, 0x1A/0x04 r14, the 0x80 and 0x55 "nothing" rows)
           already quote a whole body or the line that carries the
           claim, and the reader passed them.
QUESTIONS  One rule blocked a sentence rather than the reverse: a doc
           row may quote only inside its entry's official region, so
           the shared status table 00729 (INTERRUP.E 26-30) can never
           be quoted by the five PCI entries that cite "(see #00729)".
           I trimmed those sentences to the codes their own lines carry
           ("AH is the status, 00h or 87h, of which 00h is successful")
           instead of naming 87h's meaning. If the table is meant to be
           quotable, the rule or the region split needs a shared-table
           form; the rows it now leaves smaller are 0x1A/0xB1/0x02 r3,
           0x1A/0xB1/0x08 r4, 0x09 r4, 0x0A r4 and 0x0B r3.
```

What changed, in plain terms:

- Five PCI entries said what codes 83h/86h/87h mean, which only the list's shared table lists; their sentences now say exactly what their own lines say. The notices on those codes keep the meaning.
- Six `agrees` on the RTC calls (CH/CL/DH returned in BCD) cited only the CMOS read; they now also cite the `InitRtc()` call whose comment says "make sure BCD".
- Two rows named the tick address `0040:006C`; they now also quote `include/bios.h:94`, which defines it, and the 32-bit read at line 3107.
- The four "AH is always 00h" notices now quote the whole case, as a negation needs.
- The three "CF is cleared; the register is masked" notices now quote the masking lines as well.
- Two `agrees` that showed only the 00h half now cite the 86h store too.
- The AL midnight-flag note was reclassified: it is closed as an `agrees` on row 2 over 3108-3109, since the document speaks of both the flag and its clearing.
- The 0xDB sentence no longer adds an `h` the comment does not carry, and the Tandy port note now quotes the initialisation and BIOS-post contexts around its two stores.

`corrections.tsv` is in the corrector folder, one line per reader verdict with what changed; `review-int16.txt` and `review-int1a.txt` in the slice folder were regenerated from the corrected dictionaries.