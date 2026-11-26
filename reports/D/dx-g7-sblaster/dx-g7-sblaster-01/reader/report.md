SLICE dx-g7-sblaster-01 (sblaster)

Rows read: 105. Closures read: 94 (24 `agrees`/`unfollowed`, 70 `closed`).
Verdicts: ok 182, over 8, vs 2, agrees-no 6, wrong 1.

Every line that is not `ok`:

- sblaster:register:0x02 — agrees dosbox-x 2 — agrees-no — 2770 takes `(val&0xf)|(val<<4)`, a 4-bit field, not the row's 3 bits: a write of 0x07 reaches 15 of 31, so 0 to 7 does not span -46..0 dB; nothing cited shows 3 bits (macro 401-403 masks 0xf0/0x0f).
- sblaster:register:0x04 — agrees dosbox-x 3 — agrees-no — 3319-3321 also clear `ess_id_str_pos` when the index is 0x40 on an ESS; the cited lines do more than row 3 says, so an extra note is owed for that reset or the verdict cites only 3317-3318.
- sblaster:register:0x08 — agrees dosbox-x 2 — agrees-no — 2785 stores `(val&0xf)|(val<<4)`, 4 bits per channel, not the row's 3 bits: a write of 0x07 reaches 15 of 31 (macro 401-403 masks 0xf0/0x0f), so 0 to 7 does not span -46..0 dB.
- sblaster:register:0x0A — agrees dosbox-x 3 — agrees-no — the cited body also repeats `dsp.out.lastval` when the buffer is empty (1352-1359), a read behaviour row 3 does not say; an extra note is owed for it or the agrees is refuted.
- sblaster:register:0x0C — 2 — over — the quote names the Write-Buffer Status port only; that it is 2xCh read and that bit 7 clear means empty come from 634-639, not from 702-707 (true around: SBHWPG.raw.txt:634-639)
- sblaster:register:0x0E — 3 — over — 757-762 name the Read-Buffer Status port and the acknowledgment; that the port is 2xEh and that a read performs it comes from 640-645 and 750-751, not from the quote (true around: SBHWPG.raw.txt:640-645, 750-751)
- sblaster:register:0x0E — closed unseen sblaster.cpp 3234-3237 — wrong — the reason says no register behaviour, but 3236 does `dsp.out.used++`, the count bit 7 of this same port reports, so the two-game hack is program-visible.
- sblaster:register:0x22 — 2 — over — 1748-1749 say 3 bits per channel, 0 to 7, about 4 dB steps; the sense is right, but listed here for its verdict below.
- sblaster:register:0x22 — 4 — over — 1936-1937 show the reset body only; that a write to register 0x00 reaches it is case 0x00 at 2765-2766, not cited (true around: dosbox-x:src/hardware/sblaster.cpp:2765-2766)
- sblaster:register:0x22 — agrees dosbox-x 2 — agrees-no — 2823 stores a 4-bit nibble per channel (macro 401-403 masks 0xf0/0x0f), not the row's 3 bits: a write of 0x7F reaches 15 of 31, so 0 to 7 does not span -46..0 dB.
- sblaster:register:0x26 — 2 — over — 1747 only names the register; that a write sets the fields is step 2 of the sequence at 1564-1566, not quoted (true around: SBHWPG.raw.txt:1564-1566)
- sblaster:register:0x28 — agrees dosbox-x 2 — agrees-no — 2831 stores a 4-bit nibble per channel (macro 401-403 masks 0xf0/0x0f), not the row's 3 bits: a write of 0x7F reaches 15 of 31, so 0 to 7 does not span -46..0 dB.
- sblaster:register:0x2E — 2 — over — 1752 only names the register; the write that sets its fields is step 2 at 1564-1566, not quoted (true around: SBHWPG.raw.txt:1564-1566)
- sblaster:register:0x2E — 3 — vs — 2835 stores both fields and 3039 reads them back, which is what row 2 says a write does; only the missing volume update departs, and row 2 claims no audible change, so this differs shows no difference.
- sblaster:register:0x32..0x33 — 2 — over — 1869 only names the registers; that a write sets the fields is step 2 at 1564-1566, not quoted (true around: SBHWPG.raw.txt:1564-1566)
- sblaster:register:0x34..0x35 — 2 — over — 1870 only names the registers; the write is step 2 at 1564-1566, not quoted (true around: SBHWPG.raw.txt:1564-1566)
- sblaster:register:0x38 — 2 — over — 1875 only names the registers; that a write sets the field is step 2 at 1564-1566, not quoted (true around: SBHWPG.raw.txt:1564-1566)
- sblaster:register:0x38 — 3 — vs — 2901-2902 store `lin[0]` and 3078 reads it back, which is what row 2 says; only the missing mixer update departs, and row 2 claims no audible change, so this differs shows no difference.

One correction to the list above: `sblaster:register:0x22` row 2 is `ok` in the file; the only 0x22 rows that are not `ok` are row 4 (`over`) and its agrees (the line to drop is the one starting "sblaster:register:0x22 — 2 — over").