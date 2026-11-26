SLICE dx-doserr-01

I read 123 rows: 101 `doc` rows (100 entries, plus the second `doc` row of entry 65) and 22 `dosbox-x` `place` notes. There are no `agrees` or `unfollowed` closures to read. The 10 closures in the slice are `version` or `see-also` closures. I checked that their lines are other products or cross-references, and I didn't give them verdicts.

- `ok`: 122
- `over`: 1
- `wrong`, `vs`, `party`, `agrees-no`, `unfollowed-no`, `unreadable`: 0

How I checked: I read the whole `review-dos-errors.txt` and compared the sentences against the real source lines (INTERRUP.G 8134-8260 and `dos_inc.h` 440-470). I also ran a script over all 101 `doc` rows. It confirmed that each row's code (hex and decimal), its quoted text and its "marked …" tags appear in its own quoted lines. It flagged only the row below.

The one line that is not `ok`:
- `dos-errors ibm-pc:error:65 row 2 over`: the sentence says "Under the heading "OEM network errors (INT 24)"", but its lines (INTERRUP.G 8199-8200) hold no heading. (true around: rbil61:INTERRUP.G 8183-8200)

I wrote `reader/reader.tsv` and `reader/times.tsv` in the reader folder. A harness-made `reader/times.tsv` already held the start time, so I appended the end time to it.