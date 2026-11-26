SLICE: mame-e2-sound-02, dictionary `x1010-registers` (8 listed entries, all re-read against the source at `mame:src/devices/sound/x1_010.cpp`)

FIXED (4):
- `x1010:register:0x00:write` row 5 — added quote line 42, the line that names the PCM ROM; with line 245 (`read_byte(start+delta)`) it carries "PCM from the sample ROM".
- `x1010:register:0x00:write` row 7 — added quotes 230 (`smp_step = freq`) and 248 (`smp_offs += smp_step`), the step the shifted frequency feeds.
- `x1010:register:0x02:write` row 2 — added quote 34 (PCM Frequency, 4.4 fixed point) and replaced quotes 226, 227-228, 229 with 226-230, so the step's definition at 230 is inside the quote.
- `x1010:register:0x04:write` row 1 — added quote line 42, naming the PCM ROM the start address is read from.

KEPT (0): none.

CHECK: `x1010-registers` — `rows check --partial` exit 0 (TOTAL entries 11, items 39, open 0, faults 0).

ALSO CHANGED: none. The sweep over the slice's other verdicts found nothing to fix: the eight listed entries hold no `agrees`, no `unfollowed` and no negation (all rows are `vs: extra` notes), and the remaining 25 rows the reader marked `ok` state only what their quoted lines show.

QUESTIONS: none.

Note outside the fields (from the reader's hand-off): the orphan process pid 75727 (a `claude-deepseek --print` run, parented to launchd, still alive) is not mine and I left it untouched.