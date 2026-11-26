# dx-g10-vga_xga-05 counts

Dictionary `vga_xga` (pkg/knowledge_rows). Emulator: dosbox-x. Official documents: the three S3
datasheet captures already in the lane's table (Trio64, Trio64V+, ViRGE); none found, none
missing, no NEEDS-OCR.

## Entries written

11 new entries, plus 3 existing entries extended:

- 0x00..0x7FFF image transfer port (with 0xD000..0xEFFF merged into it)
- 0xA100..0xA1BF color pattern data
- 0x8504 subsystem control (write)
- 0x8504:read subsystem status (with listed key 0x8505 merged into it)
- 0x8505 is merged into 0x8504:read: the status register is one 16-bit register at 8504H and
  8505H is its upper byte.
- 0x850C advanced function control
- 0x8590 command DMA base
- 0x8594 command DMA write pointer
- 0x8598 command DMA read pointer
- 0x859C command DMA enable
- 0xAD7C polygon y count
- 0x83DA input status 1 mapped into the MMIO window
- 0xBEE8 indexed register select: the read half added (read register data at 9010-9016 and the
  read index table at 9150-9167 of the Trio64V+ capture, the XGA_Read_Multifunc body and its
  parent closures). Written for the multifunction select keys.
- 0x8118 drawing command: a note for the 9AE9 byte read while the image transfer port waits.
- 0x81EC streams FIFO and RAS: a note for the raw copy of the 8180-81FF writes.

All 28 listed keys are written or merged; `slice_complete.py` exits 0.

Merged keys (merged.tsv): 0xD000..0xEFFF into 0x00..0x7FFF; 0xA400, 0xA800 and 0xAC00 into
0xA500 (the group base addresses are the drawing sets whose command set the entry documents and
whose auto-execute the entry's AE row covers); 0x8180..0x81FF into 0x81EC (the block is already
written register by register in 32 entries of earlier slices); the multifunction select keys
0x00-0x04, 0x0A, 0x0D-0x0F and the read selects 0x05, 0x06 into 0xBEE8; 0x9AE9 into 0x8118;
0x8505 into 0x8504.

## Rows by party

Rows I authored: 82.

- doc: 59
- dosbox-x: 23

## Verdicts by class

- `agrees` closures: 20
- `unfollowed` closures: 2
- `structure` closures: 27
- `parent` closures: 8
- notes: differs 7, extra 14, absent 2

## Callees added

- dosbox-x:XGA_ViRGE_CommandDMA engine (added to the header's engine list)
- dosbox-x:XGA_ViRGE_SubsysControl open
- dosbox-x:XGA_Read_Multifunc open
- dosbox-x:VGA_StartUpdateLFB writes
- dosbox-x:S3D_Write engine (header list)
- dosbox-x:S3D_Reset engine (header list)
- dosbox-x:vga_read_p3da engine (header list)
- dosbox-x:GCC_UNLIKELY none:macro

## Documents

The three S3 captures were already in the lane's table and in `~/.local/state/scry/documents/`.
None added, none missing, no NEEDS-OCR. The header's `official` ranges gained the ViRGE and
Trio64V+ line ranges this slice quotes, and `covers` now names the whole reach of the dictionary.

## Notes on the shape

- The ViRGE 2D engine registers (A100..AD7C), the command DMA registers and the status
  registers are reached through the 64K MMIO window at A0000H; DOSBox-X hands the window's
  offset to XGA_Write/XGA_Read, so the keys are the offsets.
- The read cases of XGA_Read are `if (...) return x; else return y;` branches that the lister
  cannot end at the case label, so the read behaviour is cited in notes, or in a `lines`
  region where an `agrees` was needed (8504:read, 850C, the color pattern block).

## Audit

One read-only pass (`opt-postwork-auditor`, sonnet) over `rows review` of the 14 entries. Two
norm-2 findings, both verified by reading the cited lines and both fixed:

- 0x81EC row 10 cited line 3208 for the 81ECH seed; the seed is at 3221 (3208 is the truecolor
  setup). The note now cites 3221.
- 0x850C row 11 cited the 8504 read (3133-3135, sixteen slots) for an eight-slot claim that
  belongs to 3154. The note now cites 3154 and says only what that line shows.

No norm-1 finding (a sentence saying more than its datasheet lines).
