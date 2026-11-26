SLICE
dx-g7-tandy-01, lane dx-g7-tandy, dictionary `tandy`, emulator dosbox-x. 16 reader lines were not `ok`; every one was verified against the document capture and the DOSBox-X source.

FIXED: 16

- `0xC0` row 4: quote `SN76494.raw.txt:315-317` added, where the two-byte transfer and its split are drawn.
- `0xC0` D3: quote `tandy_sound.cpp:310-312` added (the non-PCjr machine takes the NCR8496); the sentence now names that chip instead of "the Tandy 1000 model" appearing from nowhere.
- `0xC4` row 1: "DAC mode register" is nowhere in the document; the sentence now says what 6876 plus 6899-6900 say (the C4 write register that selects the DAC function).
- `0xC4` rows 3-8: each gains the line that places its bit. Rows 3-6 quote 6899 (`SDSE DIEN DICL- DMAEN DF1 DFO`); rows 7-8 quote 6876, whose `(res) SEDE` heads the bit list. Row 5's quote widened to 6912-6914 so the register's own name row shows, and its sentence says the DMA EOP interrupt the table names.
- `0xC4` D2: reader right. Case 3 is playback and acts; the empty case is 1. Sentence corrected ("the second value doing nothing").
- `0xC4` D5: class changed `absent` to `differs`. Quote 122-126 added: the IRQ is raised at terminal count whatever bit 4 says, which is observable, so `absent` was wrong.
- `0xC5` row 1: quote 6978-6979 added (the document's own "Snd Control register"); sentence uses that name.
- `0xC6` rows 1-3: port removed from the sentences. Lines 1980-1988 never name C6, and the label that does (1974-1975) belongs to the `0xC5` region, so no legal quote carries it.
- `0xC7` row 2: quote widened from 2004-2006 to 1996-2006, so bits 5, 6 and 7 read beside AMP1-AMP3.

KEPT: 0 (no reader line was wrong).

CHECK
`tandy.json`, `rows check --partial`: exit 0 (faults 0, open 0, official lines 178 all owned).

ALSO CHANGED
No row the reader did not judge was touched; the only other edits are inside rows the reader refuted (row 3 of `0xC4` now says "SA and DA", the lines' own words, instead of "direct read and write", which its lines truncate).
Outside the dictionary: the pinned DOSBox-X checkout the gate reads, `/Users/marcos/Code/dosbox-x-presence`, had vanished from disk between the writer's pass and mine, so the check failed with "No such file or directory". I recreated it as a detached worktree at the pin recorded in `knowledge.shared.PINS` (2a43c7335, present in `~/Code/dosbox-x`), nothing else changed there.

Artefacts: `corrector/corrections.tsv`, and `review-tandy.txt` regenerated in the slice folder.

QUESTIONS
1. The `0xC6` rows had to lose their port number, because the line that names both ports (1974-1975, "0OC5 / 0OC6") is inside the `0xC5` entry's official region and a `doc` row may only quote its own region. Either the line-ownership rule or the port-per-entry split forces this trim; I took the trim.
2. The document never names `0xC4` a "DAC mode register" (that is the dictionary's name), so the entry's `is` row now describes the register from its bit table rather than from a title the capture does not carry.