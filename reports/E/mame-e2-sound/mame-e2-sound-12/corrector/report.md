All six findings are fixed and the dictionary checks green. Below is the mandated closing report.

---

**SLICE** — `mame-e2-sound-12`, dictionary `scsp` (22 entries, all listed in `entries.tsv`). Emulator: `mame`.

**FIXED** (6 of the reader's 6 non-`ok` lines)

1. `scsp:register:0x00..0x01:write` — closure `scsp.cpp 730-733` was `structure`; line 732 is `slot->udata.data[0] &= ~0x1000`, the KYONEX self-clear the document states at 1390. A `doc` row 4 now quotes 1390 ("no 0B has to be written after a 1B") and the closure is `agrees` on row 4.
2. `scsp:register:0x0A..0x0B:write` — row 4 (`over`): added the quote `scsp.cpp 470-473` (`Rate = base + (R << 1)`, `m_DRTABLE[...]`), which shows the rate table and the base argument the sentence names.
3. `scsp:register:0x12..0x13:write` — row 7 (`over`): added the quote `scsp.cpp 1633-1636`, where `LFO_ComputeStep` computes `step` and assigns `LFO->phase_step`.
4. `scsp:register:0x41A..0x41B:write` — closure `scsp.cpp 828-834` was `structure`; it computes the period and calls `m_timerB->adjust`. Replaced by a `differs` note on row 2 quoting 820-827 and 828-834, the shape timer A already uses.
5. `scsp:register:0x41C..0x41D:write` — same, closure `845-851`, note quoting 837-844 and 845-851.
6. `scsp:register:0xBF0:write` — row 2 (`wrong`): the count is `LastStep = i + 1` over four-word steps (300-304), so the sentence now says "the last non-empty step plus one" instead of "its highest non-zero word".

**KEPT** — 0. Every reader verdict was checked against the source and stood.

**CHECK** — `scsp`: `rows check --partial` exit **0**; the whole check also exit **0** (`TOTAL entries 22, items 410, open 0, faults 0`).

**ALSO CHANGED** — `scsp:register:0x00..0x01:write` row 3, which no reader refuted: its quote 1388-1391 was trimmed to 1388-1389 and 1391, because line 1390 now belongs to the new row 4 and row 3's sentence does not speak of it. `callees.json` untouched (no new callee); `review-scsp.txt` regenerated in the slice folder.

**QUESTIONS** — none.