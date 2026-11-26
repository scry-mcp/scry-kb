# Slice dx-d4-06 — counts

Dictionary touched: `ports` (`/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d4/pkg/knowledge_rows/ports.json`).
Its official source is Ralf Brown's list, file `PORTS.B`, already pinned by the tool; no document was
looked for or added.

## Entries

- Written: 30 of 30.
  `0x2C0..0x2DF`, `0x2C0..0x2CF`, `0x2C6..0x2C9`, `0x2D0..0x2DA`, `0x2E0..0x2E8`, `0x2E0..0x2EF`,
  `0x2E8`, `0x2E8..0x2E9`, `0x2E8..0x2EF`, `0x2EA`, `0x2EB`, `0x2EC`, `0x2F0..0x2F8`, `0x2F8..0x2FF`,
  `0x300`, `0x300..0x301`, `0x300..0x303`, `0x300..0x30F`, `0x300..0x31F`, `0x30C..0x30F`,
  `0x310..0x311`, `0x310..0x31F`, `0x320..0x321`, `0x320..0x323`, `0x324..0x327`, `0x328..0x32B`,
  `0x32B`, `0x32C`, `0x32C..0x32F`, `0x330..0x331`.
- Not written: none.
- Merged keys: none. Every listed key is its own entry; no listed key is covered by another's range.

## Rows

- 168 rows, 396 quotes.
- By party: `doc` 62, `dosbox-x` 106.
- `doc` rows by subject: `is` 58, `read` 1, `write` 1, `bits 7-0` 1, `bits 7-6` 1.
- Emulator notes by class: `place` 57, `extra` 46, `differs` 2, `absent` 1.
- Closures on the document's lines: `see-also` 5, `layout` 2.
- Verdict closures: `agrees` 1 (entry `0x330..0x331`, row 4, on `MPU401_ReadStatus`).

## Callees

None added or changed. The slice's verdicts rest on lines of `iohandler.cpp`, `mpu401.cpp`,
`serialport.cpp`, `parport.cpp`, `ne2000.cpp` and the reference configuration, none of which the
check needed followed as a callee.

## Documents

None found, none added. The port entries rest on the list, which `rows` already holds
(`rbil61:PORTS.B`). No `NEEDS-OCR`, no capture.

## The audit

One read-only pass (`opt-postwork-auditor`, sonnet) over `rows review` of the 30 entries. Ten
findings; all ten verified against the quoted lines and fixed:

1. `0x2EB` row 2 gave 02EBh where its line gives 032Bh (the two GI1904 sections list each other).
2. `0x330..0x331` row 7 wrote `35h-39h` for the commands 35h, 38h and 39h.
3. Same entry, row 10 wrote `E0h-E7h` for E0h, E4h, E6h and E7h, and lost the list's `???`.
4. `0x310..0x311` and `0x320..0x321` moved "occasionally" onto their own address.
5. The write note said "it reaches IO_WriteBlocked" while citing only the empty body.
6. `0x2C0..0x2CF` said "registers" and named 03C0h, neither in its quote.
7. `0x2C6..0x2C9` gave 03C9h, a range end its lines do not give.
8. `0x2E0..0x2EF` said "adapter 0", which belongs to the 02E1h line.
9. `0x2F8..0x2FF` row 6 needed serial2's default base, now quoted from `serialport.h`.
10. `0x300..0x31F` row 2 needed the `ne2000` key, now quoted.

One finding of the audit's own class 2 (an `agrees` whose lines do not show its row): none.
