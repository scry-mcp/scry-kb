SLICE
dx-g8-vseq-01, lane dx-g8-vseq, dictionary `vseq` (7 entries, kind `register`, scope `vseq`), emulator declared: dosbox-x.

WRITTEN
7 entries: `vseq:register:0x3C4`, `vseq:register:0x3C5`, `vseq:register:0x00`, `vseq:register:0x01`, `vseq:register:0x02`, `vseq:register:0x03`, `vseq:register:0x04`.

NOT WRITTEN
None.

CHECK
- `vseq.json`: `rows check --partial` exit 0 — 7 entries, 389 items, 0 open, 0 faults; official lines 257, owned by an entry 257, closed in the dictionary 0, owned by none 0.
- `slice_complete.py` over the slice: exit 0, "all entries written".

DOCUMENTS
Found and added: IBM, *PS/2 Hardware Interface Technical Reference, Video Subsystems* (42G2193, September 1992), text layer, `pdftotext -raw` 26.10.0, 444 pages; URL bitsavers.org, mirror ftp.mirrorservice.org, PDF and capture in `~/.local/state/scry/documents/` as `IBM-PS2-Video-Subsystems-42G2193.{pdf,raw.txt}`, row added to the lane's `knowledge_index/datasheets.json`. The sequencer section (2-44 to 2-52, capture lines 2797-3053) is the dictionary's official region. NEEDS-OCR: none.

OLD ENTRY WRONG
No old dictionary existed for `vseq` (the lane's `knowledge_rows` held only `callees.json`), so there is nothing to contradict. One pointer is off by one, not a dictionary defect: the notes in `entries.tsv` place each read-back at 246/249/252/255/258, which are the `case` labels; the `return` lines the dictionary cites are 247/250/253/256/259.

QUESTIONS
None. The one place the check's shape forced a sample rather than a full proof is the data port's `agrees`: the rule allows 6 places a verdict, and the row "all registers within the sequencer are read/write" cites three of the five registers' stores and three of their returns; the samples and the per-register rows carry the rest.

CALLEES
9 decisions added to the lane's table, none changed: `seq` → `none:macro`; `VGA_RenderOnDemandUpTo`, `VGA_StartResize`, `VGA_SetupHandlers`, `VGA_ComplexityCheck_MAP_MASK`, `VGA_ComplexityCheck_ODDEVEN`, `IO_RegisterWriteHandler`, `IO_RegisterReadHandler`, `setf` → `engine` (each engine name also in the dictionary header's `engine`, which is what closes its calls). `svga.write_p3c5`/`svga.read_p3c5` are left undecided and their calls are covered by `extra` notes.