SLICE mame-vid-04 (lane mame-vid; dictionaries `sega315_5313-device`, `sega315_5313`, `sega315_5313-regs`, `sega315_5313-commands`)

FIXED: 54. These are all of the reader's non-`ok` rows, every one verdict `over`. In each, the reader was right, and the fix was a wider quote or a trimmed sentence.
- **Switch line:** the `switch (offset << 1)` line is now quoted, which fixes the "byte offsets" rows.
- **Bit and role from a macro:** the macro or comment line that carries the bit number or role is now quoted.
- **`vdp_address_inc`:** its body (lines 417-420) and the macro on line 128 are now quoted.
- **Omitted condition:** the enclosing `if`/`else` is now quoted, or the condition is now in the sentence. This covers `m_command_pending`, `m_use_cram` and `m_use_alt_timing`.
- **Four VC tables:** each is now quoted whole in two places. I checked them with a script: 262, 262, 313 and 313 entries, and the jumps are as the sentences say.
- **`0x18..0x1F` absence rows (101, 103):** the whole switch of `vdp_w` and the whole body of `vdp_r` are now quoted, so the absence is shown.
- **Sentences trimmed to what their lines show:** ports `0x00..0x03:write` 105, regs `0x10F` 101 and regs `0x101` 105. For example, "hands the word to the VRAM, CRAM or VSRAM write routine" replaces the claim about the stores.
- **PSG rows:** the "as the sound chip port" wording is gone; the rows now say `psg_w`.

KEPT: 0. I found no row where the reader was wrong.

CHECK: `rows check --partial` exits 0 for all four dictionaries.
- `sega315_5313-device`: rc=0
- `sega315_5313`: rc=0
- `sega315_5313-regs`: rc=0
- `sega315_5313-commands`: rc=0

The check was red (rc=1, 9 faults on `sega315_5313`, 1 on `-commands`) after my first edit round, so it does tell a good edit from a bad one. The faults were closures that overlapped the new quotes. I removed the 9 `decode` closures in `sega315_5313`. In `-commands` I split the quote of `0x80..0xBF` row 101 around the comment line 826 (`dead` closure).

ALSO CHANGED: 13 rows no reader refuted, each with its code line in `corrector/corrections.tsv`.
- **Early return not mentioned:**
  - The VSRAM loop returns early at line 768, before the register stores. Commands `0x00..0x7F` row 105 was rewritten to say so.
  - Regs `0x113` 103, `0x115` 103, `0x116` 103 and `0x117` 104 now carry "unless a VSRAM transfer returns early".
  - Commands `0x00..0x7F` row 112 now says "is 0x80 or more" instead of "reaches 0x80", to match the `>=` test.
- **Quote too narrow:**
  - Regs `0x200` row 103: "bit 13 of the control word" rests on line 876, now quoted.
  - Ports `0x04..0x07:write` row 109: "after the second word" needs the `if (m_command_pending)` line, now quoted.
- **Negations with no whole body behind them:**
  - Regs `0x106`, `0x108`, `0x109` and `0x10E` row 101 said a register "appears only as the comment". They now state what the neighbouring lines show: the comment sits between two macros.
  - Regs `0x100` row 103 said "without drawing planes or sprites". It now says it returns before the plane table bases are read.

QUESTIONS: none.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-vid/mame-vid-04/`:
- `corrector/corrections.tsv`
- `review-sega315_5313-device.txt`
- `review-sega315_5313.txt`
- `review-sega315_5313-regs.txt`
- `review-sega315_5313-commands.txt`

The `review-*` files are regenerated. I did not touch the callee table, and no commit was made.