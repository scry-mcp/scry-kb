Done. Everything the reader flagged was right and is fixed; the dictionary checks green.

**SLICE**: mame-e2-sound-15 (dictionary `ymf278b`, 17 entries of `entries.tsv`, all in `pkg/knowledge_rows/ymf278b.json`).

**FIXED**: 7 (all seven `over` lines of `reader.tsv`; none kept).

- `0x03:write` row 1 — sentence kept; quotes widened with `ymfm_pcm.h` 210-218 (`memory_address_autoinc` returns `memory_address()`) and `ymfm_pcm.cpp` 679-680 (that value is the address handed to `ymfm_external_read`), so "external" is on the lines.
- `0x04:write` row 1 — same widening as `0x03`.
- `0x05:write` row 1 — same widening as `0x03`.
- `0x06:write` row 1 — quotes widened with `ymfm_pcm.cpp` 679-680 and 693-696, the external read and write through 0x06, beside the getter at `ymfm_pcm.h` 181.
- `0x68..0x7F:write` row 7 — sentence trimmed to what 340-342 show: "The output channel selects the pair of output samples the channel's left and right are added to." The count "two" is gone because the quote shows a doubled index and two consecutive outputs, not the array's size.
- `0x80..0x97:write` row 2 — added `ymfm_pcm.cpp` 266-268 (`m_lfo_counter += m_cache.lfo_step`) so the counter is on the lines.
- `0xC8..0xDF:write` row 3 — added `ymfm_pcm.cpp` 124-127 (attack, decay, sustain and release rates all go through `effective_rate`) beside 149-156.

**KEPT**: 0.

**CHECK**: `ymf278b` `rows check --partial` exit 0 (17 entries, 283 items, 0 open, 0 faults); `rows check` without `--partial` also exit 0. `review-ymf278b.txt` regenerated in the slice folder; `corrections.tsv` in this folder.

**ALSO CHANGED**: two rows no reader refuted, same slip (a number in the sentence its own quote did not show):
- `0x38..0x4F:write` row 2 — "ten-bit F-number" added the quote `ymfm_pcm.h` 189, which proves the 7+3 bits.
- `0x08..0x1F:write` row 7 — "22-bit base address" added the quote `ymfm_pcm.cpp` 411-414, the load's own comment and first byte.

The rest of the slice's notes have no such gap: every other number ("eight step values", "-18 dB", "ten-bit" in `0x20` row 3, 0..7 panpot) is inside its own quoted span, and there is no `agrees`, `unfollowed` or negation row in this dictionary.

**QUESTIONS**: none. One note for whoever reads the lane: the review prints long source lines cut at about 113 columns (`ymfm_pcm.h` 180 and 189 both cut), so a line's tail is invisible in `review-*.txt`; the reader evidently opened the sources, as its notes quote parts beyond the cut.