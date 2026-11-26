**SLICE**: dx-int21-01 (dictionary `int21`, 28 entries, 40 non-`ok` reader lines).

**FIXED**: 36.

**KEPT**: 4. Each is the same tool limit, and the line that shows it is in `corrections.tsv`.
- 0x04 `unfollowed` row 6 and 0x05 `unfollowed` row 6. The reader is right that the body stores no register, so these are the "nothing returned" case. But `rows check` refuses `agrees` with `nothing` over a body that calls `IO_WriteB` or `Putchar`. The callee table only allows `none:<log|libc|accessor|macro|copy|assert>`, and none of those says a device or port write.
- 0x13 `agrees` row 4 and 0x17 `agrees` row 6. The reader is right that the lines do not show the conditions (no match, read-only, locked). Those conditions live in `DOS_FCBDeleteFile` and `DOS_FCBRenameFile`, which the table leaves to the engine and the entry holds as no region.
  - `unfollowed` over the call and its `else` store is refused, because line 1504 or 1522 stores AL and holds no call.
  - Citing the callee's own lines is refused, because they close no listed item.
  - So the `agrees` still says only that AL is FFh when the call returns false.

**CHECK**: `int21`: `rows check --partial` on the 28 entries of the slice ended at exit 0 (0 faults, `corrector/check-final.txt`). The same check over the whole dictionary ends at exit 1, with 7 faults, all in entries outside this slice. `check-int21.txt` shows the same 7 from before my edits.

**ALSO CHANGED** (rows no reader refuted):
- 0x17 row 2: the closure moved from `unfollowed` to `agrees` on line 1521. It is the same slip the reader found in 0x09 row 2: DS:DX handed to the call. The sibling entries 0x0F, 0x10, 0x12 and 0x16 already close their DS:DX row that way.
- 0x0E row 13: quote widened to `dos_files.cpp` 370-374, the whole body, because the sentence says a drive number leaves the default drive as it was.
- Closures changed because a row takes one class or a line cannot be claimed twice:
  - 0x0C/0x01, /0x06, /0x07, /0x08 and /0x0A: the `key` closure over line 1443 went, since row 4 now claims it.
  - 0x0C: the `structure` closure over 1455-1456 was narrowed to 1455.
  - 0x0F: the `structure` closure over line 1479 went.

**Files written**: `corrections.tsv` and `check-final.txt` in `corrector/`, and `review-int21.txt` regenerated for the whole dictionary (43 entries, as before). `callees.json` is unchanged. I wrote the scope file `/private/tmp/claude-501/scope/308ffa72-0b93-4b6f-9415-efe497207a29.json` for the edits.

**QUESTIONS**:
- Do you want a callee class for "device or port write" that counts as doing nothing to registers? It would unblock the two `nothing` rows (0x04 and 0x05). It changes the global fixed set of the check, so I did not touch it.
- For the conditions in 0x13 and 0x17, do you want `DOS_FCBDeleteFile` and `DOS_FCBRenameFile` followed (`open`, with their bodies as regions of the entry)? I did not do it: it adds about 100 lines per body that need their own rows, and it is a plan of its own.
- 0x16 row 2 says "wildcards are not allowed" and is closed `agrees` on the call line. That clause is advice to the program, which the lines cannot show, and the reader left it `ok`. Splitting it into an `is` row would renumber the rows, so I left it.