SLICE
`dx-g8-vother-02`, lane `dx-g8-vother`, dictionary `vother` (DOSBox-X only). The reader refuted four rows; all four were verified against the code and fixed in the four entries `vother:register:0x03`, `0x09`, `0x1C` and `0x10..0x1F`. The diff of `pkg/knowledge_rows/vother.json` against its copy before the correction holds only those four entries.

FIXED (4)
1. `vother:register:0x03`, `agrees dosbox-x 2` (reader: agrees-no). The row says a zero write provides no HS, and the single cited store at `vga_other.cpp:87` did not show it. The agrees now has two places: `vga_other.cpp:87` and `vga_draw.cpp:7668` (`hrend = hrstart + (vga.other.hsyncw)`), with a region added for that line; a stored zero makes `hrend` equal `hrstart`, a zero-width HS. Row text unchanged.
2. `vother:register:0x09`, `agrees dosbox-x 2` (reader: agrees-no). The cited lines 111-113 carry the resize at 112 that the row does not state. Added the extra note row 5, "A write whose five-bit value differs from the stored one starts a resize of the drawing.", over `vga_other.cpp:112`, as R0, R1, R4, R5 and R6 already do.
3. `vother:register:0x1C`, row 3 (reader: over). The sentence claimed every read resets the index, but the reset sits inside `if (hercCard == HERC_InColor)`. Row 3 now reads "On an InColor card a read resets the palette index to zero and returns all ones."; the other path is its own extra note, row 4, quoting `vga_other.cpp:286-293` (`goto unhandled`, the LOG, `return ~0`).
4. `vother:register:0x10..0x1F`, row 4 (reader: vs). The extra note restated the subject of official row 2, already closed by the agrees on the same lines. Its sentence is now "The byte written is stored as its low four bits.", about the stored value's width, of which no official line of the entry speaks.

KEPT (0)

CHECK
- `vother`: `rows check --partial` rc=0 (50 entries, 977 items, 0 open, 0 faults; official 155 lines, all owned). `rows check` without `--partial` is also rc=0.

ALSO CHANGED
None. The second pass over every other `agrees`, `unfollowed` and negation of the slice was made with the reader's four complaints in mind: the other agrees closures cite a line that does the row (0x00, 0x01, 0x02, 0x0A, 0x0B), the resize they carry is covered by its own extra note everywhere it appears, and the negations ("stores nothing" on the non-InColor arms, "write-only" on the document rows) rest on the whole quoted body. Nothing else was refuted or provably wrong, so nothing else changed.

QUESTIONS
None.

Files left: `corrector/corrections.tsv` (the four lines), `corrector/vother.before.json` (the dictionary as the reader saw it), and `review-vother.txt` regenerated whole in the slice's folder. No callee decision was added or changed.