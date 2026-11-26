SLICE
dx-g7-gus-03, lane dx-g7-gus, dictionary `gus` (Gravis UltraSound ports and GF1 registers), entries `ibm-pc:register:0x8E` and `ibm-pc:register:0x8F`.

FIXED (6)
- `0x8E` row 1 (`over`): the sentence now states only what line 1099 says, "Register 0x8E is the Active Voices register." The Read and Width columns ("read register", "eight bits wide") come from lines 1067-1069, which belong to entry 0x00's official region; quoting them from here reds the check ("1067 is claimed by row 1, 2 and closed as elsewhere: one of the two", rc=1).
- `0x8E` row 2 (`over`): no direction line is quotable in this entry, so the `read` row now carries the other fact of line 1099, "The Active Voices value is voice independent." The `agrees` on gus.cpp 911-913 stays as its verdict (one shared value for every voice), which a register entry is required to have ("a register needs a row on read or write").
- `0x8E` row 4 (`over`): widened the quote with gus.cpp 911-913, where `0xE0|(ActiveChannelsUser-1)` with the reset's 14 gives 0xED; 716-717 alone show only the two counts.
- `0x8F` row 1 (`over`): "eight bits wide" is the table's Width column, not quotable here; the sentence now says what lines 1303 and 1101 say.
- `0x8F` row 4 (`over`): the sentence now keeps line 1337's own words, "A read clears the associated IRQ bits of the interrupting voice"; 1291 and 1147 name them as ramp and wavetable but belong to entries 0x0D and 0x00 and cannot be quoted from this entry. The `agrees` on 982-983 still clears that channel's ramp and wavetable bits.
- `0x8F` row 8 (`over`): widened the quote to 976-977 (the 0x8F case), 984 (the clear), 870-871 (bits 5 and 6 set as ramp/wave IRQ), 1501 and 1535 (case 0x206 returns the effective status) and 774-783 (that status reads IRQStatus bits 5-6).

KEPT (1)
- `0x8E` row 3 (`vs`): the reader wants `differs` on the 2.6.2.15 doc row. That row lives in entry 0x0E, and `differs` must name a `doc` row **of this entry** (`verdict.py:22-26`: `r.row not in docs` is the fault); adding 1295-1301 here with an `elsewhere` closure reds the check ("datasheet:...:1297 is claimed by row 3 and closed as elsewhere: one of the two", exit 1). The operative `extra` test is the entry's own official region (`docs/new-emulator.md:475`), and line 1099 does not speak of the bit layout, so `extra` is correct and is the only class the check accepts here.

CHECK
- `gus`: `rows check --partial` exit 0 (45 entries, 0 open, 0 faults). Run without `--partial` it still exits 1 on the pre-existing `0x307` → `0x43` parent fault the writer reported, which is another slice's entry and was not touched.

ALSO CHANGED
- None: the sweep over the slice's other `agrees`, `unfollowed` and negations found no further row to change.

QUESTIONS
1. Two phrasings of the `extra` test disagree: writer.md's reader list says "no official line of the entry **or of the dictionary** speaks of its subject", while `docs/new-emulator.md:475` says "no line of the entry's **official region**, read whole". Row `0x8E` 3 is blocked by this: under the first it is a `differs`, under the second an `extra`, and the check only accepts the second. Which governs?
2. Structural, for the coordinator: the read/write table paragraph and header (1067-1071) belong to entry 0x00's region, so no other read-alias entry (0x8E, 0x8F, the rest of 0x80-0x8F) can quote the Read/Width columns that define it as an alias. The check forbids both remedies available inside a slice (overlapping regions, and `elsewhere` plus a quoting row). Ownership of 1067-1069, or a rule for shared official lines, has to be decided above the slice.

Files left: `corrector/corrections.tsv`, `corrector/check-after.txt`, and the regenerated `review-gus.txt` in the slice folder.