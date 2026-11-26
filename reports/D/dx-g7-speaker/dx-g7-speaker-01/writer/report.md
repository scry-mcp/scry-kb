SLICE
dx-g7-speaker-01 (lane dx-g7-speaker), dictionary `speaker`, kind `device`, scope `ibm-pc`, one entry.

WRITTEN
1 entry: `speaker:device:speaker` (key `speaker`). 24 rows: 16 `doc` (6 `is`, 9 `when`, 1 `reset`) and 8 `dosbox-x` notes (7 `differs`, 1 `extra`). 43 stamped quotes, 34 regions, 15 `structure` and 1 `unseen` item closures. No merged keys, so no `merged.tsv`.

NOT WRITTEN
None.

CHECK
`rows check --partial` on `speaker.json`: exit 0 (24 rows, 354 items, 0 open, 17 owed to the engine, 0 faults). `rows review`: 0. `rows quote --stamp`: 0.

DOCUMENTS
Found and already in the table: `8254.raw.txt` (Intel 8254 programmable interval timer, maker-datasheet, text layer). Used as the official document for the reset state and the six counter modes; nothing downloaded, captured or added. The port 61h gate is documented from Ralf Brown's `PORTS.A` (bit tables P0392 and P0393), the fleet's official source for ports. NEEDS-OCR: none.

OLD ENTRY WRONG
There was no old dictionary for these keys (the path column is empty). The local model's `candidates.md` is wrong in its one pointer: it places the port 0x42 handler at `src/hardware/pcspeaker.cpp:319`, which is `PCSPEAKER_SetCounter_NoNewMode`; the port-0x42 path is `timer.cpp:564` (`write_latch`) calling `PCSPEAKER_SetCounter` at `699-701`, and port 0x61 is `keyboard.cpp:725-749`.

QUESTIONS
One rule reads wrong against this entry's kind. A `device` entry may use only `is|place|when|order|reset|detect|type X`, so the two port-61h bit rows could not be `on: bit 5` / `on: bits 1-0` (subjects the `port` kind allows) and had to be written as `when`. The facts are the port's bit fields; `when` makes the sentences carry the condition in prose. Rows 4, 5, 7 and 8 are the ones affected; I believe the device subject set should admit the bit subjects.

CALLEES
18 decisions added to `callees.json`, no existing decision changed: `open` for `ForwardPIT`, `PCSPEAKER_SetType`, `PCSPEAKER_SetCounter`, `PCSPEAKER_SetPITControl`; `engine` for `AddPITOutput`, `AddDelayEntry`, `TIMER_SetGate2`, `TIMER_GetOutput2`, `TIMER2_ClockGateEnabled`, `CheckPITSynchronization`, `PCSPEAKER_UpdateType`, `speaker_pit_update`, `speaker_pit_delta`, `set_gate`, `track_time`, `Enable`; `none:libc` for `fmod`, `fabs`; `none:accessor` for `PIC_TickIndex`. The 12 `engine` names are in the dictionary header's `engine`.

The one audit (`opt-postwork-auditor`, sonnet) returned 7 findings; I verified all 7 against the code and document, and all were real: the mode 4 note claimed a one-clock pulse the counter never produces (it parks the output low), three gate negations were asserted over bodies that never read the gate (now citing `PCSPEAKER_SetType` 539-553), the mode 5 note lacked the skipped mode store (now 466-468), the mode 2 note lacked the one-tick/N-period setup (now 423-428), and the minimum-counter note carried a rationale from a comment it did not quote. Files in the slice folder: `review-speaker.txt`, `counts.md`, `times.tsv`.