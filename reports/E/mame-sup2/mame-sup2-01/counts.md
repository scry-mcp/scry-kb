# Slice mame-sup2-01 counts

## Entries
- Written: 22 of 22 (upd1990a-device 1, upd1990a 10, upd1990a-commands 11).
- Not written: none.
- Ids: chip:device:upd1990a; upd1990a:register:0x00..0x09; upd1990a:command:0x00..0x0A.

## Rows by party
| dictionary | doc | mame |
|---|---|---|
| upd1990a-device | 24 | 4 |
| upd1990a | 29 | 8 |
| upd1990a-commands | 49 | 3 |
| total | 102 | 15 |

## Verdicts
Notes of MAME by class: differs 5, extra 10, absent 0.

MAME verdict closures by class (a row owes one class): agrees 30 (2 of them `nothing`: the CS gates of STB and CLK), unfollowed 21, differs-note rows 5 (above).

Other closures of MAME code: structure 36, decode 8, build 8, key 1.

## Callees added to callees.json (all new keys, no existing decision changed)
adjust, enable, remaining, set_time, advance_seconds, timer_alloc, clock_tick, tp_tick, data_out_tick, test_tick: engine.
LOG: none:log. from_hz, from_ticks, as_ticks, bcd_to_integer, convert_to_bcd, is_serial_mode: none:accessor.
m_write_data, m_write_tp: writes. get_data_out: shared:chip:device:upd1990a.
Header `engine` of each dictionary lists the engine names its code calls.

## Documents
- Found and added: uPD4990A.raw.txt (NEC uPD4990A data sheet IC-1755, hosted by Renesas, text layer, class maker-datasheet; PDF and capture in ~/.local/state/scry/documents/).
- Missing: the uPD1990AC data sheet itself. Only scans listed at datasheetarchive.com and alldatasheet.com, whose files are behind 403 or script pages; not fetched. The 4990A sheet says its 3-bit mode operates as the existing uPD1990AC outside test mode.
- NEEDS-OCR: none requested (no scan was reached).

## Owed to the next slice (mame-sup2-02, same dictionary upd1990a-commands)
`rows check` of upd1990a-commands without --partial lists 26 official lines no entry holds: the table rows and headings of commands 0x0B..0x0F (lines 341, 358-362, 428-446). Their entries are 0x0B (60 s interval), 0x0C (flag reset), 0x0D (interval run), 0x0E (interval stop), 0x0F (test mode set). The header `official` range of that dictionary is 329-446 plus 491-493; lines 447-476 and 479-494 are held by the device dictionary or left out.
