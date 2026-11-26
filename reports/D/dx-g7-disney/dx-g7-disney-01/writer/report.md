SLICE
dx-g7-disney-01, dictionary `disney`, DOSBox-X only, 3 entries.

WRITTEN
3 entries: `disney:register:0x00` (data port), `disney:register:0x01` (status port), `disney:register:0x02` (control port). 25 rows (14 `doc`, 11 `dosbox-x`), 41 quotes, 15 entry closures. Every row was written against lines read in the capture and in `src/hardware/disney.cpp`.

NOT WRITTEN
None.

CHECK
`rows check --partial` on `disney.json`: exit 0 (0 open, 0 faults, 103 items). Without `--partial` also exit 0.

DOCUMENTS
Found and added: Disney, *Programmer's Guide to the Disney Sound Source* (maker-guide, 5 pages), archive.org item `dss-programmers-guide`; PDF and OCR capture in `~/.local/state/scry/documents/DisneySoundSource-PG.pdf` and `.raw.txt`; row added to `pkg/knowledge_index/datasheets.json`. The text layer is archive.org's OCR of a typescript and is poor in the example-routine region (operands and comments come out in separate blocks, `O` for `0`, `2S5` for 255); rows quote only plainly readable lines and two rows say in their own text where a glyph is doubtful. No NEEDS-OCR; no document missing.

OLD ENTRY WRONG
`entries.tsv` named no old dictionary; the local model's `candidates.md` summaries match the code except one: it says the data-port write "stores sample byte into channel buffer" unconditionally, while the store happens only once `interface_det > 5`, i.e. from the sixth write on, and only while the buffer has room (rows 4 of 0x00).

QUESTIONS
A doc row may quote only inside its own entry's region, and this guide's rate sentence and its pin-17 clocking sentence fall on adjacent lines owned by two different entries: line 29 ("at the fixed rate of 7 kHz +/- 5ft. The rising edges") belongs to the data-port entry, and the sentence continues on 30-32 in the control-port entry. Row 7 of `disney:register:0x02` therefore says only "The pulse on pin 17 ... clocks data into the FIFO" and drops "rising edges", which is the very detail the emulator gets wrong (it latches on the falling edge). A row that quotes across a declared official range of the same document would fix it; the check refuses it today (it did, at exit 1).

CALLEES
Added 7 decisions to `callees.json`, none changed: `DISNEY_analyze`, `DISNEY_enable`, `DISNEY_disable`, `DISNEY_PlayStereo`, `DISNEY_CallBack` as `engine`; `Install` as `none:accessor`; `memmove` as `none:libc`.