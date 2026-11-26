# Slice dx-g7-speaker-01, dictionary `speaker`

## Entries

- Written: 1 of 1. `speaker:device:speaker` (`ibm-pc:device:speaker`), key `speaker`.
- Not written: none.

## Rows

- By party: 16 `doc`, 8 `dosbox-x`.
- Doc rows by subject: 6 `is`, 9 `when`, 1 `reset`.
- Notes: 7 `differs`, 1 `extra`, 0 `absent`, 0 `place`.
- Quotes: 43, all stamped; 34 regions.

## Verdicts

- `agrees` verdicts, as a class: 3 doc rows (rows 7, 11 and 13), 11 `agrees` closures and 1 `agrees` with `"nothing"`.
- `differs` notes: 7 doc rows (rows 8, 9, 10, 12, 14, 15, 16).
- Item closures with a reason: 15 `structure`, 1 `unseen` (the PC-98 buzzer path that writes `port_61_data`).
- Every item of the declared regions closes: 354 items, 0 open under `--partial`, 17 owed to the engine.

## Callees

Decisions added to `callees.json` (none of the 18 was there before; no existing decision changed):

- `open`: `ForwardPIT`, `PCSPEAKER_SetType`, `PCSPEAKER_SetCounter`, `PCSPEAKER_SetPITControl`.
- `engine`: `AddPITOutput`, `AddDelayEntry`, `TIMER_SetGate2`, `TIMER_GetOutput2`, `TIMER2_ClockGateEnabled`, `CheckPITSynchronization`, `PCSPEAKER_UpdateType`, `speaker_pit_update`, `speaker_pit_delta`, `set_gate`, `track_time`, `Enable`.
- `none:libc`: `fmod`, `fabs`.
- `none:accessor`: `PIC_TickIndex`.

The 12 `engine` names are also listed in the dictionary header's `engine`.

## Documents

- Used and already in the table: `8254.raw.txt`, Intel 8254 programmable interval timer (maker-datasheet, text layer), the capture in `~/.local/state/scry/documents/`. No download, no capture made, no row added to the table.
- The port 61h gate is documented from Ralf Brown's list (`PORTS.A`), the fleet's official source for ports; its bit tables P0392 and P0393 are the entry's official region there.
- NEEDS-OCR: none.

## Tool exit codes

- `rows check --partial` on `speaker.json`: 0.
- `rows review`: 0.
- `rows quote --stamp`: 0.

## Audit

One read-only audit (`opt-postwork-auditor`, sonnet) over `rows review`; 7 findings, all verified against the code and kept, all fixed:

- Row 21: mode 4 is not "low for one count"; the counter parks at pit_max and the output stays low, so the note now says so and cites `SetCounter` case 4 and `ForwardPIT` case 4.
- Rows 18, 19 and 21: the gate negation was asserted over bodies that never read the gate; the notes now also cite the gate branch of `PCSPEAKER_SetType` (`539-553`), whose default does nothing for those modes.
- Row 22: the "previous mode continues" claim needed the mode store the default skips; the note now cites `466-468` and says exactly that.
- Row 19: the one-tick low and the N-tick period needed `SetCounter` case 2; the note now cites `423-428`.
- Row 24: the "quiet hiss rather than a buzz" rationale lives in a comment outside the quote and says "noisy aliasing noise"; the sentence is now only the clamp that its lines show.
