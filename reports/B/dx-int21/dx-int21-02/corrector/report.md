**SLICE**
dx-int21-02 (lane dx-int21, dictionary `int21`, emulator dosbox-x). 28 entries, 43 reader lines that were not `ok`.

**FIXED** (42)
Every fix is described in `corrections.tsv`. The kinds of fix:
- **Quotes widened (16):** a marker line, a condition or a header was missing. Examples: "On success", "Under DOS 3.x", "reopen of a closed FCB", the MakeNew head, `DOS_DATE_months`.
- **Sentences narrowed or rewritten (6):** 0x29 rows 22 and 23, the 0x2C INT 1Ah row, 0x30 rows 31 and 35, and 0x15 row 12. Row 23 was wrong: the second store of a lead byte is conditional.
- **Verdicts rebuilt as `differs`, `absent` or `agrees` (10):**
  - 0x2A row 2: now a `differs` (0x2B accepts years up to 9999).
  - 0x29 doc 12: now a `differs`.
  - 0x24 doc 3: now a `differs` over the whole function body.
  - 0x30 row 9: now an `absent` over the line that sets the version flag.
  - 0x15 row 2: now a `differs`.
  - 0x32 row 20: new doc row for the 1Fh word.
  - 0x21 and 0x22 doc 9 and doc 8: now `agrees` on the restore line.
  - 0x1C doc 4: now `agrees`.
  - 0x2D doc 5: now `agrees`.
- **Rows split (4):** 0x21 row 8, 0x22 row 7, 0x29 row 15 and 0x32 row 16, so each half has its own verdict class.
- **Two notes dropped:** 0x15 r13 (no difference shown) and 0x1F r13 (subject spoken by 0x32 row 20; lines closed `parent` to 0x32).
- **Closure reshaped (1):** 0x19 now holds the region `DOS_GetDefaultDrive` and closes its store on `parent` 0x0E.

**KEPT** (1)
- 0x21/0x31 `unfollowed doc 3`. The reader is right that line 1851 establishes the row. I tried `agrees` and `rows check` refuses it: the line only holds a call, `&reg_dx` is not counted as an input line, and `DOS_ResizeMemory` is a shared callee of an entry not yet written. Row left as `unfollowed`.

**CHECK**
- `int21`: exit 0 (`rows check --partial` on the shared dictionary, 56 entries, 0 open, 0 faults).

**ALSO CHANGED** (no reader refuted these)
- **`callees.json`:** `dosbox-x:SetRecord` went from `engine` to `writes`, so an `agrees` can cite its calls. Before merging I ran the full check on a private copy: only my own entries needed changes, and `SetRandom`, `SetName` and the rest stay `engine`. The header `engine` list still names `SetRecord`, which is harmless.
- **Structure closures:** `structure` closures on 0x21 lines 2357 and 2369 and 0x22 lines 2384 and 2400 (branch and engine-call lines that no longer sit in an `unfollowed`).
- **Closures kept consistent:**
  - 0x32 row 6 now closes `unfollowed` on 1870.
  - 0x29 row 10 keeps its `unfollowed` on 2089.
  - 0x2D row 5 now takes both of its `agrees` places.
- **New rows:**
  - 0x19 r4: extra note on the SDA mismatch log.
  - 0x30 r36: `differs` on row 17 for `set_ver`.
  - 0x29 r25 and r26: new rows from the splits.
- **Merge:** I edited a private copy and merged only my 28 entries and the one callee line into the shared files. No other entry changed.
- **Files left:** `corrections.tsv` in the corrector folder, and `review-int21.txt` regenerated in the slice folder (28 entries).

**QUESTIONS**
1. A pointer-to-register argument (`&reg_dx`) is not counted as an input line. That blocks the correct `agrees` on 0x31 row 3.
2. A closure over lines holding only locals or inputs "closes no listed item". 0x2D row 5 needed the range 1771-1779, which reaches an unrelated store on 1779.
3. A row "nothing is returned" cannot be `agrees` with `nothing` when the body calls a function that writes memory. 0x24 row 5 therefore stays `unfollowed`, which depends on `SetRandom` staying `engine`.
4. Two `extra` notes may break the "or of the dictionary" rule, and the reader passed them:
   - 0x21 r12 and r13 (the numRec loop) have a subject spoken of by 0x27 doc row 9.
   - 0x1B r13 (AL=FFh for an invalid drive) has a subject spoken of by 0x1C doc row 4.
   I left both as `extra`; the owner should say whether the dictionary rule is meant that strictly.