# Slice dx-d4-01, the dictionary `ports`

## Entries

- Written: 30 of the 30 keys of `entries.tsv` (29 written here; `0x22`, the Intel 82439TX
  power control register, was already in the dictionary from the pilot and still checks
  clean, so it was kept as it stood).
- Not written: none.
- Merged keys: none. Every listed key is a section of its own in the list, so no
  `merged.tsv` was written.
- Key spelling: the tool's canonical one (`0x00..0x1F`, `0x22`), which `rows check` holds;
  `entries.tsv` spells the same numbers with four digits (`0x0000..0x001F`).

## Rows

- 251 rows: 130 `doc`, 121 `dosbox-x`.
- `doc` rows by subject: 58 `is`, 29 `read`, 39 `write`, 1 `bits`, 3 `bit`.
- Verdicts on `doc` rows, by class: `place` 55, `absent` 32, `differs` 23, `extra` 11,
  and 23 `agrees` closures.
- Closures over official lines: 20 `see-also`.

## Coverage

- `rows check` (whole dictionary): exit 0, 643 items, 0 open, 0 faults.
- `rows check --partial`: exit 0.

## Review

- `opt-postwork-auditor` (sonnet) read the whole `rows review` and reported eight
  findings: five sentences that said more than their lines and three `agrees` whose
  cited lines stopped short of the effect. Every one was verified by reading the
  named lines and every one was fixed: the 82355 entry now quotes its two address
  range compare registers, the HP-HIL row says inputs 0-7, the PC radio row says eight
  pairs of ranges, the Olivetti bit-5 row keeps the model-byte-0 limit, the PIT row
  names only the mode port, the keyboard read verdict carries the `return`, and the PIC
  verdicts now cite the OCW2 arm and the ICW3 case.

## Callees

- None added and none changed. Every emulator region is a `lines` region of a source file,
  so the callee table is not consulted for these entries.

## Documents

- No datasheet was sought: the official source of this dictionary is Ralf Brown's
  interrupt list, which is already pinned (`rbil61:PORTS.A`).
- None found, none missing, no `NEEDS-OCR`.

## Times

- `times.tsv` holds the start and the end as `date +%s`, tab-separated. The start is the
  birth time of this session's own log (21:37:53), because the first `date +%s` was taken
  after reading the contract; the end is the last command of the slice.
