# dx-g10-vga_s3-02, dictionary vga_s3

## Entries

Written: 25 entries covering the 27 listed keys.

- Ranged: `0x4C..0x4D` (one datasheet paragraph for both) and `0x59..0x5A` (one
  paragraph for both). Each range holds both of its listed keys, so no line in
  `merged.tsv` is needed; no `merged.tsv` is written.
- Single: `0x4E` `0x4F` `0x50` `0x51` `0x52` `0x53` `0x55` `0x58` `0x5D` `0x5E`
  `0x63` `0x66` `0x67` `0x69` `0x6A` `0x6B` `0x08` `0x10` `0x11` `0x12` `0x13`
  `0x15` `0x17`.

Not written: none.

## Rows by party

| Party | Rows |
|---|---|
| `doc` | 130 |
| `dosbox-x` | 28 |

`doc` rows by subject: 42 `is`, 64 `write`, 24 `read`.

## Verdicts by class

| Class | Doc rows |
|---|---|
| `agrees` | 77 (81 closure places; one of them `nothing: true`, entry `0x17` row 2) |
| `differs` | 11 |
| `absent` | 0 |
| `unfollowed` | 0 |

The 11 `differs` verdicts: `0x4C..0x4D` read, `0x4E` read, `0x4F` read (a read
falls to the `default` arm and returns 00H); `0x50` row 4 (bits 5-4 set the XGA
colour mode, not the engine pixel length); `0x51` row 5 (CR43 still writes scan
length bit 8, so the disable is not applied); `0x59..0x5A` row 2 (no boundary
alignment, no reserved-bit masking); `0x08` row 2 (only 06H unlocks, other
xxxx0110b values do not); `0x10` and `0x12` row 2 (bits 7-5 taken as the PLL R
value); `0x69` row 3 and `0x6A` row 3 (the old CR31/CR35/CR51 fields still write
the bits the document says are ignored).

## Emulator notes

28 notes: 17 `extra`, 11 `differs`. No note is `absent` or `place`.

The audit named below found eight rows; all eight were verified against the
cited lines and fixed: four verdicts moved from `agrees` to `differs` (`0x08`
row 2, `0x51` row 5, `0x69` row 3, `0x6A` row 3), three sentences rewritten to
what their lines say (`0x50` row 6, `0x50` note 102, `0x63` row 4), and `0x17`
rebuilt (the document gives no read value, so the cyclic read is now an `extra`
note that names the SR8 unlock condition).

## Callees

Added one decision to `callees.json`:

- `dosbox-x:S3_UpdateXGAColorMode` = `open`. Its body is held as a region of
  entry `0x50`; the call from entry `0x67` stays inside that shared decision.

No existing decision was changed.

## Documents

Both captures were already in the document table and in the dictionary header:

- `DB02-C_S3_86C928_GUI_Accelerator_Sep92.raw.txt` (variant `86C928`).
- `DB014-B_Trio32_Trio64_Graphics_Accelerators_Mar1995.raw.txt` (variant `Trio64`).

Nothing was downloaded, nothing added to the table, no `NEEDS-OCR`. The 86C928
book does not describe CR63-CR6B or SR8-SR18; those entries rest on the Trio64
book and their rows carry `variant: Trio64`.

## Official ranges added to the header

- `DB02-C`: 4086-4091, 4092-4098, 4101-4107, 4117-4149, 4150-4171, 4174-4180,
  4181-4204, 4225-4257, 4309-4340, 4341-4360, 4383-4396, 4397-4412.
- `DB014-B`: 5619-5624, 5730-5742, 5743-5756, 5759-5774, 5775-5791, 5840-5895,
  5904-5909, 7755-7766, 7788-7802, 7803-7824, 7864-7877, 7878-7894, 7897-7903.

## Audit

One read-only audit (`opt-postwork-auditor`, model `sonnet`) over `rows review`
of the 25 entries, asked for a sentence that says more than its lines and for an
`agrees` whose lines do not show its row. Result: 8 findings, all verified by
reading the cited lines and the code, all fixed. Re-check after the fixes:
exit 0.
