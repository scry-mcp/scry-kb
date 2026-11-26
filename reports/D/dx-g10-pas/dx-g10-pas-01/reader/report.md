**SLICE** dx-g10-pas-01, lane dx-g10-pas, dictionary `pas`.

- Rows read: 201 (112 `doc` rows, 85 emulator notes, 4 `agrees` verdicts).
- Closures read: 85.
- Verdicts: **ok** 278, **over** 6, **wrong** 1, **vs** 1; zero `agrees-no`, `unfollowed-no`, `party`, `unreadable`.

Every quoted line was read at the pin itself (`dosbox-x` pas.cpp at the checkout, and the PASTECH capture lines 877-1017, 1854-2094, 3477-3730, 6085-6131), not from `candidates.md`.

Lines that are not `ok`:

```
pas:register:0x801   row 10   wrong
  1013 reads "Reset this bit by acknowledging the interrupt"; the sentence has the acknowledgement made by resetting the bit, the reverse.
pas:register:0x801   row B    over
  810 gates the unmute clear on orig; the note states it unconditionally.
pas:register:0x801   row D    over
  the condition is at 607 (midi_stat bits 0x18 output / 0x04 input with the UART direction), not cited; 608 is only the store.
  true around: dosbox-x:src/hardware/pas.cpp 606-610
pas:register:0x801   row E    vs
  647 clears only 0x10 and 715 all; neither shows what D6 (0x40) reports, so the note shows no departure from row 4.
pas:register:0xC02   row 11   over
  1911-1913 do not enumerate the five bits; they are the quoted bit lines of rows 3-10.
  true around: datasheet:PASTECH-DeveloperToolkitReference.raw.txt 1914-1983
pas:register:0xC02   row B    over
  "D6 starts the PCM machine" rests on PAS_Running and the mono/stereo use of D5 on PAS_Tick, neither cited.
  true around: dosbox-x:src/hardware/pas.cpp 368-370, 471
pas:register:0x1400   row A    over
  859-865 is one arm; "no arm handles 0x1400" needs the whole write switch, and no cited line names an MV101.
  true around: dosbox-x:src/hardware/pas.cpp 853-927
pas:register:0x1400   row C    over
  627 returns ym_ivr; the 7-5 placement is at 655 and 662, and 618 also sets bits 3-1.
  true around: dosbox-x:src/hardware/pas.cpp 618, 655-662
```

Written: `reader/reader.tsv` (286 verdict lines) and `reader/times.tsv`. Nothing else edited.