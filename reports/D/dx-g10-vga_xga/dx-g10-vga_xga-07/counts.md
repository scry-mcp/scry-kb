# dx-g10-vga_xga-07 — counts

Dictionary: `vga_xga` (register), `pkg/knowledge_rows/vga_xga.json`. Emulator: dosbox-x.
Documents: the three S3 captures already in the lane's table (Trio64, Trio64V+, ViRGE); none
found, none added, no NEEDS-OCR. The 86C928 book already in `documents/` was consulted for
E2E0H and is not in any table.

## Entries

Listed keys: 14. Written: 14 entries holding 14 keys; none merged into another entry
(`merged.tsv` is not written). The keys are the upper-byte I/O ports of the enhanced command
registers, the two bytes of the short stroke port, and two ports DOSBox-X wires to the image
transfer path:

- upper bytes: 0x86E9 (CUR_X), 0x8EE9 (DESTX_DIASTP), 0x92E9 (ERR_TERM), 0x96E9
  (MAJ_AXIS_PCNT), 0xA6E9 (FRGD_COLOR), 0xAAE9 (WRT_MASK), 0xAEE9 (RD_MASK), 0xB2E9
  (COLOR_CMP), 0xBAE9 (FRGD_MIX), 0xBEE9 (the BEE8H port);
- 0x9EE8 and 0x9EE9, the two bytes of SHORT_STROKE (no entry held this register before);
- 0xE2EA (PIX_TRANS_EXT) and 0xE2E0 (no document; `source: emulator`).

Not written: none.

## Rows

- `doc` rows: 37 — 15 `is`, 9 `read`, 13 `write`.
- dosbox-x notes: 26 — 1 `is`, 11 `read`, 14 `write`; by class 10 `differs`, 12 `absent`,
  4 `extra` (three in the E2E0 entry, which has no official document, and one for the reserved
  byte of BAE9).
- Quotes: 100.
- Closures: 42 `structure` (the installing lines, the default case of `XGA_Write` and the
  default case of `XGA_Read` for every entry). No `agrees`: every doc row whose subject is not
  `is` is answered by a note, because DOSBox-X has no case for any of these ports.

## Verdicts

22 doc rows owe a verdict; 10 `differs` (a byte read returns 0FFH, the low byte of the
0FFFFFFFFH the default branch returns; 0xE2EA feeds the image transfer port on a ViRGE) and
12 `absent` (a byte write is logged and stores nothing).

## Callees

None added, none changed.

## Header changes

- `official` ranges gained the lines this slice claims, and no existing range was changed:
  S3-Trio64 8109-8111, 8118, 8122, 8520-8525, 8527-8532 and 8690-8694; S3-Trio64VPlus
  5846-5853, 8538, 8666-8667, 8669-8675, 8704-8705, 8707, 8712-8715, 8717-8721, 8846-8850,
  8855-8856, 8858, 8860-8861, 8866-8873, 8875, 8895-8896, 8905-8907, 8914-8915, 8921-8926,
  8931-8932, 8938-8940, 8944-8946, 8952-8953, 8962-8964, 8969-8971 and 9009.
- `covers` names the fourteen ports.

## Shape notes

- The datasheet states no byte address for the E9 halves: its Enhanced Commands sections give
  each register as a 16-bit word at its even address. The doc rows therefore state the
  register and the content of its bits 15-8, and the odd-port address appears only in the
  emulator's notes, anchored on the `IO_RegisterWriteHandler` line the entry closes as
  `structure`. SHORT_STROKE is the exception: its functional description (5846-5853) states
  the low byte and the high byte, and 0x9EE9 quotes it.
- Where the section of a register was already owned by the entry of its even address (0x8EE9,
  0xB2E9, 0xBEE9), the row quotes the same register's section in the other Trio manual, which
  no entry owned: a line belongs to one entry, and the two books describe the same register.
- 0xE2E0 appears in none of the S3 manuals captured or in the 86C928 book; its entry is
  `source: emulator` with `searched` filled, and its three rows are `extra` notes of DOSBox-X.
