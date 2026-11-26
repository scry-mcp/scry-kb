SLICE: mame-e2-sound-12 (dictionary `scsp`)

Rows read: 71
Closures read: 48 (30 `closed` reasons and 18 `agrees` verdicts)

Verdict counts: ok 113, over 2, wrong 4. No `vs`, `party`, `agrees-no`, `unfollowed-no` or `unreadable`.

Every line that is not `ok`:

- `scsp:register:0x00..0x01:write` — closed `mame:src/devices/sound/scsp.cpp 730-733` → **wrong**: line 732 stores `slot->udata.data[0] &= ~0x1000`, the KYONEX self-clear (the document at 1390): an effect of chip state, not structure.
- `scsp:register:0x0A..0x0B:write` — row 4 → **over**: "its rate table" is Get_DR's `m_DRTABLE` and the "key rate zero" is its base argument 0, both in the body at 470-473, which 739-743 does not show; only the call and `31 - DL` are quoted (true around: mame:src/devices/sound/scsp.cpp:470-473).
- `scsp:register:0x12..0x13:write` — row 7 → **over**: The "phase steps" are `LFO->phase_step`, assigned in `LFO_ComputeStep` at 1635-1636; 744-747 and 561-567 stop at the call, though the zero-sensitivity skips are shown (true around: mame:src/devices/sound/scsp.cpp:1633-1636).
- `scsp:register:0x41A..0x41B:write` — closed `mame:src/devices/sound/scsp.cpp 828-834` → **wrong**: the range computes the period and calls `m_timerB->adjust` to arm the timer, an effect (timer A's same lines at 813-817 are its row 4 differs note), not structure.
- `scsp:register:0x41C..0x41D:write` — closed `mame:src/devices/sound/scsp.cpp 845-851` → **wrong**: the range computes the period and calls `m_timerC->adjust` to arm the timer, an effect (timer A's same lines at 813-817 are its row 4 differs note), not structure.
- `scsp:register:0xBF0:write` — row 2 → **wrong**: 300-304: `LastStep = i + 1` with `i` the highest step index, each step four words (`MPRO + i*4`); the count is the last non-empty step plus one, not the highest non-zero word.

Files written, both in `.../mame-e2-sound-12/reader/`: `reader.tsv` and `times.tsv`. Nothing else touched, no commit, no test, no other model.