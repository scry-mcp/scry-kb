SLICE: dx-svc2-03 (dictionaries int33 and int67, emulator dosbox-x)

FIXED: 25. All 25 non-`ok` lines of `reader.tsv` were right; none was kept.
- **vs, absent to differs (16):** int33 `0x33/0x53/0xC1` rows 18, 19 and 21-26. int67 `0x40` row 7, `0x46` row 7, `0x4B` row 7, `0x4D` row 9, `0x4E/0x00` row 8, `0x4E/0x03` row 7 and `0x54` row 19. The sentences now say what the emulator does instead (logs the refusal, or stores EMM_NO_ERROR where the document allows other statuses).
- **vs, int67 `0x4F` row 20:** now `absent` over the whole function (741-792, cited in five places).
- **over (6):**
  - `0x43` row 10: quote widened with the `EMS_ZeroAllocation` body.
  - `0x45` row 8: sentence rewritten.
  - `0x4C` row 8: "startup" dropped.
  - `0x4F` row 18: the "dictionary" wording replaced by what lines 111 and 121 define.
  - `0x50/0x01` row 13: the condition is now quoted (598, 603-609, 622-628).
  - `0x52` row 14: restricted to a valid handle.
- **agrees-no (3):**
  - `0x48` row 4: region `EMM_RestoreMappingTable` added and line 703 (the 00h return) cited; its lines 694-701 are closed `parent` of `0x4E/0x01`.
  - `0x48` row 6: new `extra` row 10 for the saved-page-map flag the call clears.
  - `0x4E/0x02` row 8: closure changed from `agrees` to `unfollowed` on line 1064, as `0x4E/0x01` already does.

KEPT: 0

CHECK:
- int33: `rows check --partial` exit 0 (57 entries, 0 open, 0 faults).
- int67: `rows check --partial` exit 0 (27 entries, 0 open, 0 faults).

ALSO CHANGED (no reader refuted these):
- int67 `0x47`: new `extra` row 10 for the saved-page-map flag the call sets. It is the same slip as `0x48` row 6.
- int67 `0x58` row 14: the negation "no array written" now cites the whole case body (1123-1133).

No other entry of either dictionary changed. I compared them against copies taken before editing.

Two checks I ran myself:
- **Constants:** the reader had not checked the numeric values of the EMM_* constants. I compared them with the `#define` lines (107-126) against the status codes of every "status can be" row of the slice. Every code those rows cite matches.
- **`0x50/0x00` row 10 (`absent`):** I left it unchanged, since the reader did not flag it. The case returns the callee's status rather than a fixed value, so I judged `absent` still fits.

Files left in the corrector folder: `corrections.tsv` (27 lines: 25 reader lines plus the 2 extra rows above), `check-int33.txt` and `check-int67.txt`. `review-int33.txt` and `review-int67.txt` are regenerated in the slice's folder.

QUESTIONS: none.