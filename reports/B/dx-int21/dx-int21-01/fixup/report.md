# Fixup, slice dx-int21-01 (dictionary int21)

What was asked: close the open `state` and `lookup` items of int21.

What the dictionary held when this run started (`rows cover`, md5 38c5af4a78e51f0bb6a6e5672af8f2b3):

- 92 entries, 8,921 items.
- `state` items: 77, all already closed (`row`, `closed: parent`, `closed: unseen`); none open.
- `lookup` items: none.
- No row was edited.

The file in `pkg/knowledge_rows` was replaced at 2026-11-23T17:05:47 (84 entries, 539,986 bytes →
92 entries, 616,978 bytes) after the dispatch's `check-int21.txt` was written, so that check
(25 faults, all `unfollowed` closures over `writes` callees) does not describe the file checked
here.

Check and review, run on the file above:

    rows check --partial int21.json   -> rc=0
    TOTAL entries 92, items 8921, open 0, faults 0
    rows review int21.json            -> review-int21.txt (1,137,933 bytes)

Files written here: this report and the intermediate `cover*.txt` / `check*.txt` of the run.
