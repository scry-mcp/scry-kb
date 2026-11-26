**SLICE** mame-e2-sound-01 (dictionary `pokey`, 15 entries)

**Rows read**: 122
**Closures read**: 23

**Verdicts**: `ok` 138 · `over` 3 · `wrong` 2 · `vs` 1 · `agrees-no` 1

Not `ok`, one line each (file:line is where the quote or the code fails):

- `pokey:register:0x09:read` row 4 **over** — "the OS converts to ATASCII" is not in the quoted 21350-21353 (true around: `Atari-400-800-Technical-Reference-Notes.raw.txt:21358-21359`).
- `pokey:register:0x0A:write` row 4 **over** — "active high internally" and "bits 7, 6 and 5" are not in line 1084 alone (true around: `src/devices/sound/pokey.cpp:165-168,985`).
- `pokey:register:0x0B:write` row 8 **wrong** — `pokey.cpp:1089` calls `pokey_potgo` only when `(m_SKCTL & SK_RESET)` is set (SK_RESET = 0x03), so "calls the scan only then" names the opposite condition; the write does nothing when the two low bits are **not** zero.
- `pokey:register:0x0B:write` row 9 **over** — "eight pots" is the loop bound at `pokey.cpp:1287`, outside the quoted 1280-1282 and 1304-1310 (true around: `pokey.cpp:1287`).
- `pokey:register:0x0E:write` row 8 **vs** — the `IRQ_SEROC` exception departs from row 2's "0 disable, corresponding IRQST bit is set to 1" (20801), so the note names a differing part and is not an `extra`.
- `pokey:register:0x0E:write` **agrees mame 2** **agrees-no** — the cited 1110 stores the mask only; the row's second half (a disable sets the IRQST bit to 1) is at `pokey.cpp:1104-1108`, which the verdict does not cite.
- `pokey:register:0x0F:write` row 17 **wrong** — `pokey.cpp:1149-1150` set `m_serin_shift = 1` and `m_serout_shift = 1`, so the serial shifters are not cleared (zeroed) as the sentence says.

Files written: `reader/reader.tsv` (145 lines: 122 rows, 23 closures), `reader/times.tsv`.