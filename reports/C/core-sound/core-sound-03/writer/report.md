All green. Regenerated reviews match the installed dictionaries.

```
SLICE
core-sound-03, lane core-sound (SN76496 and SAA1099: registers and devices).

WRITTEN
18 of 18.
- sn76496: sn76496:register:0x00 … 0x07 (8 entries)
- saa1099: 0x00..0x05, 0x08..0x0D, 0x10..0x12, 0x14, 0x15, 0x16, 0x18..0x19, 0x1C (8 entries)
- sn76496-device: chip:device:sn76496 (1)
- saa1099-device: chip:device:saa1099 (1)
92 rows: 86 doc, 6 emulator notes, 37 agrees closures.

NOT WRITTEN
None.

CHECK
rows check (and check --partial, same results):
- sn76496: exit 0 — entries 8, items 234, open 0, faults 0; official lines 78, all owned.
- saa1099: exit 0 — entries 8, items 284, open 0, faults 0; official lines 187 (162 owned, 25 closed in the dictionary).
- sn76496-device: exit 0 — entries 1, items 153, open 0, faults 0; official lines 50, all owned.
- saa1099-device: exit 0 — entries 1, items 222, open 0, faults 0; official lines 68, all owned.
slice_complete.py: "all entries written" (exit 0).

The read-only audit (opt-postwork-auditor, sonnet) returned 11 findings. All were verified against the quoted lines and the emulator sources; all stood and were fixed: the attenuation weights were reversed (A0..A3 are 16, 8, 4 and 2 dB), the DOSBox-X reset note dropped the Sega flag condition, the MAME reset note called 0x400 periods "cleared", one AUDIO IN sentence said more than its pins, the 0x00 row-8 agrees now cites the address decode and low-nibble store, the thin write entries now cite their case labels, the SAA1099 noise-split rows quote through line 156, the sn76496 transfer row cites the WE lines, the SAA1099 envelope rows no longer assert bit labels the OCR lost, and the two SAA1099 reset notes no longer claim what their quotes do not show.

DOCUMENTS
Both captures were already in the lane's table (SAA1099.raw.txt and SN76494.raw.txt, text ocr, "ocrmypdf + pdftotext -raw"). Nothing added, nothing missing, no NEEDS-OCR.

OLD ENTRY WRONG
- sn76496 0x06 (noise control): the old dictionary gives the shift rates as N/512, N/1024, N/2048 and "tone 2's output". The manual's Table 3 says N/64, N/128, N/256 and "Tone generator #3 output"; the rows follow the manual.
- sn76496 0x00/0x02/0x04: the old "period 0 is taken as 0x400" is emulator behaviour the manual does not state; it is not in the doc rows.
- saa1099 0x16: the old text "follows the frequency of channel 0 or channel 3" matches the data sheet (generator 0/3); no contradiction found.
No other contradiction was met.

QUESTIONS
One check rule I believe is wrong, and the row it blocks: a `reset` row whose power-up state lives in a class's member-initialiser list cannot be closed `agrees`, because `_agrees` needs an effect item inside a listed region and an initialiser list is not a body the lister reads. It blocks saa1099:register:0x1C row 6 ("The sound enable is reset to 0 at power-up") and chip:device:sn76496 / chip:device:saa1099 row 6/7 ("reset to 0 on power-up"): both emulators set exactly that state in their constructors, yet the only legal closure is a `differs` note. I wrote those notes to state where the state is set and which register write later changes it, rather than claim a departure.

CALLEES
Added, none changed:
dosbox-x:logerror=none:log, mame:set_ready_state=writes, mame:freq=none:accessor, dosbox-x:update=engine, mame:describe_context=none:accessor, dosbox-x:describe_context=none:accessor, mame:from_hz=engine, mame:clock=none:accessor.
```

The slice folder now holds `review-sn76496.txt`, `review-saa1099.txt`, `review-sn76496-device.txt`, `review-saa1099-device.txt`, `counts.md` and `times.tsv` (start 1795472623, end 1795473959). No commit was made.