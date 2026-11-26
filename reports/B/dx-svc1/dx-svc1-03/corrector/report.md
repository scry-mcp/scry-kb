SLICE dx-svc1-03 (lane dx-svc1): dictionaries `int2f` and `int31`; 28 entries, 2 in `int2f` and 26 in `int31`.

FIXED 5 (all 5 non-`ok` reader lines; all in `int2f`, none in `int31`). Lines are in `corrector/corrections.tsv`.
- `ibm-pc:call:0x2F/0x15/0x0F` row 25 (`over`): quote widened to `dos_mscdex.cpp` 939 (`dirSize -= 2048`), so 0x0800 as the block size is in the quote.
- `ibm-pc:call:0x2F/0x15/0x0F` `agrees dosbox-x 22` (`agrees-no`): both `agrees` closures removed; new `differs` note 29 quotes 890, 911 and 924. Reading 924 shows the 38 bytes at 18h are copied from `readBuf[21]`, not the name at 33, at most min(name length, 38) bytes, with no NUL and no fill.
- `ibm-pc:call:0x2F/0x15/0x10` note 9 (`over`): sentence now says the drive's first request reports the error, later ones the done status; quote 359 (`memset(dinfo,...)`) added.
- `ibm-pc:call:0x2F/0x15/0x10` note 10 (`over`): quote 1020-1021 widened to 1019-1027, the whole `SendDriverRequest`.
- `ibm-pc:call:0x2F/0x15/0x10` note 11 (`over`): quote `include/dos_inc.h` 461 (`#define DOSERR_INVALID_DRIVE 15`) added.

KEPT 0.

CHECK (`rows check --partial`): `int2f` exit 0; `int31` exit 0.

ALSO CHANGED none. The second look covered every other `agrees`, `unfollowed` and negation of the slice: `int31` has no `agrees` or `unfollowed`, and each of its 103 `absent` notes with a negation cites the whole `default_handler` body (callback.cpp 197-200); the other `int2f` `agrees` cite the store, copy or return their row states, and its remaining negations cite the lines holding the store or copy they deny. `review-int2f.txt` and `review-int31.txt` are regenerated; the post-correction checks are in `recheck-int2f.txt` and `recheck-int31.txt`. The writer's `check-int2f.txt` was overwritten during the work and is restored from a rerun on the pre-edit dictionary (identical apart from the two corrected entries' counts).

QUESTIONS none.