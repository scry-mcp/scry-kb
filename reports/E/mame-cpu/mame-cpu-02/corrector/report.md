SLICE: mame-cpu-02

FIXED: 3
- `v30:vector:0` row 101: I widened the quotes to `necinstr.hxx` 750-756 and `necmacro.h` 181-182, 196-197, 211-212 and 226-227. They now show the zero-divisor branch and the overflow tests. The sentence is unchanged.
- `v30:vector:0` row 102: the quotes are now `nec.cpp` 324 (the `nec_interrupt` header), `nec.cpp` 330-331 and `necpriv.ipp` 118-120. I removed "PSW" from the sentence, which now says "bits 8, 9 and 15 of the word it builds".
- `v30:vector:1` row 102: same quote and wording change, with bits 8 and 9 only.

KEPT: 1
- `m6809:vector:0xFFF6` row 105 (reader said `vs`: `extra` is the wrong class):
  - Official lines 2781 and 2793-2795 are already rows 4 and 9, both closed `agrees` on the code.
  - Row 105 says only that the FIRQ label has a second arm, chosen by `firq_saves_entire_state()`, and that `m6809.h` 277 returns false. No behaviour of this device differs, so `differs` and `absent` do not fit.
  - The arm is the "more" that row 4's `agrees` (`base6x09.lst` 21-30) cites, and the format sends that to an `extra` note.
  - The reader marked this low confidence.

CHECK (`rows check --partial`):
- `m68000-vectors`: exit 0, 34 entries, 0 open, 0 faults.
- `m6809-vectors`: exit 0, 7 entries, 0 open, 0 faults.
- `v30-vectors`: exit 0, 5 entries, 0 open, 0 faults.

I stamped the new quotes with `rows quote --stamp` and regenerated the three `review-<dictionary>.txt` files in the slice folder. `corrections.tsv` is in the corrector folder.

ALSO CHANGED (rows the reader marked `ok`):
- `v30:vector:2` row 101:
  - The sentence made `execute_set_input` set `NMI_IRQ`, but that store is in `set_nmi_line`.
  - The quotes are now `nec.cpp` 406-416 (all of `set_nmi_line`) and 368-372 (`external_int` down to the `nec_interrupt` call).
  - The sentence now matches them.
- `v30:vector:2` row 102: I dropped "only", which no cited body shows, and the name `execute_run`, which no cited line holds. The row now states the condition and the decrement as the lines show them.

I checked the other negations and `agrees` in the slice with the same slip in mind and found nothing else. That covers the `m6809:vector:0xFFFC` rows 105 and 106 and the m68000 TRAP rows. I read the lines and ran no test beyond `rows check`.

QUESTIONS: none.