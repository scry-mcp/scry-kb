# mame-e2-sound-11: counts

Slice: mame-e2-sound-11 (dictionaries c140, c219; emulator mame; 35 listed keys).

## Entries

- Written: 35 (c140 15, c219 20). Every key of `entries.tsv` is written.
- Not written: none.
- Merged: 4 listed keys under a non-canonical spelling, recorded in `merged.tsv`
  (`0xA`/`0xB` of each dictionary answer to the entries keyed `0x0A`/`0x0B`).
- The dictionaries already held these entries when the slice opened; every row was read
  against the source again, and the ones below were rewritten.

## Rows

| Dictionary | Entries | Rows | of `mame` | `vs: extra` | by subject (is / write / when / read) |
|---|---|---|---|---|---|
| c140 | 15 | 44 | 44 | 44 | 17 / 14 / 12 / 1 |
| c219 | 20 | 58 | 58 | 58 | 28 / 20 / 10 / 0 |

- Rows by party: `doc` 0, `mame` 102. Both dictionaries are `source: emulator`, so no row
  rests on an official document.
- Verdicts by class: none. With no `doc` row there is nothing for an `agrees`, `unfollowed`,
  `differs` or `absent` to close or name; every row is an `extra` note of MAME.
- Quotes: 243 (c140 95, c219 148), every one stamped by `rows quote --stamp`.

## Rows rewritten in this slice

- `c140` 0x00 and 0x01: the volume sentence now says the mixer shifts the product right nine
  bits as well (`>> (5 + 4)`), which the old sentence left out.
- `c219` 0x00 and 0x01: same, with the 0x219's eight or thirteen bits, and line 402 quoted so
  the shift's two values are shown.
- `c140` 0x05 row 1: the key-on effect (`v->key = 1`, line 508) is now quoted.
- `c140` 0x05 row 4: the loop is quoted where it happens (278-283) and the claim that the
  device builds the mu-law table at start is dropped, since no quote showed the build.
- `c140` 0x06..0x0B: the key-on branch (505-509) is quoted beside the latch, so "a key on
  latches" is shown and not assumed.
- `c140` 0x1FA row 2: the whole `case 0x1fa` body is quoted for "schedules nothing".
- `c140` 0x1FE row 1: "bit 0 turns the timer on and off" was wrong: a write to 0x1FE never
  schedules the timer; it gates the schedule a write to 0x1FA makes, and only asserts or
  cancels the interrupt line. Rewritten and re-quoted.
- `c140` write-path rows (10): line 232 (`i < 24`) quoted, since the sentence names 24 voices.
- `c219` 0x05 row 1: `v->key = 1` (line 604) quoted for "keys it on".
- `c219` 0x05 row 3: the loop is quoted at the sample end (388-394), and the noise bit at
  header line 128.
- `c219` 0x05 row 4: each invert bit quoted where it acts (433, 423-424), not only where it
  is defined.
- `c219` 0x06..0x0B: the key-on branch (601-604) quoted beside the latch.

## Callees

No decision of the callee table was added or changed. The rows cite no call whose behaviour
they rest on.

## Documents

- Found and added: none.
- Already in the table: none for these parts.
- `NEEDS-OCR`: none. The searches looked in the five fixed places; the results are the
  dictionaries' `searched` records. The part is a Namco custom ASIC, and no maker document is
  public, so both dictionaries are `source: emulator`.
- The bitsavers listing could not be read by this client (HTTP 403); its `searched` line says
  so, and a site-restricted search found no Namco document.
