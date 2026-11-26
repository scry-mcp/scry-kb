SLICE dx-g9-kbc8042-01 (dictionary kbc8042)

FIXED 6

- `kbc8042:register:0x64` row 4 (`over`): the sentence now carries the condition the quoted lines state, "Bit 5 with bit 0 means auxiliary data in the output buffer; bit 4 is the password state; bit 3 marks a command or data byte."
- `kbc8042:register:0x64` row 105 (`vs`): class changed `extra` to `differs`, naming row 5, because 9485-9490 speak of bit 0's set and clearing; the sentence now reads "The reset clears both flags and the buffer transfer sets them; a port 60h read also clears them."
- `kbc8042:register:0xAD` closure `agrees dosbox-x 2` (`agrees-no`): removed; replaced by differs note 101 on row 2, citing 816-819 (the flag store alone), 587-593 (60h commands still acknowledged) and 1879-1884 (scancodes still buffered), because `keyb.active` gates neither `write_p60` nor `KEYBOARD_AddBuffer`.
- `kbc8042:register:0xD1` row 101 (`over`): sentence now names the guard at 669, "Bit 1 gates A20; when keyboard resets are allowed, a clear bit 0 restarts the machine; bits 2 through 7 are not kept."
- `kbc8042:register:0xF0` row 101 (`vs`): the differs note now names row 1, whose subject the departure is ("Nothing is pulsed: a clear bit 0 restarts the machine when keyboard resets are allowed, and bits 1 through 3 do nothing"). Row 2, which was left without a verdict by the move, is closed `unfollowed` on line 853: `On_Software_CPU_Reset` is an `engine` callee, and the lines around it hold only branches and calls, so no `agrees` can cite an effect there (see QUESTIONS).
- `kbc8042:register:0xED` row 102 (`wrong`): sentence corrected to what the code does, "The LED bits are stored and passed to the host's keyboard-LED update, which sets no host indicator: its calls are commented out", and the sdlmain.cpp 2628-2637 span added to the note.

KEPT 0

CHECK kbc8042 exit 0 (`rows check --partial`, 28 entries, 834 items, open 0, faults 0)

ALSO CHANGED none: the only rows edited are the six above, plus the `unfollowed` closure on 0xF0 row 2 that the row-101 correction required.

QUESTIONS The F0 fix runs into a rule I believe is wrong: `On_Software_CPU_Reset` is decided `engine` in the callee table, and line 853 is the only place the reset happens, so a row "Pulsing bit 0 resets the system microprocessor" can never be `agrees` even though the reader judged it such; it can only be `unfollowed`. Should an engine callee whose call is the row's observable effect (a CPU reset) be `writes`, or is `unfollowed` the intended answer and the reader's "agrees" only a loose description?