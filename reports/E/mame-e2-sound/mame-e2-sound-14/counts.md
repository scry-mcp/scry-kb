# qsound: what this slice wrote

## Entries

Written: 7 of 7 listed.
- qsound:register:0x00:write
- qsound:register:0x01:write
- qsound:register:0x02:write
- qsound:register:0x93:write
- qsound:register:0xD9:write
- qsound:register:0xE2:write
- qsound:register:0xE3:write

Not written: none. No key was merged into a ranged entry, so `merged.tsv` is not written.

## Rows

By party: mame 15, doc 0 (the dictionary is `source: emulator`).
By class: `extra` 15; `differs`, `absent`, `place`, `agrees`, `unfollowed` 0.

## Closures

`decode` 6, all on the `switch (offset)` of the two `qsound_w` handlers
(qsound.cpp:149 in three entries, qsoundhle.cpp:195 in the same three).

## Callees added

- `mame:LOGCOMMAND` = `none:macro`
- `mame:set_cmd` = `open`
- `mame:set_input_line` = `writes`

None of the three was already in the table; no existing decision was changed.

## Documents

Found: none. Searched the five places; the results are in the dictionary's `searched`.
No document added to the table, no NEEDS-OCR (the chip has no scan to capture).
Entries rest on MAME's source alone.
