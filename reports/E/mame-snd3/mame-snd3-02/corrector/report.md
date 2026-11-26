SLICE: mame-snd3-02 (dictionary `ym2608`, MAME only)

FIXED: 14. That is every non-`ok` line of `reader.tsv`. Each has its how in `corrector/corrections.tsv`.
- `0x30..0x3F` agrees 2 and `0x100` agrees 1 now cite `ymfm_opn.cpp` 1278-1283, the `offset & 3` cases that send A1=1 to the upper address and data ports.
- `0x30..0x3F` agrees 8 now cites the `s_detune_adjustment` rows (`ymfm_fm.ipp` 183-190).
- `0x50..0x5F` note 101 now cites `effective_rate` (`ymfm_fm.h` 145-148) and says "each nonzero rate, capped at 63".
- `0x100` notes 102, 103 and 104 were wrong. In the code, `execute()` (D7) at line 630 takes its branch first, so no `write_ram` runs with D7 set. And synthesis starts only in the else of `resetflag()`, so D0 must be clear. The sentences now say that, and cite the bit mapping (`ymfm_adpcm.h` 272-277).
- `0x100` note 101, `0x101` note 101 and `0x108:read` note 101 gained the quote that maps the D-bits they name.
- `0x101` note 102: I removed the negation "the cited lines start no conversion" and wrote what the lines show instead.
- `0x102..0x103` agrees 5 now cites the unit shift and mask (`ymfm_adpcm.cpp` 681-682) and the +1 per step (704).
- `0x106..0x107` note 101 now states the departure: playback advances by delta-N (`$09`, `$0A`), and the prescale only appears in the log message.
- `0x108:write` note 101 is rewritten on D7 (`execute()`) instead of "playing". The read case is now "D7 clear and not both D5 and D6 set", where the old text said "D5 only".

KEPT: 0. The reader was right on every line.

CHECK:
- `rows check --partial` on `ym2608`: exit 0, 0 faults. I ran it after the last edit.
- `rows review` on the whole dictionary regenerated into `review-ym2608.txt`.
- `callees.json` unchanged.
- Entries outside the slice unchanged (compared against the snapshot taken before the edits).

ALSO CHANGED (no reader refuted these, same slip repeated):
- `0x100` agrees 8 (D4 repeat): added `ymfm_adpcm.h` 275, because the D4 mapping was only cited under row 4.
- `0x102..0x103` agrees 7 (ROM and 8-bit DRAM unit): added `ymfm_adpcm.cpp` 681-682, because the end test at 688 uses `mask`, defined there.

QUESTIONS: none.

Files are in `corrector/`: `corrections.tsv`, plus my scripts `fix.py` and `make_corrections.py` and snapshots `before.ym2608.json` and `before.callees.json`.