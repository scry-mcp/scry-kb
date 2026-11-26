# Slice dx-d4-04, the dictionary `ports`

## Entries

- Written: 30 of the 30 keys of `entries.tsv`, ports 0170h-0237h.
- Not written: none.
- Merged keys: none. Every listed key is a section of its own in the list, so no `merged.tsv`
  was written. Two of the keys carry two or three list sections of the same range (0170h-017Fh
  has the Xirlink, Future Domain and Quantum entries; 01E8h-01EFh has Headland and the
  tertiary EIDE; 0220h-022Fh has the Sound Blaster PRO 2.0 and 4.0), and each is one entry
  whose region holds all of its sections.
- Key spelling: the tool's canonical one (`0x170..0x176`), which `rows check` holds;
  `entries.tsv` spells the same numbers with four digits (`0x0170..0x0176`).

## Rows

- 222 rows: 109 `doc`, 113 `dosbox-x`.
- `doc` rows by subject: 97 `is`, 9 `read`, 3 `write`.
- Notes by class: 50 `extra`, 56 `place`, 6 `differs`, 1 `absent`.
- Verdict closures: 14 `agrees`; official lines closed `see-also` 31, `layout` 3, `key` 1.

## Coverage

- `rows check --partial` (whole dictionary, 120 entries): exit 0, 3016 items, 0 open, 0 faults.

## What the emulator does at this slice's ports

- The two IDE controllers answer 0170h-0177h and 01F0h-01F7h (`ide.cpp`), so the OPTi
  "Vendetta" register files at 0170h-0176h and 01F0h-01F6h are answered by IDE registers
  instead, and the HDC entries get their verdicts from the IDE handlers.
- The joystick answers 0201h (`joystick.cpp`) and the OPL device answers 0220h-0223h and
  0228h-0229h (`adlib.cpp`); the Sound Blaster answers sbbase+4h to +0Fh (`sblaster.cpp`).
- The ATI extended index/data pair at 01CEh-01CFh answers only with `machine=ati`
  (`vga_ati.cpp`).
- Everything else in the slice (SCSI adapters, radio cards, chipset control ports, EMS page
  registers, scanners, Adaptec, Digidesign, Sunshine) has no handler: a read reaches
  `IO_ReadBlocked` and gives 0FFh, a write reaches `IO_WriteBlocked`.

## Review

- `opt-postwork-auditor` (sonnet) read the whole `rows review` of the 30 entries and reported
  two findings, both verified and both fixed:
  - the ATI 01CEh-01CFh extra note said "on every other machine neither port has a handler"
    while citing only the generic blocked path; it now cites `SVGA_Setup_Driver`'s
    `case SVGA_ATI`, which is what restricts the pair to `machine=ati`, and its write
    counterpart cites `IO_WriteSlowPath` too;
  - the two CoZet entries' `agrees` on the FFh readout cited only `IO_ReadBlocked` (all ones),
    not the byte truncation; each now also closes `IO_ReadB` 526-537, whose `return retval`
    hands back the byte.

## Callees

- None added and none changed; `callees.json` is as it was.

## Documents

- The official document is Ralf Brown's list, already in the tool: nothing found, added, or
  missing, and no `NEEDS-OCR`.
