SLICE
dx-g7-sbdsp-cmd-02, lane dx-g7-sbdsp-cmd: the `sblaster-commands` dictionary (kind `command`, emulator dosbox-x), entries written into `pkg/knowledge_rows/`, callees into `pkg/knowledge_rows/callees.json`. Files in the slice folder: `review-sblaster-commands.txt`, `review-mine.txt`, `counts.md`, `times.tsv`.

WRITTEN
28 of 28 listed. Ids: 0x16, 0x30..0x33, 0x34, 0x35, 0x45, 0x47, 0x80, 0xA0, 0xB0..0xCF, 0xD0, 0xD1, 0xD3, 0xD4, 0xD5, 0xD6, 0xD8, 0xD9, 0xDA, 0xE0, 0xE1, 0xE2, 0xE3, 0xE4, 0xE7, 0xE8, 0xF2, 0xF3, 0xF8. 114 rows (71 `doc`, 43 `dosbox-x`); eleven entries rest on the emulator alone with `searched` filled; no listed key needed `merged.tsv` (the two ranged keys were ranged in `entries.tsv` already).

NOT WRITTEN
None.

CHECK
- `sblaster-commands`, `rows check --partial`: exit 0 (56 entries, 876 items, 0 open, 0 faults).
- Same dictionary without `--partial`: exit 0.

DOCUMENTS
Found and used: `SBHWPG.raw.txt`, Creative Labs Sound Blaster series hardware programming guide (`maker-guide`, text layer), already in the lane's document table from slice 01; nothing added or downloaded, no `NEEDS-OCR`, no chip left unwritten. The guide's command descriptions end at E1h and never mention 45h/47h, which is why those eleven entries are `source: emulator`; I re-checked that absence with `grep` against the capture (0 matches, rc=1).

OLD ENTRY WRONG
None to report: this slice's `entries.tsv` carries no old-dictionary path (the column is empty), and `candidates.md` was used only as a pointer. Two of its pointers were off by a line at the start of the list (0x16 at 2266 is the case body; the case label is 2266 too, and the section begins 2286) but every line was verified against the source.

QUESTIONS
1. A fact that lives in a whole file cannot be written. `dsp.midi_read_interrupt` is set by 0x35 and by nothing else in `sblaster.cpp`: no code reads it, so no MIDI input ever reaches the DSP read path. The rule that a negation cites the whole body that shows it blocks this in 0x35 row 3 and 0x34 row 3, and both rows had to say only what the handler does (`differs` on what the read returns, on the flags armed). Is there a closure for a negative established over a file rather than a body?
2. A call to an `engine` callee is not an effect an `agrees` may cite, so a command whose whole answer is a literal handed to `DSP_AddData` is `unfollowed` even though the constant is visible at the call (0xD8 row 3: `if (speaker) DSP_AddData(0xff)`, and the same shape in 0xE1 row 3). Would a literal argument at an `engine` call count as an effect?

CALLEES
Added, none changed: `PIC_AddEvent`, `PIC_RemoveEvents`, `DSP_PrepareDMA_New`, `DSP_SetSpeaker`, `Register_Callback`, `SB_RaiseIRQ` as `engine` (and to the header's `engine` list); `GetDMAChannel` as `none:accessor`.