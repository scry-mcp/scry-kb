SLICE: mame-vid-01 (lane mame-vid)

FIXED: 28. All 28 non-`ok` lines of `reader.tsv` were fixed (18 `over`, 3 `vs`, 7 `agrees-no`). Details are in `corrector/corrections.tsv`.
- **Quotes widened (about half):** I widened a quote or added the missing line, and extended the entry's region where needed.
- **Sentences trimmed:** I cut a sentence to what its lines show in six places: device 102, R1 102, R2 102, R5 101, R7 101 and R10 101.
- **Class changed:** R2 103, R5 103 and R6 102 went from `extra` to `differs` on row 1. The row 1 `agrees` (1066, 1265, 1304-1305) moved into the `differs` sentence, because one row cannot carry two classes.
- **`agrees` rebuilt:** I added the missing lines to the `agrees` closures.
  - 1921-1924: the Color RAM address mask.
  - 887-896: `reg_num` masked by `m_reg_num_mask`.
  - 516-522 and 528-534: the conditions that tell the line interrupt from the VBLANK one.
  - 1410: `tile << 5` for R6.
  - 643-646 and 108-113: the 192/224/240-line tables for R10 `$FF`.

KEPT: 0. The reader was right in every case.

CHECK (`rows check --partial`):
- `sega315_5124-device`: exit 0
- `sega315_5124`: exit 0
- `sega315_5124-regs`: exit 0
- `sega315_5313-device`, `sega315_5313`: not run, because those dictionaries do not exist.

ALSO CHANGED (no reader refuted these):
- **`sega315_5124` 0x01 write, rows 10 and 11:** I added `agrees` places 879-880 and 798, the reads and writes of VRAM at `m_addr & 0x3fff`, so `m_addr` is shown to be the VRAM address. This is the same slip as the flagged Color RAM address one.
- **R5 103 and R6 102:** I added a quote of 1259 (the `else` that makes 1265 and 1304 mode 4 only).
- **R10 101:** I added quotes 602-605 and 676-679, so "first bottom border line" and "top border" are in the lines.
- **`sega315_5124` 0x01 write, row 13:** I removed the lone 896 closure, now redundant with 887-896.
- **R0/R1 rows 101:** I widened the quotes to mode-selection lines and added regions.
- **Other `agrees` and negations:** I re-read them and changed nothing else. The two the reader did not flag that stay open are `STATUS_VINT`, `STATUS_SPROVR` and `STATUS_SPRCOL` (status bits 7/6/5 on 0x01 read), and `sprite_collision` in R0 102, whose early `return` sits in 1368-1370.

QUESTIONS:
- The three 315-5313 entries (`sega315_5313-device` and the two data port entries of `sega315_5313`) were never written, because only a scan with no usable OCR exists. I could not correct or check them.
- The tool refuses a verdict over lines that hold only a local (`const u16 address = ...`, `reg_num = ...`). I had to cite them inside a longer range with an effect, which works but is indirect.