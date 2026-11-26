SLICE mame-snd3-05 (dictionary ym2610, 22 entries, `0x70..0x7F` through `0x160..0x16F`)

Rows read: 88 (62 `doc`, 26 MAME notes). Closures read: 27 `agrees`, 0 `unfollowed`.
Verdicts: ok 93, over 12, wrong 0, vs 7, party 0, agrees-no 3, unfollowed-no 0, unreadable 0.

Files are in the reader folder: `reader.tsv` has 115 lines (88 rows plus 27 closures) and `times.tsv` has the start and end times. Mine are the second and third lines. The first line, 1795368994, was written by my first command and was meant to be the start. I did not look at what the folder's earlier 11-byte `times.tsv` held before I overwrote it.

Every line that is not `ok`:

- **0xA0..0xA3 row 2: over.** "Across the full width of the table": line 764 alone shows one cell, not the table width. True around `YM2610.raw.txt` 604-617 and 622.
- **0xA0..0xA3 row 3: over.** No quoted line shows the latching by a write to 0xA4..0xA6, or that the copy happens only for the low half. Only 152 and 162 are quoted. True around `ymfm_opn.cpp` 147-165.
- **0xA4..0xA7 row 3: over.** "Copies them only when 0xA0..0xA2 is next written": line 162 is quoted without the `else` at 159-160 that makes it conditional. True around `ymfm_opn.cpp` 154-163.
- **0xA8..0xAB row 2: over.** Same "full width of the table" problem; line 770 alone does not show the width. True around `YM2610.raw.txt` 604-617 and 622.
- **0xAC..0xAF row 3: over.** Same missing `else` as 0xA4..0xA7 row 3. True around `ymfm_opn.cpp` 154-163.
- **0xB4..0xB7 row 9: over.** "Which the YM2610 uses": `ymfm_opn.h` 650 has the same text in ym2608 (499), ymf288 (574) and ym2612 (733). The `IsOpnA` condition at `ymfm_opn.cpp` 65 is not quoted. True around `ymfm_opn.cpp` 60-69 and `ymfm_opn.h` 645-650.
- **0xB4..0xB7 agrees mame 1, 3 and 6: agrees-no.** The rows name L and R, or Left and Right output. The lines show bits 7 and 6 as `ch_output_0` and `ch_output_1` feeding `output.data[0]` and `[1]`. No line says left or right, and `ymfm_opn.h` and `ymfm_fm.h` contain neither word. Row 3's AMS and PMS bit positions are shown.
- **0x100 row 7: over.** "On a key on": lines 128-132 are quoted without the `if (m_playing)` that makes them a key-on action. True around `ymfm_adpcm.cpp` 123-133.
- **0x102, 0x110..0x115, 0x118..0x11D, 0x120..0x125 and 0x128..0x12D, row 2 of each: over.** "Across the full width of the table": each quotes one cell line (807, 814, 818, 822 and 826). True around `YM2610.raw.txt` 798-799.
- **0x130..0x13F row 4: vs.** Channels 3-5 and operators 12 and up sit in the 0x100 bank (`ymfm_opn.h` 148 and 158). That is the subject of official row 1, where A1=1 holds FM CH3 and CH4 at $30..$B6. The `agrees` of row 1 cites the same line 148, so this is not an `extra`.
- **0x140..0x14F row 101: vs.** It covers total level in the upper-bank operators. Official lines 604 and 614-617 draw $30..$B6 as FM at A1=1, which includes it.
- **0x140..0x14F row 102: vs.** A write to 0x140..0x14F going to the FM registers is the subject of official lines 604 and 614-617. The sentence itself matches the quoted code.
- **0x150..0x15F rows 101 and 102: vs.** Same reasoning as 0x140..0x14F. Row 101 covers key scale and attack in the upper-bank operators.
- **0x160..0x16F rows 101 and 102: vs.** Same reasoning. Row 101 covers AM enable and decay rate.

All seven `vs` verdicts rest on one judgement: lines 604 and 614-617 are held by the `0x130..0x13F` entry, but they speak of the whole A1=1 bank. If you rule that those lines do not speak of the individual registers, they all go back to `ok`.