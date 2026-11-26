**SLICE** dx-bios-05 — dictionary `int1a`, entries `ibm-pc:call:0x1A/0xB1/0x0C` and `ibm-pc:call:0x1A/0xB1/0x0D`.

**FIXED** 4
- `0x0C` row 3 (`doc`): trimmed "AH is the status, 00h or 87h, of which 00h is successful." to "AH is the status, 00h or 87h." Line 8859 carries only the codes and the reference to table 00729, whose successful/error meanings sit at lines 24-30, outside this entry's region and shared by every PCI call of the dictionary; no quote of this entry can carry them.
- `0x0C` row 10 (`dosbox-x`, differs on row 3): "AH is always 00h; the 87h the document gives for a bad register never happens." became "AH is always 00h; the 87h of the status never happens." The cited whole case (3284-3289) shows SCF(false) and reg_ah=0x00 with no comparison; "for a bad register" was table 00729's text, not the cited lines.
- `0x0D` row 3 (`doc`): same trim; line 8876 is the same bare status line.
- `0x0D` row 10 (`dosbox-x`, differs on row 3): same rewrite; cited case 3290-3295 is identical in shape.

**KEPT** 0

**CHECK**
- int1a (whole dictionary, `rows check --partial`): rc=0 — 22 entries, 665 items, open 0, faults 0.

**ALSO CHANGED** none — the four edits are exactly the reader's four non-`ok` lines; every other row of the two entries was re-read and stands (row 9's "masked rather than checked" is backed by the whole case body, as the reader found).

**QUESTIONS** none. One finding outside the slice: entries `0x0A/0xB1/0x08`, `0x09`, `0x0A` and `0x0B` repeat the same slip (their status row says "of which 00h is successful" over lines 2478, 2497, 2516 and the 0x0B equivalent, which are bare status lines), and their differs note repeats "for a bad register". They belong to another slice of `int1a`, so I did not edit them.

Written in my folder: `corrections.tsv` (4 rows). Regenerated in the slice folder: `review-int1a.txt`. No commit, no callee change.