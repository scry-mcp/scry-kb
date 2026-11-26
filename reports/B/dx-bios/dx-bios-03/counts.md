# dx-bios-03, counts

Slice: dx-bios-03 of lane dx-bios. Dictionaries: `int15`, `int16` (folder
`lanes/dx-bios/pkg/knowledge_rows`). Emulator the dictionaries declare: dosbox-x.

## Entries

- Written: 28 of 28 listed.
  - int15 (15): 0x53/06, 0x53/07, 0x53/08, 0x53/0A, 0x53/0B, 0x53/0D, 0x53/0E, 0x53/0F,
    0x53/10, 0x53/13, 0xE8, 0xE8/01, 0xE8/20, 0x50, 0x49.
  - int16 (13): 0x00, 0x10, 0x01, 0x11, 0x02, 0x03, 0x05, 0x12, 0x13, 0x14, 0x50,
    0x50/00, 0x50/01.
- Not written: none.

The int15 entries join a dictionary of 35 entries written by earlier slices; the file now
holds 50. The int16 dictionary had no file and was created with its 13 entries.

## Rows by party

| Dictionary | doc | dosbox-x | total |
|---|---|---|---|
| int15 | 159 | 73 | 232 |
| int16 | 76 | 41 | 117 |
| **total** | **235** | **114** | **349** |

## Verdicts by class

| Class | int15 | int16 | total |
|---|---|---|---|
| `agrees` closures | 63 | 29 | 92 |
| `differs` notes | 39 | 8 | 47 |
| `absent` notes | 2 | 0 | 2 |
| `extra` notes | 16 | 20 | 36 |
| `place` notes | 16 | 13 | 29 |
| `unfollowed` closures | 0 | 0 | 0 |

Two `place` notes per entry are common: one for the case of the INT 15h/INT 16h dispatch and,
where the entry sits under a parent case, one for the inner dispatch.

## Callees

Decisions added to `callees.json` (none changed a decision already present):

- `get_key` writes
- `check_key` none:accessor
- `BIOS_AddKeyToBuffer` writes
- `IsEnhancedKey` none:accessor
- `INT16_AX_SetKBDBIOSMode` writes
- `INT16_AX_GetKBDBIOSMode` none:accessor
- `SDL_SetIMValues` engine
- `SDL_GetIMValues` engine
- `IME_SetEnable` engine
- `IME_GetEnable` engine
- `PIC_SetIRQMask` engine

The int16 header names the engine calls it declares: IO_Write, PIC_SetIRQMask,
SDL_SetIMValues, SDL_GetIMValues, IME_SetEnable, IME_GetEnable.

## Documents

- Official source for every entry: Ralf Brown's interrupt list, already in the tool's pins.
  No datasheet was needed, none was found or added, and no NEEDS-OCR was raised.
- `source: emulator` dictionaries or entries: `0x15/0xE8`, `0x15/0x53` (written by an earlier
  slice), `0x16/0x50`. For each, `searched` names the five fixed places. Ralf Brown's list has
  sections for the AL subfunctions of AH=E8h (E801h, E820h) and AH=50h (5000h, 5001h) and none
  for the dispatch itself, which is why the dispatch entries are emulator notes and the
  subfunction entries are official.

## Old entry wrong

The lines contradicted no statement of the old dictionary in the entries written. Two notes:

- The old `0x15/0x49` cites the emulator only, while Ralf Brown's list documents the call at
  section J-154900; the new entry is official.
- The old `0x16/0x50/0x00` says the emulator sets or clears bit 6 of the AX status byte; the
  handler calls `INT16_AX_SetKBDBIOSMode`, whose body is outside this entry, so the new entry
  does not repeat that detail.

## Audit

One read-only audit (`opt-postwork-auditor`, sonnet) over `rows review` of the 28 entries.
Fourteen findings; all fourteen stood when read against the quoted lines and are fixed:
eleven sentences that said more than their lines (dropped words, an "only if", a hex/decimal
threshold, a conditional refusal stated as unconditional, `ttf_dosv` left out, CF claimed
without its lines cited) and three `agrees` closures whose lines did not show the row (EDX and
ECX in E820, whose verdicts are now `differs` notes on the refusal, and a `throw 0` presented
as a kill switch without the lines that catch it).
