SLICE dx-svc1-02 (lane dx-svc1, dictionary int2f, 28 entries)

- Rows read: 251.
- Closures read: 66.
- Verdicts: ok 279, over 22, vs 5, agrees-no 4, unfollowed-no 7. Wrong, party and unreadable: 0.
- Files: `reader.tsv` (317 lines) and `times.tsv` are in the reader folder. `times.tsv` has start and end timestamps, because I overwrote the file the dispatch had left there.

Below, `L` is an RBIL source line, plain numbers are DOSBox-X lines (`dos_misc.cpp`, `dos_mscdex.cpp`, `xms.cpp`), and entries are named by their key.

**Not ok**

- vs
  - 4A/01 row 7: true (`dos.cpp` 207 and 213, major<5 returns 0), but L7259 "DOS 5+" speaks of the version and the program sees the "not using HMA" reply, so it is not `extra`.
  - B8/00 row 10: `reg_bx = 8` clears bits 6, 2, 7 and 1, and row 5 only defines those bits, so nothing differs. It fits an `agrees` closed on the store.
  - 43/00 row 7: a program sees a fixed AL=80h where the row says "not 80h". That is `differs`, not `absent`.
  - 15/03 row 9 and 15/04 row 9: `CF` set plus `AX`=`DOSERR_INVALID_DRIVE`, and that constant is 15 (000Fh, `dos_inc.h:461`), so nothing shown departs from row 5. "(15)" is also not in the lines.
- agrees-no
  - 4A/33, closure on row 2: 953-954 store AX=0, but the "7.00 and later" condition is line 952 (`if (dos.version.major > 6)`), which is not cited.
  - B8/00, closure on row 2: line 870 shows only `return false`. AL=00h comes from AX=B800h being the call, which line 869 shows and the closure does not cite.
  - 15/0E, closure on row 4: 1547 stores the constant 0x100 with the comment `// preference?`. The get condition (1545-1546) is not cited, and a fixed constant is not shown to be "the preference settings".
  - 15/0E, closure on row 9: 1551, 1555 and 1559 store the error constants by name, but the row's values 1 and 15 are not in the lines (`dos_inc.h:446,461`).
- unfollowed-no (the line establishes the effect)
  - 1487 `CALLBACK_SCF(false)` carries the comment "carry flag cleared for all functions", so it is an `agrees` through a writing call. Entries: 15/02 row 6, 15/03 row 6, 15/04 row 6, 15/05 row 8, 15/08 row 9, 15/0E row 10.
  - 15/05 row 6: 1509 `if (!success) CALLBACK_SCF(true)` holds both the error condition and the carry write.
- over, `true around` where reading around shows it true
  - 4A/11 row 16: "so bit 15 is not set". The lines show only that DX is not stored, and DX keeps the caller's value.
  - 4A/33 row 14: "passing the call on" is not in 951-958 (true around: `dos_misc.cpp:99-102`, `INT2F_Handler` tries the next handler on false). The AX part matches row 8, so only the pass-on is a difference.
  - B8/00 rows 4 and 5: "When AL is nonzero" is not in the quoted lines (true around: `INTERRUP.M 5297-5300`).
  - 15/02 row 8, 15/03 row 8, 15/04 row 8: line 1500 shows the `pos` argument, but not that it is an offset "of the volume descriptor" (true around: `dos_mscdex.cpp:778-791`).
  - 15/02 row 10: "(15)" is not in the lines (true around: `dos_inc.h:461`).
  - 15/05 row 1: L6023 says only "READ VTOC". The expansion "volume table of contents" and the word "entry" are not in it.
  - 15/05 row 11: "plus DX" needs 1507 (true around: `dos_mscdex.cpp:733,1507`).
  - 15/05 row 12: the values 21 and 11 (`dos_inc.h:456,466`), `AX` (line 1508) and "CD001 at offset 1" (line 746) are not in the cited lines.
  - 15/08 row 12: "(15)" and "never 0x15" need the constants (true around: `dos_inc.h:461,466`).
  - 15/09 row 14: "(1)" is not in 1528-1529 (true around: `dos_inc.h:446`).
  - 15/0B, 15/0D and 15/0E row 1: "in MSCDEX 2.00 and later", but the line reads "CD-ROM v2.00+" and does not contain "MSCDEX".
  - 15/0E rows 3 to 6: "for the get subfunction" and "for the set subfunction" are not in the quoted lines (true around: `INTERRUP.K 6107-6116`).
  - 15/0E rows 12 and 14: "AX=1" is not in the lines (true around: `dos_inc.h:446`).

One class call I left as `ok` and the lead may want to look at. The `absent` notes in 4A/10, 4A/11, 4A/16, 4A/17 and 4A/18 say the case "keeps the 0x4A.. that selected it". I read them as nothing observable happening, since the log line cannot be seen by the guest. If the rule counts the "Unhandled ..." log as a logged refusal, they would all be `vs`.