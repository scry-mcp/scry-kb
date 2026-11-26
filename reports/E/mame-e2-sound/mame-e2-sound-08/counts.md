c352 — counts

WRITTEN
- 10 entries of 10 listed, `c352:register:0x00:write` through `0x07:write`, plus
  `0x200:write` and `0x202:write`.
- 44 rows, all of mame: 15 `on: is`, 16 `on: when`, 9 `on: write`, 3 `on: read`,
  1 `on: reset`. 91 quotes.
- All 44 notes are `vs: extra`: the dictionary is `source: emulator`, so there is no
  `doc` row and no verdict class (agrees 0, differs 0, absent 0, unfollowed 0).
- 6 closures in entry 0x202: 1 `as: build` over the PCM-log arm the file compiles out
  (248-249) and 5 `as: structure` over braces (228, 235, 250, 256, 257).
- Longest row: 30 words.

PUBLIC DOCUMENT
- None found. The dictionary is `source: emulator` and its `searched` names the five
  places with what each gave. No capture was tried, so no NEEDS-OCR.

CHECK
- `rows check` rc=0 and `rows check --partial` rc=0, both "TOTAL entries 10, items 79,
  open 0, faults 0" (outputs in check-c352.txt and check-partial-c352.txt).

AUDIT
- One read-only pass, two findings, both verified in the source and both fixed:
  1. Entry 0x03 row 9 said the key-off arm needs "neither loop nor link"; the `else` at
     line 100 is reached whenever the loop bit is clear, whatever the link bit holds
     (line 90 tests LINK&&LOOP, line 95 tests LOOP alone). Rewritten as "whose loop
     bit is clear", quoting 95-105 so the chain is visible.
  2. Five rows said "with loop set" of a wave_end action without excluding the
     loop-and-reverse mode, which line 77 takes before the wave_end chain (entries
     0x03 rows 8-9, 0x04 row 2, 0x05 row 2, 0x07 rows 1-2). Each now says "and the
     reverse bit clear" and quotes line 77.
- Also strengthened: entry 0x202 row 1 now quotes line 251, the key-off test its
  sentence names.

CALLEES
- None added, none changed: every call item of the declared regions is claimed by a row,
  so the table was not needed for this dictionary.
