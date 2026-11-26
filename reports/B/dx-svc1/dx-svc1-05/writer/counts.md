# Counts — slice dx-svc1-05 (INT 31h, AX=0604h..0E01h)

## Entries

- Written: 21 of 21.
- Keys: 0x31/0x06/0x04, 0x31/0x07/0x02, 0x31/0x07/0x03, 0x31/0x08/0x00, 0x31/0x08/0x01,
  0x31/0x09/0x00, 0x31/0x09/0x01, 0x31/0x09/0x02, 0x31/0x0A/0x00, 0x31/0x0B/0x00,
  0x31/0x0B/0x01, 0x31/0x0B/0x02, 0x31/0x0B/0x03, 0x31/0x0C/0x00, 0x31/0x0C/0x01,
  0x31/0x0D/0x00, 0x31/0x0D/0x01, 0x31/0x0D/0x02, 0x31/0x0D/0x03, 0x31/0x0E/0x00,
  0x31/0x0E/0x01.
- Not written: none.

## Rows by party

| Party | Rows |
|---|---|
| doc (`is` 49, `in` 24, `out` 24, `does` 6) | 103 |
| dosbox-x (`in` 24, `out` 24, `does` 6, `place` 21) | 75 |
| **Total** | **178** |

Quotes: 178 (one per row).

## Verdicts by class (dosbox-x notes)

| Class | Notes |
|---|---|
| `absent` | 53 |
| `differs` | 1 (0x31/0x0C/0x01, row 10: the call documents that it never returns, and the stub returns normally) |
| `place` | 21 |
| `extra` | 0 |
| `agrees` closures | 0 |

Every emulator note except the one `differs` is `absent` over the whole body of
`default_handler` (dosbox-x:src/cpu/callback.cpp 197-200), which logs the interrupt and
returns `CBRET_NONE`. DOSBox-X has no INT 31h case in its BIOS: the vector is installed to
`call_default` for the first 0x60 vectors.

## Closures over the official regions

`key` 21, `see-also` 20, `version` 4, `layout` 0, `elsewhere` 0, `structure` 21 (the stub
body, one per entry).

## Callees

None added, none changed. The only call in the cited bodies is `LOG`, already decided
`none:log` in `callees.json`.

## Documents

- The dictionary was already `source: official` against Ralf Brown's list (`rbil61`), which
  is in the document table. No new document was needed, so none was found or added.
- `NEEDS-OCR`: none.
