# dx-d4-08, the port entries 0390h-03FFh of the `ports` dictionary

## Entries

- Written: 30 of 30. `0x390..0x397`, `0x390..0x39F`, `0x398..0x399`, `0x3A0..0x3AC`,
  `0x3A0..0x3AF`, `0x3AB`, `0x3AC`, `0x3B0..0x3BF`, `0x3BC..0x3BF`, `0x3BF`,
  `0x3C0..0x3C1`, `0x3C0..0x3C7`, `0x3C2..0x3CF`, `0x3C4..0x3C5`, `0x3C6..0x3C9`,
  `0x3CA..0x3CD`, `0x3CE..0x3CF`, `0x3D0..0x3D3`, `0x3D4..0x3D5`, `0x3D6..0x3D7`,
  `0x3D8..0x3DF`, `0x3E0..0x3E1`, `0x3E0..0x3E7`, `0x3E2..0x3E3`, `0x3E8..0x3EF`,
  `0x3EB`, `0x3EC`, `0x3F0..0x3F7`, `0x3F0..0x3F1`, `0x3F8..0x3FF`.
- Not written: none.
- Merged lines: none (no `merged.tsv`; every listed key is its own section of the list, and no
  section covers two listed keys).

## Rows

- 312 rows: 202 `doc` (Ralf Brown's PORTS.B), 110 `dosbox-x` notes.
- Notes by `vs`: 90 `place`, 9 `differs`, 11 `absent`. No `extra`, no `agrees` closures.
- Doc rows by subject: 184 `is`, 7 `read`, 11 `write`.
- Quotes: 573, every one at the pin and stamped by the tool, none typed.
- Coverage: 11 entries close header, Range and SeeAlso lines with `closed` entries (layout,
  see-also, and one `version` for the EISA address note inside the serial section).

## Verdicts

Every non-`is` doc row carries one verdict class:

- `differs` (9): the 03E0h/03E2h CardBus data reads, 03E3h, the 03C3h read, the 03D1h/03D3h
  read, the 03D7h read, the 03F0h/03F1h status reads at the floppy controller (PS/2 only),
  and the RZ1000 03F1h read.
- `absent` (11): the writes at 0398h-0399h, 03E0h-03E3h, 03C3h, 03D0h/03D2h,
  03D1h/03D3h, 03D6h/03D7h and the RZ1000 03F0h/03F1h.

## Callees

None added or changed. Every emulator note quotes the DOSBox-X handler code directly, and no
emulator region is declared, so `cover` owes no callee item.

## Documents

The official document is Ralf Brown's list, already in the pinned corpus
(`rbil61:PORTS.B`). No datasheet was needed, none was downloaded, none is missing, no
`NEEDS-OCR`.

## The emulator's map, as written

- The default machine is `svga_s3`. Its VGA handlers answer 03C0h-03C1h, 03C2h, 03C4h-03C9h,
  03CAh, 03CCh, 03CEh-03CFh; 03D4h-03D5h and the 03DAh status read are installed by a write of
  03C2h that selects the color base, and 03B4h-03B5h by one that selects the mono base.
- 03F0h-03F7h are the floppy controller, 03F8h-03FFh COM1 (serial1 defaults to `dummy` at
  03F8h), and 0378h the parallel port. The ports of this slice outside those paths reach
  `IO_ReadBlocked` (0FFh) and `IO_WriteBlocked` (nothing).
- Conditional paths stated in the entries: machine `mda`/`hercules` answers 03B0h-03BFh;
  machine `cga`/`pcjr`/`tandy`/`olivetti`/`3270pc` answers the 03D0h-03D7h mirrors and the
  03D8h-03D9h writes; the parallel port sits at 03BCh only when its base is configured there.
