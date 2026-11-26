# Slice dx-d4-02, the dictionary `ports`

## Entries

- Written: 30 of the 30 keys of `entries.tsv`, ports 0072h-00E2h.
- Not written: none.
- Merged keys: none. Every listed key is a section of its own in the list, so no `merged.tsv`
  was written.
- Key spelling: the tool's canonical one (`0x72`, `0x80..0x8F`), which `rows check` holds;
  `entries.tsv` spells the same numbers with four digits (`0x0072`).

## Rows

- 208 rows: 89 `doc`, 119 `dosbox-x`.
- `doc` rows by subject: 41 `is`, 25 `read`, 23 `write`.
- Notes by class: 52 `place`, 24 `differs`, 23 `extra`, 20 `absent`.
- Verdict closures: 18 `agrees`, 2 `structure`; 18 official lines closed `see-also`.

## Coverage

- `rows check --partial` (whole dictionary): exit 0, 1218 items, 0 open, 0 faults.

## Review

- `opt-postwork-auditor` (sonnet) read the whole `rows review` and reported four findings,
  every one verified by reading the named lines and every one fixed:
  - the 00A0h XT NMI-mask notes said PIC 2 always answers it; the install lines sit inside
    `if (enable_slave_pic)`, so the notes now name that condition and record the other branch:
    `pc_xt_nmi_write` sets the NMI gate from bit 7, and a read has no handler and gives 0xFF;
  - the 00E0h-00E7h Microchannel rows said "00E3h-00E7h" and "00E0h-00E7h", but the block has
    no 00E6h and 00E2h is the S3 I2C port; the rows now enumerate the listed ports;
  - the 00C0h SN746496 notes claimed the second DMA controller unconditionally; PCjr mode
    disables both DMA controllers and its Tandy sound installs SN76496Write at 00C0h, so the
    notes now state both machines and cite `tandy_sound.cpp`;
  - the 0080h read note now names `enable dma extra page registers`, the condition its quoted
    lines sit in.
  No `agrees` was reported as unproved.

## Callees

- None added and none changed. A temporary `On_Software_CPU_Reset = engine` decision was
  written for an `unfollowed` closure and reverted when that region proved to be a plain line
  region the lister reads as a list; `callees.json` is as it was.

## Documents

- The official document is Ralf Brown's list, already in the tool: nothing found, added, or
  missing, and no `NEEDS-OCR`.
