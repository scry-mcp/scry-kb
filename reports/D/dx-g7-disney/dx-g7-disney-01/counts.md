# disney, slice dx-g7-disney-01

## Entries

Written: 3 of 3 listed.

- `disney:register:0x00`, data port
- `disney:register:0x01`, status port
- `disney:register:0x02`, control port

Not written: none. No key was merged; the three listed keys are three entries.

## Rows

25 rows: 14 `doc`, 11 `dosbox-x`. 41 quotes.

By subject and party:

| subject | doc | dosbox-x |
|---|---|---|
| is | 7 | 3 |
| read | 1 | 2 |
| write | 4 | 4 |
| when | 1 | 1 |
| reset | 1 | 1 |

## Verdicts of dosbox-x

- `differs`: 7 (both `write` rows of the data port, the read row of the status port, the reset row and three `write` rows of the control port)
- `extra`: 4 (the data port read back; the two stereo latch bits; the bit 0x10 log; the stored control byte and its read back)
- `agrees`: 0
- `absent`: 0
- `unfollowed`: 0

The seven `is` rows of the document owe no verdict (advice to the programmer, register
identity, and the power description the emulator does not model).

## Closures

- Entry closures: 6 + 2 + 7 = 15; one is `electrical` (capture line 38, pin 16 wiring), two
  are `layout` (capture lines 34 and 36, table fragments not quoted), the rest `structure`
  over switch paths, branches and constructor stores.
- Dictionary closures: none.

## Callees added

- `dosbox-x:DISNEY_analyze`: `engine`
- `dosbox-x:DISNEY_enable`: `engine`
- `dosbox-x:DISNEY_disable`: `engine`
- `dosbox-x:DISNEY_PlayStereo`: `engine`
- `dosbox-x:DISNEY_CallBack`: `engine`
- `dosbox-x:Install`: `none:accessor`
- `dosbox-x:memmove`: `none:libc`

No existing decision was changed.

## Documents

Found and added: Disney, *Programmer's Guide to the Disney Sound Source* (class
`maker-guide`, 5 pages), archive.org item `dss-programmers-guide`
(https://archive.org/details/dss-programmers-guide), a scan whose PDF carries an OCR text
layer. The PDF and its capture are in `~/.local/state/scry/documents/` as
`DisneySoundSource-PG.pdf` and `DisneySoundSource-PG.raw.txt`; the row is in
`pkg/knowledge_index/datasheets.json`.

The capture is an OCR of a 1980s typescript and reads badly in places: the example routine's
lines and comments come out in separate blocks, "0" prints as "O", "255" as "2S5", "to" as
"10". The rows quote only lines the capture reads plainly, and two rows say in their own text
where a glyph is doubtful (the rate's "5ft", the "OCH" code). Lines 33-36 (the voltage table)
and 34, 36 were left unquoted for that reason.

Needed OCR: none. Missing: none.
