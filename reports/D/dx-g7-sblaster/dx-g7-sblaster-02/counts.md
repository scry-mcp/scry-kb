# Slice dx-g7-sblaster-02: counts

Dictionary `sblaster`, document Creative Labs Sound Blaster series hardware programming guide
(`SBHWPG.raw.txt`, class maker-guide, text layer), emulator DOSBox-X at its pin.

## Entries

Written: 7 of 7 listed.

- `sblaster:register:0x39` line-in volume R (SB16)
- `sblaster:register:0x3A` mic volume (SB16)
- `sblaster:register:0x3E` input mixer R switches
- `sblaster:register:0x40` input gain right (SB16)
- `sblaster:register:0x80` IRQ select
- `sblaster:register:0x81` DMA select
- `sblaster:register:0x82` IRQ status (read only)

Not written: none. No key was merged: each listed key has its own entry, so there is no
`merged.tsv`.

## Rows

| party | rows |
|---|---|
| doc | 23 |
| dosbox-x | 18 |

By subject: `is` 18, `write` 16, `read` 7.

## Verdicts on the doc rows

| class | count |
|---|---|
| `agrees` closures | 6 |
| `differs` notes | 2 |
| `absent` notes | 1 |
| `extra` notes | 15 |
| `unfollowed` | 0 |

The six `agrees`: 0x39 write, 0x3A write, 0x80 write and read, 0x81 write and read.

## Official lines

The dictionary declares 231 lines of `SBHWPG.raw.txt`; 230 are owned by an entry and 1 (`785`, a
section heading) is closed as `layout` in the header. This slice added the ranges `732-749`,
`785-799`, `800-826`, `1821`, `1822`, `1828`, `1831`, `1876`, `1894-1904`, `1905` and `1907-1909`.

## Callees

None added or changed. The decisions used are the ones already in `callees.json`:
`expand16to32 none:accessor`, `LOG none:log`.

## Documents

Found: `SBHWPG.raw.txt` is already in the package's document table and answers all seven keys.
Added: none. NEEDS-OCR: none for this slice. The ESS AudioDrive's data sheet is already listed
in `kb-groups/unreadable.txt`, which is why the ESS behaviour of 0x3E and 0x40 is a note of the
emulator.
