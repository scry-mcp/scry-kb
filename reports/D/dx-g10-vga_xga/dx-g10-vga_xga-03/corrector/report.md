SLICE: `dx-g10-vga_xga-03`, lane `dx-g10-vga_xga`, dictionary `vga_xga`, emulator `dosbox-x`.

FIXED: 3

- `vga_xga:register:0xB2E8` row 3 (reader: over). The sentence stated unconditionally what lines 8481-8486 condition. Trimmed to: bits 31-0 are the comparison color; bit 9 of BEE8_EH set makes it 32-bit, cleared two 16-bit registers, and in 32 bpp the RSF flag selects the half. Every condition the lines give is now in the sentence.
- `vga_xga:register:0xE2E8` agrees dosbox-x 2 (reader: agrees-no). The `agrees` on line 2818 stood for more than row 2 says. Added an extra note (row 5) quoting 962-966, which shows `XGA_DrawWaitSub(mixmode, val>>16)` when the newline flag is clear on a 32-bit data width, so the upper half is covered by its own note.
- `vga_xga:register:0x83D4..0x83D5` row 1 (reader: over). The "new MMIO" context did not sit in the quoted line. Added quote 5283 ("Table 15-2 New MMIO Addresses") beside 5294, declared 5283 as a programming-model line in the dictionary's `official`, and added it to the entry's region.

KEPT: 0. Every reader complaint stood when read against its lines.

CHECK: `vga_xga` `rows check --partial` rc=0 (`official lines 648, owned by an entry 648, owned by none 0; TOTAL entries 52, items 957, open 0, faults 0`).

ALSO CHANGED: `vga_xga:register:0xB2E8` row 4 (the `differs` note the reader passed). Its sentence said "in 32 bpp all or a half by control1 bit 9", but line 1470 tests bit 4 (`control1 & 0x10`) for the half, while bit 9 (`0x200`) gives the full 32 bits. Rewritten to "in 32 bpp all with control1 bit 9, else a half by bit 4." The sweep of the slice's other `agrees`, `unfollowed` closures and negations found no other repetition of the reader's two slips (an unconditioned sentence, a verdict standing for more than its row).

QUESTIONS: none.