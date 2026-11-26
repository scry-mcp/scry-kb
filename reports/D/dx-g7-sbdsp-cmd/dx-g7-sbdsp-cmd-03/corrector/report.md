SLICE dx-g7-sbdsp-cmd-03 (lane dx-g7-sbdsp-cmd, dictionary sblaster-commands, emulator dosbox-x)

FIXED 0

KEPT 0

CHECK sblaster-commands rc=0 — `rows check --partial` over the whole dictionary (65 entries, 1005 items, open 0, faults 0); the same command restricted to the nine slice entries also exited 0. `rows review` exited 0.

ALSO CHANGED none. Every reader verdict is `ok` (checked by column: 69 lines, 0 not `ok`), so there was nothing to rebuild. I still read the nine entries whole against the sources: SBHWPG.raw.txt lines 2341-2350 and 2419-2428 for the two documented commands, and sblaster.cpp 1972-1986, 2552-2680, 4490-4570, 3916-3928 and the four `DSP_cmd_len_*` tables for the emulator notes, plus `command grep` for the MIDI flags (no reader of `midi_read_interrupt`; only `midi_rwpoll_mode` is read, at 1841), and found no sentence saying more than its lines, no `agrees` whose lines fail its row, and no negation without its whole body. The dictionary and callees.json were opened, never edited (mtimes remain the writer's). `corrector/corrections.tsv` holds only its header; `review-sblaster-commands.txt` in the slice folder is regenerated from `rows review` of the dictionary, with the nine entries at lines 3258-3721.

QUESTIONS one, not blocking, passed on from the writer's own audit and confirmed by me: the two `agrees` closures on the write rows (0x20 row 2 and 0x37 row 2) cite the command's case body, which shows no data byte is read, but no accepted line carries the zero count itself; the writer measured that closing over the command-length table fails the check ("its lines hold no effect"). The reader accepted both. They rest on a whole body read in the negative, not on a line, which is the shape the check permits but the shape a reader least likes.