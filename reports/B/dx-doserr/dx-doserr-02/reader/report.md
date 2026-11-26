SLICE dx-doserr-02 (lane dx-doserr, dictionary dos-errors)

- Rows read: 97, across 95 entries. There are 96 `doc` rows and 1 more `doc` row on entry 188.
- Verdict closures read: 0. No `agrees` or `unfollowed` closures exist in this slice, and no entry has a dosbox-x note.
- Other closures: 19 `version` and `elsewhere` closures, looked at but not counted as verdicts.
  - 5 `version` closures: 116, 160, 163, 164 and 180.
  - 14 `elsewhere` closures: 189 to 202, with 188 as owner. The owner's row 2 (the note about the shifted codes) holds those lines.
- Verdicts: `ok` 97; `over`, `wrong`, `vs`, `party`, `agrees-no`, `unfollowed-no` and `unreadable` 0.

How I checked, by running it. I wrote a script that compared each row's sentence with its quoted lines. It matched 96 of the 97 rows. For each one it checked the hex code, the decimal code, the quoted description, the version marks and, where the sentence names one, the heading. There were no mismatches. I read row 2 of entry 188 by hand against lines 8361-8364. I also read around the quotes in `INTERRUP.G` 8218-8366. The headings at 8223, 8275 and 8303 have no other heading between them and the codes they govern. That supports the wording "Under the heading" for 116-149 and "After the heading" for 150-159. "After a separator line of dashes" for 160-255 is also supported.

Entry 145's `[only]` tag is on a sentence whose "only" is part of the quoted description ("can only JOIN to empty directory"). The source line 8288 has the same words, so the tag does not make the row wrong.

One control is missing. The script could only confirm that a row's sentence matches its quote. I never saw it flag a mismatch, so I cannot say it would catch one. The rows I read by eye looked consistent too.

Nothing in this slice is not `ok`.

Files written in the slice's `reader/` folder:
- `reader.tsv`
- `times.tsv`

I overwrote `times.tsv`, which already held 11 bytes, when I wrote the start time. It now holds the start and end times.