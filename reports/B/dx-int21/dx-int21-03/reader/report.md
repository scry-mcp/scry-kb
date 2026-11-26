SLICE dx-int21-03: 28 entries, from 0x21/0x33 to 0x21/0x42, dictionary int21.

- **Rows read:** 333 rows, in 334 verdict lines. Row 15 of 0x21/0x33/0x06 has two lines, one `vs` and one `over`.
- **Closures read:** 114 (agrees and unfollowed).
- **Verdicts:** `ok` 395, `over` 42, `agrees-no` 5, `vs` 4, `unfollowed-no` 2. `wrong`, `party` and `unreadable` did not occur.
- **Coverage check:** I compared my rows and closures against each entry's printed review; none are missing and none are extra.
- **Files:** `reader.tsv` and `times.tsv` are in `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-int21/dx-int21-03/reader`.
- **Seed folder:** I did not open it. These entries were judged as they stand in the review file.

The `over` verdicts fall into recurring causes. The fix is a wider quote, so the `(true around: file:lines)` note is on each line below.

- **Bare error numbers.** The sentence says `0x04`, `0x05`, `0x06`, `0x0C` or `0x10`, but the quoted lines only show the constant name (`DOSERR_*`).
  - Where the sentence pairs the number with the name ("0x05 access denied") I counted it `ok`.
  - `0x21/0x3A` rows 10 and 11, `0x21/0x3D` rows 30, 31, 32 and 34, `0x21/0x3E` row 13, `0x21/0x3F` row 16, `0x21/0x40` row 20, `0x21/0x41` row 18 and `0x21/0x42` row 15 are in this group.
  - `0x21/0x3D` row 14 is similar: value 3 needs the OPEN_* enum values.
- **Order or context claims.** The lines cited are two or three assignments or branches, and "before", "while it runs", "after a failed open" or "first" comes from lines not quoted.
  - This covers `0x21/0x39` rows 11 and 12, `0x21/0x3A` row 9, `0x21/0x3C` rows 16 to 20, `0x21/0x3D` rows 26, 27, 35 and 36, `0x21/0x3E` row 11, `0x21/0x3F` row 19, `0x21/0x40` rows 16, 18 and 19, `0x21/0x41` rows 11 and 19, and `0x21/0x42` row 14.
- **Version header not quoted.** In `0x21/0x38`, rows 2, 3, 4 and 10 say "In DOS 2.x" or "In DOS 3.0+". Those headers are lines 6090 and 6098, which the rows do not quote.
- **Others.**
  - `0x21/0x33/0x00` row 4: "starts from the `break` setting" is not in 4492-4495 (true around: dos.cpp 4491-4495).
  - `0x21/0x33/0x06` row 15: the names `set_ver` and "start-up" are not in the quoted lines.
  - `0x21/0x36` row 14: "otherwise it asks AllocationInfo" is at dos_files.cpp 1789-1790.
  - `0x21/0x3D` rows 16, 18 and 20: bit 3 reaching the drive, the "only with share on" negation, and mode 7 are not shown by the cited lines.

Lines that are not `over`:

- **`vs`**
  - `0x21/0x33/0x06` row 12: `differs` shows no difference. Nothing in src or include ever assigns `dos.version.revision`, so DL is always 0.
  - `0x21/0x33/0x06` row 15: it is an `extra`, but official lines 5602-5603 and 5633-5635 speak of SETVER changing the version, so it should be `differs`.
  - `0x21/0x36` row 15: official row 3 says when AX is FFFFh, so the extra is a `differs` of row 3.
  - `0x21/0x3E` row 15: row 4 says AX is destroyed (left open), so setting AL to the reference count departs from nothing.
- **`agrees-no`**
  - `0x21/0x37/0x01` agrees row 6: line 1941 is a store of AL, which "ignore the call" does not say.
  - `0x21/0x37/0x02` agrees row 2: only the "nonzero" half is done, and the 00h half is not.
  - `0x21/0x3B` agrees row 2: the 64-byte limit is not shown, since the copy is bounded by DOSNAMEBUF.
  - `0x21/0x3B` agrees row 6: the third place (690-691) holds no error store. The store is line 689.
  - `0x21/0x3B` agrees row 7: "default drive not changed" is a negation that needs the whole body (670-691).
- **`unfollowed-no`**
  - `0x21/0x3C` row 8 and `0x21/0x3D` row 5: the call at 2005 and 2069 goes into `DOS_CreateFile` and `DOS_OpenFile`, whose bodies belong to this entry. The handle store is at 1307 and 1324 for `0x21/0x3C`, and at 1385 and 1416 for `0x21/0x3D`. These should be `agrees` or a note.

The full line for each is in `reader.tsv`.