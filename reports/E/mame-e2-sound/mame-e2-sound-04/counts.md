# c6280 slice, counts

Slice mame-e2-sound-04 of lane mame-e2-sound. Dictionary `c6280` in
`pkg/knowledge_rows/c6280.json`, source `emulator`.

## Entries

Written: 10 (0x00..0x09, all of entries.tsv).
Not written: none.
`slice_complete.py` over the slice folder: "all entries written", rc 0.
No `merged.tsv`: no key of the list is covered by a ranged entry.

| Key | Name | Rows | Quotes |
|---|---|---|---|
| 0x00 | channel select | 3 | 7 |
| 0x01 | global balance | 2 | 4 |
| 0x02 | channel frequency low | 2 | 3 |
| 0x03 | channel frequency high | 2 | 3 |
| 0x04 | channel control | 6 | 13 |
| 0x05 | channel balance | 3 | 4 |
| 0x06 | channel waveform data | 4 | 8 |
| 0x07 | noise control | 3 | 5 |
| 0x08 | LFO frequency | 4 | 7 |
| 0x09 | LFO control | 5 | 11 |
| **total** | | **34** | **65** |

## Rows by party

- `of: mame` 34
- `of: dosbox-x` 0
- `of: doc` 0

## Verdicts by class

- `extra` 34
- `differs` 0
- `absent` 0
- `place` 0
- closures `agrees` 0, `unfollowed` 0

No `doc` row exists, so no emulator owes a verdict: the dictionary is
`source: emulator`, its rows are notes of what MAME does, and all 34 are `extra`.

## Items

`rows check --partial` listed 38 items over the ten regions, all closed, none open:
the `path` item of each entry's switch (line 229) is closed `as: key`; the stores,
branches and exits of each case body are claimed by the rows that quote them.

## Closures

Non-row closures: 10, one per entry, `c6280.cpp:229` `as: key`.

## Callees

None added, none changed. The entries use `BIT` and nothing else, already in
`callees.json` as `mame:BIT -> none:accessor`. The header's `engine` is empty:
`m_stream->update()` lies before the switch and the coverage lister raises no item
for it.

## Documents

Found: none. Added to the table: none.
Searched (each recorded in the header's `searched`): the header of `c6280.cpp`
(cites Paul Clifford's PSG documentation, a third party, and a URL of Hudson's own
history pages, not a document); the maker's site (`hudson.co.jp` did not answer,
`hudsonsoft.net` does not resolve, Hudson Soft absorbed by Konami); bitsavers.org
(components listing: no Hudson folder; `nec/` and `epson/` checked, no HuC6280);
archive.org (search for HuC6280: fourteen items, none a maker datasheet or manual);
datasheetarchive.com (search page for c6280 names no document).
NEEDS-OCR: none.

## Audit

One read-only audit (`opt-postwork-auditor`, sonnet) over `rows review`: 5 findings,
all verified against the source and all fixed:

1. 0x09 rows 3 and 4 stated triggers that the nesting at cpp:101/107/109 does not
   give; both now name the LFO-on, waveform-mode, bit-7 conditions and cite 101, 109, 123.
2. 0x00 row 3 presented the selector's values 6 and 7 as channels; it now says the
   renderer loops over six, citing cpp:63, and 0x04 row 6 says the same of the enable bit.
3. 0x04 row 2 said the whole byte goes to the enable flag; it now says bit 7 of it.
4. 0x08 stated only that the byte is stored; two rows added for what it does (scales
   the source counter, so a larger value is slower; 0x00 is the fastest rate).
5. 0x06 row 3's index advance is waveform-only; the row now says so and cites cpp:273.

One error found by reading the review, not by the audit: the 0x00 row 3 quote for
`m_channel[8]` pointed at `c6280.cpp:49` (`return;`) instead of `c6280.h:49`; fixed.

## Checks

- `rows check --partial c6280.json`: rc 0 (TOTAL entries 10, items 38, open 0, faults 0).
- Red control in `/tmp/c6280/red/`: one quote's digest falsified, rc 1 with the row named.
  An earlier draft with unclosed items also gave rc 1 with the OPEN items listed.
- `rows review c6280.json`: rc 0, output in `review-c6280.txt`.
