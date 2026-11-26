**SLICE** dx-g7-speaker-01 (entry `ibm-pc:device:speaker`, dictionary `speaker`)

Rows read: 24. Closures read: 4 (agrees dosbox-x on rows 7, 11 and 13, and one agrees-by-doing-nothing on row 11).

Verdicts: 27 `ok`, 1 `over`, 0 `wrong`, 0 `vs`, 0 `party`, 0 `agrees-no`, 0 `unfollowed-no`, 0 `unreadable`.

Every doc row and note was read against its source at the pin: `PORTS.A` for the port entries, `8254.raw.txt` for the datasheet, `pcspeaker.cpp` and `keyboard.cpp` at `4039dc614` for the emulator. All cited lines exist as printed.

Not `ok`:

- `ibm-pc:device:speaker` row 21 (`when of dosbox-x differs row 15`), **over**: the sentence ends "the gate is not read", which its own lines contradict. `pcspeaker.cpp:539` reads the gate (`} else if (!spkr.pit_clock_gate_enabled) {`) and mode 4 merely falls to the default arm (`549-551`) that does nothing; what the lines show is that the gate has no effect on mode 4, not that it is unread. The main half of the sentence, the output staying low until a new count is written, is borne out by `264-275` and `457-461`. The fix is the clause, not a wider quote.

One thing outside the verdicts, for the writer: rows 18 and 19 say "the counter ignores the gate" citing only the speaker's audio model in `pcspeaker.cpp`; that model does ignore it, so the verdicts stand on their lines, but the entry's subject is the PIT channel, and the PIT counter model in `timer.cpp` does act on the same gate (`TIMER_SetGate2` at `979-983`, `set_gate` at `228-272`). If the sentence means the PIT counter rather than the audio generator, it is stating a behaviour the emulator's counter does not have.