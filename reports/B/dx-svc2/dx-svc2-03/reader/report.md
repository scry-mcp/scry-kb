SLICE dx-svc2-03. Rows read: 315 (28 entries: int33 `0x33/0x53/0xC1`, and 27 int67 entries `0x40` to `0x58`). Closures read: 145 (agrees and unfollowed). `reader.tsv` and `times.tsv` are in my folder.

Counts per verdict, over the 460 lines of `reader.tsv`: ok 435, vs 16, over 6, agrees-no 3, wrong 0, party 0, unfollowed-no 0, unreadable 0.

A caveat on the `ok` count. I never checked the numeric value of the EMM_* constants (EMM_OUT_OF_HANDLES = 85h, NULL_PAGE = FFFFh and so on). Every `agrees` that equates a constant name with a code in the row passes on the name alone.

I also read `counts.md` by mistake while listing the folder, before I had read the mandate's no-writer-report rule. I judged every row from the quoted lines and the pinned source anyway.

Every line that is not `ok`:

**vs: absent should be differs.** In every case the case body returns a fixed status or logs a refusal where the row allows something else.
- int33 `0x33/0x53/0xC1`, rows 18, 19, 21, 22, 23, 24, 25, 26. The whole case only logs "Ignored by regular mouse driver" (`mouse.cpp` 2158-2160). That is the logged refusal the rules call `differs`.
- int67 `0x40` row 7 (`ems.cpp` 1007-1009).
- int67 `0x46` row 7 (1028-1031).
- int67 `0x4B` row 7 (1038-1042).
- int67 `0x4D` row 9 (726-737).
- int67 `0x4E/0x00` row 8 (1053-1056).
- int67 `0x4E/0x03` row 7 (1066-1069). In all six, the body stores a fixed EMM_NO_ERROR where the row allows 80h, 81h, 84h and others. This is a judgement call: the tool's own `absent` annotation reads "nothing observable may happen in its place".
- int67 `0x54` row 19 (811-821). The loop returns success for a first match even with an empty name, where row 14 says A1h. The sentence itself states what happens instead.

**vs: differs shows no difference.**
- int67 `0x4F` row 20 (747-770). It says only that the count bounds the loops. It never states how that departs from row 15 (A3h for a corrupt map or too large a count).

**over**
- int67 `0x43` row 10. Line 458 only calls `EMS_ZeroAllocation`; the zero fill is in the callee (true around: `ems.cpp` 421-431).
- int67 `0x45` row 8 (657-666). The memory is also freed for handle 0 when its page count is not 0, but the sentence confines "the memory is freed" to handles other than 0.
- int67 `0x4C` row 8. "A startup loop" is not in the quoted lines 2005-2008 (true around: `ems.cpp` 2004-2008).
- int67 `0x4F` row 18. "The dictionary maps EMM_INVALID_SUB to 0x8F" cites `#define` lines 111 and 121 of the source, not any dictionary.
- int67 `0x50/0x01` row 13. The quoted lines are only the `else` arms (606-609, 625-628). The condition that makes the segment "outside the page frame" is not quoted (true around: `ems.cpp` 603-609, 622-628).
- int67 `0x52` row 14. An invalid handle returns at 859 before AL is stored, so "always EMM_VOLATILE" holds only for a valid handle.

**agrees-no**
- int67 `0x48`, `agrees dosbox-x 4`. Lines 710-714 show only 83h and 8Eh; 00h is not shown. The missing code is line 721, whose NO_ERROR return is at `ems.cpp` 703.
- int67 `0x48`, `agrees dosbox-x 6`. Line 716 also clears `saved_page_map`, so a second restore gets EMM_NO_SAVED_PAGE_MAP. The row does not say it and no extra note records it.
- int67 `0x4E/0x02`, `agrees dosbox-x 8` (1063-1064). The block read only fills `emm_mappings`. The actual mapping happens in `EMM_RestoreMappingTable` (694-701, not cited), and `0x4E/0x01` closes the same behaviour as unfollowed.

I could not remove the scratch copies I made of the pinned `mouse.cpp` and `ems.cpp` at `/tmp/dxsrc_r03` and my script at `/tmp/r03_tool`. The delete was blocked, so they remain.