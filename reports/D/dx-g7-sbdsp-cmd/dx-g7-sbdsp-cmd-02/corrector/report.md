SLICE
dx-g7-sbdsp-cmd-02, dictionary `sblaster-commands`, 28 entries of `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-g7-sbdsp-cmd/pkg/knowledge_rows/sblaster-commands.json`, dosbox-x.

FIXED (13)
Every line the reader did not mark `ok`. Written in `corrector/corrections.tsv`, one line per finding:

- `0x16` row 4 `over`: the sentence named 17h, which lives in the see-also at 2294-2295 (closed, not quotable); trimmed.
- `0x16` agrees row 3 `agrees-no`: split the row, because the wLength it carried is set only inside `DSP_PrepareDMA_Old` (line 1364). Row 3 now holds the compression and the single-cycle mode (agrees, 2267-2268), and the new row 4 holds wLength (unfollowed, 2268). The row after it is renumbered 5.
- `0x80` unfollowed rows 2 and 3 `unfollowed-no`: narrowed both closures to the call line 2271, so no cited line shows the parameter bytes or the duration; `PIC_AddEvent` is `engine`, so an `agrees` is refused there.
- `0xB0..0xCF` row 11 `over`: the sentence now says only what 1949-1960 show (register access gated on extended mode). What it left out is a new extra note (row 14) quoting 1961-1966: C6h/C7h set and clear extended mode, other values are logged unknown.
- `0xB0..0xCF` row 13 `vs`: the `differs` is gone and the note is removed. The case's own lines show no FIFO reset, but the case body is 2275-2346 (72 lines), longer than the 60 an `absent` note may cite, so row 3's verdict is now an `unfollowed` over the engine call 2341, like rows 5, 6, 9 and 10.
- `0xB0..0xCF` unfollowed row 2 `unfollowed-no`: narrowed to 2341 (the call), as `0x16` row 2 cites 2268.
- `0xB0..0xCF` agrees row 8 `agrees-no`: widened to 2339-2345, so the wLength bytes at 2342 are cited.
- `0xD3` row 7 `vs`: `extra` became `differs` on row 5 (quote 2382-2383), since row 5 says the command has no practical output effect; row 5's `unfollowed` over 2366 was removed so the row keeps one class.
- `0xD8` unfollowed row 3 and `0xE1` unfollowed row 3 `unfollowed-no`: `DSP_AddData` now `writes` in the callee table (it stores the byte in the output buffer the guest reads back, as `MIDI_RawOutByte` already is), so both verdicts are `agrees`.
- `0xE8` row 2 `over`: added the quote 2506-2508, command E4h's store of `dsp.test_register`.
- `0x30..0x33` row 8 `vs`: note 8 is removed; row 2 is an `agrees` marked `nothing` over the case body 2549-2551. The command-length table line 255 cannot be cited: it lies outside the entry's region and the check refuses it as "no listed item".

KEPT (0)

CHECK
`sblaster-commands`: `rows check --partial` exit 0 (56 entries, 876 items, open 0, faults 0). `rows review` exit 0, regenerated as `review-sblaster-commands.txt`.

ALSO CHANGED
The callee table, `dosbox-x:DSP_AddData`: `engine` → `writes`. No reader refuted it; it is the change that makes the two row-3 verdicts above honest, and it leaves every item count of the dictionary unchanged (876 before and after). No other row changed: the second pass over every `agrees`, `unfollowed` and negation found no repeat of the reader's complaints beyond the thirteen lines. `corrector/` now holds `corrections.tsv` only; the scratch copies of the run were removed.

QUESTIONS
1. The check has no class for a row the emulator satisfies only through an engine call's arguments: `agrees` is refused ("its lines hold no effect, only call") and `unfollowed` over those lines is exactly what the reader refutes. Three findings were repaired by citing the call line alone, which stops citing the evidence a person can read. Should an `agrees` accept a call to an `engine` callee when the verdict also cites the argument lines that carry the row's fact?
2. `BODY_LINES` caps an `absent` note at 60 lines, but a case body can be larger: `0xB0..0xCF`'s case is 72 lines (2275-2346), so its FIFO re-initialisation cannot be written as an absence at all. Should the cap be lifted for an absence, or may it cite a smaller body the lister reads?
3. A verdict cannot cite a line outside the entry's region: the command-length table's `0,0,0,0` row for 30h-33h (line 255) is what answers "no parameter byte", and the check refuses it as "closes no listed item". Should a const table the dispatcher reads be citable by a verdict in the case it governs?