# dx-svc1-04: counts

The slice's list: 28 entries of `int31` (DPMI, INT 31h), keys `0x31/0x02/0x11` to
`0x31/0x06/0x03`.

## Entries

- Written: 28. No entry of the list was already in the dictionary.
- Not written: none.
- The dictionary now holds 54 entries: the 26 of the earlier slice plus these 28.

## Rows, by party

| party | rows |
|---|---|
| `doc` | 191 |
| `dosbox-x` | 164 |
| total | 355 |

Per entry: 6 to 24 rows.

## Verdicts, by class

`int31`, `dosbox-x`:

- `absent`: 136 notes. INT 31h is not served by the emulator: the BIOS points the first
  0x60 vectors at `call_default`, and `default_handler` (`src/cpu/callback.cpp` 197-200)
  logs the interrupt and returns `CBRET_NONE`, changing no register or flag. Every `in`,
  `out` and `does` doc row owes one.
- `place`: 28 notes, one per entry, citing `src/ints/bios.cpp` 10151-10154.
- `agrees`, `differs`, `extra`: none. There is no DPMI code to agree with or depart from.

## Callees added

None. `LOG` is already `none:log` in the shared `callees.json`, and nothing else is called
inside the cited body.

## Documents

- The official document is Ralf Brown's list (`rbil61`), already in the document table. No
  datasheet was needed, none was missing, no `NEEDS-OCR`.

## Old dictionary

The 28 old entries were read as a list of what to write and a hint of where the code is. No
sentence was copied: every row quotes lines read through the tool. Their behaviour summaries
do not contradict the list; where they are looser ("extended memory" for the linear block of
AX=0501h, "the region" for the relock of AX=0602h) that is imprecision, not a wrong
statement, so nothing is reported under OLD ENTRY WRONG.

## Audit

One read-only audit (`opt-postwork-auditor`, sonnet, one pass) over `rows review` of the 28
entries. Eight findings; every one stood after checking the named lines, and all were fixed:

1. `0x31/0x03/0x03` row 5: "calls cannot be reentered" dropped the source's hedge; now
   "which causes reentrancy problems".
2. The error rows of `0x31/0x03/0x00..0x02`, `0x31/0x03/0x03`, `0x31/0x03/0x04` and
   `0x31/0x05/0x01..0x03`, `0x31/0x06/0x00..0x03` put "DPMI 1.0 and later" on CF; the source
   qualifies only the AX error-code list. All now read "in DPMI 1.0 and later AX holds the
   error code ...".
3. `0x31/0x02/0x11` row 1 said "handler vector"; the lines have "handler", "selector:offset"
   and "address". Now "gets the real mode extended processor exception handler", and its
   note says "no handler address".
4. `0x31/0x05/0x0B` row 1 said "128-byte buffer" quoting only the heading; the size is on
   line 4141. Row 1 now says "returns memory information".
5. `0x31/0x05/0x00` row 5 said other applications "may change" the information; the source
   says they "may affect the results". Reworded.
6. Two rows mixed advice with behaviour: `0x31/0x06/0x02` row 5 and `0x31/0x05/0x00` row 7.
   Both split into an `is` row and a `does` row.
7. Six row 1 sentences stated facts from argument lines they did not quote
   (`0x31/0x02/0x13`, `0x31/0x03/0x06`, `0x31/0x04/0x01`, `0x31/0x05/0x00`,
   `0x31/0x05/0x06`, `0x31/0x05/0x07`). Each now says only what its heading line says.
8. Four absent notes claimed a machine-wide absence rather than what the call does not do
   (`0x31/0x05/0x08`, `0x31/0x05/0x09`, `0x31/0x06/0x02`, `0x31/0x06/0x03`). Reworded to
   "no device is mapped", "no memory is mapped", "no page is made pageable", "no page is
   relocked"; DOSBox-X does implement 386 paging (`src/cpu/paging.cpp`), so the old wording
   was also false.
