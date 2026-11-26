SLICE
mame-snd2-03 of lane mame-snd2: the `ym2203` register dictionary, registers 0x40 to 0xB3. I added 11 entries to the existing `ym2203.json`, which already held the 18 entries of slice 02.

WRITTEN (11)
ym2203:register:0x40..0x4F, 0x50..0x5F, 0x60..0x6F, 0x70..0x7F, 0x80..0x8F, 0x90..0x9F, 0xA0..0xA3, 0xA4..0xA7, 0xA8..0xAB, 0xAC..0xAF, 0xB0..0xB3.
- Rows: 37 `doc`, 22 `mame`.
- MAME notes: 13 `place`, 8 `extra`, 1 `differs`.
- Verdicts: `agrees` on 11 doc rows, `differs` on 1.

NOT WRITTEN
None.

CHECK
I ran `rows check` on `ym2203` both ways:
- `--partial`: exit 0. Output in `check-ym2203-partial.txt`.
- Without `--partial`: exit 0 (29 entries, 0 faults). All 193 official lines are now held. Output in `check-ym2203.txt`.

The 18 earlier entries and `callees.json` are byte-for-byte as I found them (compared against a backup).

Audit: one `opt-postwork-auditor` pass on sonnet. I verified each finding by reading the lines.
- **Fixed:**
  - The 0xA8 `differs` note quoted line 202 (`enable_timer_b`) instead of `multi_freq` at line 199. I re-quoted it and removed an unsupported "only".
  - The 0xA8 comment row attributed a comment line to "A0 to A6" with no support in the lines. It now says the lines have no address beside them.
  - The latch notes (0xA0 and 0xA8) claimed what fills the latch, which their lines do not show. They now say only that the latch byte is copied.
  - The 0x40 offset row now also quotes the `byte()` line that adds the offset to 0x40.
- **Kept:** the auditor said the `agrees` verdicts on the comment and label rows prove only that the write is stored. This is the convention slice 02 used, and it follows the mandate's rule that a purpose row is closed on the store.
- **Kept:** the auditor doubted that the 0xA8 `differs` is observable. The row's text says "three channels", and MAME applies the three frequencies to operators of channel 2 only. The doubt is whether that wording difference counts.

DOCUMENTS
- Found: none new.
- Added: none. The YM2203 data sheet was already in the table.
- NEEDS-OCR: none.

OLD ENTRY WRONG
None. I did not compare the old dictionary line by line. It was only a list of what to write.
- The data sheet lists addresses A0 to A2, A4 to A6, A8 to AA, AC to AE and B0 to B2. The key ranges ending in 3, 7, B and F come from the entry ids, so I kept them.
- MAME ignores writes to those fourth addresses (0xA3, 0xA7, 0xAB, 0xAF). I wrote that as `extra` notes.

QUESTIONS
- **The check forces a store verdict onto label rows.** `rows check` says "a register needs a row on read or write". For 0xA4 and 0xAC, whose only own lines are the table's address and label cells, the only `write` row possible is a label line, and its `agrees` can only be closed on a store. A check that accepted an `is` row there would give a more honest dictionary. It blocks no row now, because I wrote them under the current rule.
- **The 0xA8 `differs` row.** My note says MAME gives three frequencies to channel 2's operators when 0x27 bits 7 and 6 are not 0, against the document's "three channels". The check accepts it. A reader may call it a wording difference, not an observable one.

CALLEES
No decision added or changed.

I also launched an empty workflow by mistake while waiting for the audit. It ran no agents and cost nothing.

Files are in /Users/marcos/.local/state/scry/kb-groups/lanes/mame-snd2/mame-snd2-03:
- review-ym2203.txt
- counts.md
- times.tsv
- check-ym2203-partial.txt
- check-ym2203.txt