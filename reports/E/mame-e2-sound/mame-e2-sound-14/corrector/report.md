Done. I read the mandate and the writer's rules, verified each of the three refuted rows against the source myself, and corrected the dictionary.

```
SLICE: mame-e2-sound-14 (qsound, MAME)

FIXED: 3
- qsound:register:0xD9:write, row 2 (reader: over). The sentence said "each update"
  while the quote 519-525 lacked the enclosing function. Quote moved to 514-525 and
  the sentence now says "each normal-state update".
- qsound:register:0xE2:write, row 2 (reader: over). "the next output sample" was not
  shown. Added 182-186 (sound_stream_update loops one sample at a time to
  update_sample), 298-308 (the normal states dispatch to state_normal_update) and
  514-516 (its signature). Sentence kept.
- qsound:register:0xE3:write, row 2 (reader: over). "in init" and "in normal play"
  were not shown. Replaced 317 and 318-323 with 313-323 (state_init and its busy
  counter), added 515-516 (state_normal_update) and widened 582-587 to 581-587 (the
  "after 6 samples" comment).

KEPT: 0

CHECK:
- qsound: rows check --partial rc=0 (7 entries, 32 items, 0 open, 0 faults)

ALSO CHANGED: none. The slice has no `agrees`, no `unfollowed` and no negation to
re-read; the other eleven rows were re-read for the same slip (a sentence claiming
enclosing or per-sample context) and none carries it.

Files left in the slice's corrector folder: corrections.tsv. review-qsound.txt in the
slice's folder regenerated from `rows review`.

QUESTIONS: none about the check. One item outside this slice: the reader left an
orphan DOSBox-X running (pid 63746, the `bricks` demo, up since before its session)
and asked whether to kill it, accept it, or only report it. I did not touch it.
```