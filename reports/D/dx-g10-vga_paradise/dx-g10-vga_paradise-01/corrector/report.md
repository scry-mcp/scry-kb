All five reader findings are corrected, the dictionary checks clean, and the artifacts are in place.

**SLICE** dx-g10-vga_paradise-01 (dictionary `vga_paradise`, 9 entries, DOSBox-X).

**FIXED** 5:
- `vga_paradise:register:0x09` row 103: `extra` → `differs` row 6 (and `on: write` → `is`). The window size is spoken of by row 6 (lines 3967-3974), and vga.cpp 981-992 shows it coming from the configuration.
- `vga_paradise:register:0x09` agrees dosbox-x 3: row 3 split. Row 3 is now lines 3975-3976 ("PROA is always enabled when PR1 bit 3 is 0"), agreed over vga_paradise.cpp 56-64 (the else branch stores PR0A whenever bit 3 is 0). The 64KB half is a new row 3b (3976-3977), closed `unfollowed` over vga_paradise.cpp 63 (`VGA_SetupHandlers`, the engine call that installs the window in vga_memory.cpp).
- `vga_paradise:register:0x09` agrees dosbox-x 4: closure removed; new note 104 is `differs` row 4 (vga_paradise.cpp 61-62 and vga.cpp 989-992): the bank takes all eight bits of PR0A where the document gives six, and the 4KB granularity holds by default.
- `vga_paradise:register:0x0B` row 110: `extra` → `differs` row 6. Row 6 (4142-4146) names the size field and its four values; vga_paradise.cpp 229-240 programs it as 1, 2 or 3 from the configured size.
- `vga_paradise:register:0x0B` agrees dosbox-x 5: closure removed; new note 113 is `differs` row 5 (vga_paradise.cpp 87 and 232-240): a write stores bit 3 only, so a program cannot set bits 6-7, and the setup sets them from the configured size.

**KEPT** 0.

**CHECK** `vga_paradise`: `rows check --partial` exit 0 (9 entries, 525 items, 0 open, 0 faults).

**ALSO CHANGED** New rows created by the fixes above (doc row 3b, note 104, note 113) and row 3's narrower quote (3975-3976, was 3975-3977); no row the reader passed was altered. `corrections.tsv` is in the corrector folder; `review-vga_paradise.txt` is regenerated in the slice folder; the writer's `check-vga_paradise.txt` was restored to its original text.

**QUESTIONS** The check refuses an `agrees` whose lines lie outside the entry's regions, so a fact that lives in engine code the table marks `engine` (vga.cpp 985-987, the 64KB window default that vga_memory applies) cannot be cited as agreement: `vga_paradise:register:0x09` row 3b must read `unfollowed` although the emulator does what the document says. Is that intended, or should a verdict be allowed a place in an engine callee's body when it is quoted and marked?