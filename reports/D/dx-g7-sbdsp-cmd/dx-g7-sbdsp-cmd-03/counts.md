# dx-g7-sbdsp-cmd-03 · sblaster-commands

Slice of lane `dx-g7-sbdsp-cmd`; dictionary `sblaster-commands`, kind `command`, emulator `dosbox-x`.
Slices 01 and 02 wrote the other 56 entries and are untouched; `rows check` covers both halves.

## Entries

- Written: 9 of 9 listed. Ids: 0x20, 0x37, 0x50, 0x58, 0x6E, 0x88, 0xE6, 0xF9, 0xFA.
- Not written: none.
- Merged: none. No listed key is covered by another entry, so no `merged.tsv`.
- Two names were shortened to the 24-character header limit: 0x20 "Direct ADC 8-bit
  single sample" became "Direct ADC single sample", and 0x37 "MIDI read timestamp
  interrupt / write poll" became "MIDI time-stamp IRQ read".

## Rows

- Rows: 43. `doc` rows 9, `dosbox-x` rows 34.
- `doc` subjects: `is` 5, `write` 2, `when` 2.
- `dosbox-x` subjects: `is` 13, `when` 14, `write` 7.
- Seven entries rest on the emulator alone, `source: emulator` with `searched`: 0x50, 0x58,
  0x6E, 0x88, 0xE6, 0xF9, 0xFA. The guide documents no command above E1h.

## Verdicts on doc rows

- The 4 non-`is` doc rows each carry one class: closures `agrees` 2 (the write row of 0x20
  and of 0x37), notes `differs` 3 (0x20 row 3, 0x37 rows 3 and 4), notes `absent` 0,
  closures `unfollowed` 0.
- The 5 `is` doc rows owe none.

## Closures

see-also 4, version 2, structure 9 (line 1972 in each), decode 9 (line 1986 in each),
agrees 2.

## Callees

Added to `pkg/knowledge_rows/callees.json`, all `none:accessor`, none changed:
`MIC_IsAvailable`, `MIC_GetDirectADCSample`, `MPU401_GetIRQ`.

## Documents

- Found and used: `SBHWPG.raw.txt`, Creative Labs Sound Blaster series hardware programming
  guide, `maker-guide`, text layer. Already in the lane's document table from slice 01;
  nothing added, nothing downloaded, no `NEEDS-OCR`.
- Declared official ranges added to the header: 2341-2350 (command 20h) and 2419-2428
  (command 37h). The availability digits of both sections are fused with a page footer
  (lines 2351 and 2429), so those two lines are left outside the declared model.
- Missing: the guide has no section for any command above E1h, so the seven SC400 and SB16
  commands above are `source: emulator`.

## Audit

One read-only audit (`opt-postwork-auditor`) over `rows review` of these 9 entries, asked
for a sentence that says more than its lines, an `agrees` whose lines do not show its row,
an `extra` whose subject the entry already speaks of, and any row over 30 words.
Five findings, each read against the source before acting:

- 0x20 row 6 (fixed): the note made a microphone the condition and dropped
  `recording_source == REC_MICROPHONE`, whose default in `dosbox.cpp` is "silence". The
  sentence now names the recording source.
- 0x37 rows 5 and 6 (fixed): both dropped the `DSP_SB2_ABOVE` guard of line 2564, which on
  an SB 1.x logs and breaks before any flag is set. Each note now says so and quotes the
  macro at line 398.
- 0x58 row 4 (fixed): the row said "bits 4-0" after the source's own comment, while the
  store masks 0xF. The sentence now says "four bits", as the code writes it.
- 0x20 and 0x37, the `agrees` on the write row (kept, raised as a question): the cited case
  body does not show "no parameter byte"; the count lives in the command-length tables.
  Measured: closing the row over the table line fails `rows check` ("its lines hold no
  effect"), and so does the dispatch at 1862-1873 ("closes no listed item"). No line the
  check accepts carries the zero. The row keeps the lane's precedent (slice 02's 0x34 row 2
  has the same shape) and the question is in the report.
- Not findings: the four-word counts in the write rows hold for the table cited, which is
  the card class where the command acts at all; the `extra` notes of the seven
  emulator-only entries have no official line to restate.
