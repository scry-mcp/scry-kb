SLICE: dx-g9-gameport-01, dictionary gameport, entry gameport:register:0x201

FIXED: 1
- row 13 (dosbox-x `differs` on row 9, `over`): the sentence names microseconds and "11 nanoseconds an ohm" while the cited constants at 34-35 carry no unit. Added the emulator's own comment at 142-143 ("Axes take time = 24.2 microseconds + ( 0.011 microseconds/ohm * resistance )"), which states the unit the sentence uses, and merged the two tick quotes 147-150 and 153-156 into 147-156 to stay at the six places a verdict allows. Digests stamped by `rows quote --stamp`; nothing else in the entry touched.

KEPT: 0

CHECK: gameport rc=0 (14 rows, 23 quotes, 135 items, open 0, faults 0)

ALSO CHANGED: none. Re-read every `agrees` (rows 6, 7, 10, 11), every closure and every negation against the code with row 13's slip in mind; none repeats it. Row 14's "TIMEOUT milliseconds" is carried by the cited comment at line 60, and row 12's if/else is exhaustive over `Get_bool("timed")` in its own quote.

QUESTIONS: none

Files written: `corrections.tsv` in the corrector folder, `review-gameport.txt` regenerated in the slice folder.