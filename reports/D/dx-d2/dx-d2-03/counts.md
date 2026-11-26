# dx-d2-03, vectors 0x2C to 0x3F

## Entries

Written: 20, one per key, no ranged key and no merged key.

0x2C 0x2D 0x2E 0x2F 0x30 0x31 0x32 0x33 0x34 0x35 0x36 0x37 0x38 0x39 0x3A 0x3B 0x3C 0x3D 0x3E 0x3F

Not written: none.

## Rows of the twenty entries

- `doc` rows: 48 (37 `is`, 11 `does`).
- dosbox-x rows: 25 (18 `place`, 4 `differs`, 3 `absent`).
- Total rows: 73.

## Verdicts on the eleven `does` rows

- Closures `agrees`: 4 (0x2C, and 0x2E three times).
- Notes `differs`: 4 (0x2D, 0x2E, 0x30, 0x33).
- Notes `absent`: 3 (0x32, 0x3C, 0x3E).

One further `agrees` closes the `is` row of 0x31: the vector 31h overwrite the list states is exactly
what the five-byte far jump does.

## Official lines closed without a row

- `version` (another product): 6 closures (RM386, 4DOS-free Logitech lines, Direct Access).
- `see-also`: 13 closures.
- Nothing left unclaimed: `rows check` on the whole dictionary reports open 0, faults 0.

## Callees

None added, none changed. Every emulator region of the slice is a section of `lines`, so no
call inside it is owed a decision.

## Documents

- The official document is Ralf Brown's Interrupt List, already in the table; nothing downloaded.
- No datasheet needed: the slice is vectors, not a chip.
- No document added to the table, none missing, no `NEEDS-OCR`.

## Findings of the audit, and what was done

Twelve findings, all verified by reading the pinned lines. All twelve were fixed:

- 0x2E row 6: "changes only AX, CS:IP and SS:SP" was false; DOSBox-X's own shell commands
  change registers too. The sentence now says what the handler does and leaves the rest to the
  command.
- 0x33 row 4: the "in graphics mode" condition is back in the sentence.
- 0x3C row 3: the list's "appears to be encoded as" hedge is back.
- 0x32 row 3, 0x3C row 4, 0x3E row 3: a negation the cited body did not show was dropped.
- 0x2E row 6, 0x33 row 5: the quotes now reach the closing brace of the branch they claim.
- 0x30 row 2: the `agrees` was wrong. Under its default CP/M mode DOSBox-X writes a far CALL
  at PSP:0005 (0x9A), not the far JMP the list describes, and the jump sits at the target; the
  row is now a `differs`.
- 0x30 row 3 and 0x31 row 2: the quotes now include the far jump itself and the destructor that
  restores the vectors.
- 0x33 row 6: the enabling test is the `int33` setting, quoted, not "the mouse".
- 0x2C agrees: the loop header is now in the closure.

## Note on the shape

- 0x2F, 0x31 and 0x33 are vectors whose API has a dictionary in another lane folder (int2f,
  int31, int33), outside `dx-d2/pkg/knowledge_rows`. An `elsewhere` owner lives in the same
  folder only, so these entries state the vector and not the API behind it.
- 0x34 to 0x3B share one shape: the list's five-line floating point section, one `is` row for the
  opcode, one for the emulators that use it, and a `place` note for DOSBox-X's default callback.
