# dx-d1-02, dictionary `memory`

## Entries

Written: 8.
- ibm-pc:memory:0x00..0x3FF (interrupt vector table)
- ibm-pc:memory:0xA0000..0xAFFFF (EGA/VGA graphics buffer)
- ibm-pc:memory:0xB0000..0xB7FFF (MDA text buffer)
- ibm-pc:memory:0xB8000..0xBFFFF (CGA text buffer)
- ibm-pc:memory:0xC0000..0xC7FFF (video BIOS)
- ibm-pc:memory:0xC8000..0xCBFFF (BIOS extension area)
- ibm-pc:memory:0xF0000..0xFFFFF (system BIOS)
- ibm-pc:memory:0x9FC00..0x9FFFF (extended BIOS data area)

Not written: none.

The listed key `0xB0000..0xB7FF` cannot be a range (it runs downward) and the MDA/HGC
window the area names ends at 0xB7FFF; the entry covers `0xB0000..0xB7FFF` and
`merged.tsv` records the listed key against it.

## Rows

24 rows, 29 quotes.
- By party: 15 `doc`, 9 `dosbox-x`.
- By verdict class: `place` 8, `extra` 1; no `agrees`, `unfollowed`, `differs` or `absent`.
  Every `doc` row is `on: is`, so no emulator owes a verdict on it.
- Closures over official lines: 3 `see-also`.

## Callees

None added or changed: the dictionary quotes DOSBox-X only through `lines` regions, which
the lister reads as list sections, so no call is owed to the callee table.

## Documents

None found and none missing. The official document is Ralf Brown's list (MEMORY.LST), already
in place at its pin; no datasheet was needed for this slice.
