SLICE: dx-g7-speaker-01, dictionary `speaker`, entry `ibm-pc:device:speaker`.

FIXED: 1
- Row 21 (`when of dosbox-x differs row 15`), reader verdict `over`: dropped the clause "the gate is not read", which `pcspeaker.cpp:539` contradicts (it reads `spkr.pit_clock_gate_enabled`; mode 4 reaches the no-op default at `549-551`). The sentence now ends "clearing the gate changes nothing", on the same quotes.

KEPT: 0

CHECK: `speaker.json` `rows check --partial` rc=0 (24 rows, 43 quotes, 354 items, 0 open, 0 faults).

ALSO CHANGED:
- Row 18: said "the counter ignores the gate" while its quotes are the speaker's audio model in `pcspeaker.cpp`; DOSBox-X's PIT counter does act on that gate (`timer.cpp:228-272`, `979-983`). Now says "the speaker's audio model ignores the gate". No quote changed.
- Row 19: same slip, same reword; no quote changed.
Both were `ok` in `reader.tsv`; the reader's report names the slip outside the verdicts, and the corrector's second pass over the slice's negations found it repeated there. `review-speaker.txt` regenerated in the slice folder; `corrections.tsv` written in `corrector/`.

QUESTIONS: none blocking. One open content point: rows 18 and 19 now describe the speaker's audio model only; whether the entry should also record that DOSBox-X's PIT counter handles the same gate would be a new note, outside a correction.