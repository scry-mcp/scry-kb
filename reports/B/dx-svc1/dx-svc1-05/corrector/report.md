The check passes and the review is regenerated. Final report:

SLICE: dx-svc1-05 (lane dx-svc1, dictionary int31, 21 entries)

FIXED (1):
- `int31` `ibm-pc:call:0x31/0x0B/0x02` (get watchpoint state), row 4: the reader was right. Its sentence claimed "CF is clear if successful", which is line 4359, while the row quoted only 4362-4363. I widened the quote by adding `rbil61:INTERRUP.N 4359` (digest `dbf76c2b…`) beside `4362-4363`, leaving the true sentence whole rather than trimming it, since the success clause is a real line of the document.

KEPT (0).

CHECK:
- `int31`: `rows check --partial` exit 0 (`TOTAL entries 75, items 1421, open 0, faults 0`).

ALSO CHANGED: none. I swept every other doc row of the slice's entries for the same slip (a sentence claiming a clause its own quote does not carry, especially a `Return:` split between rows): all other rows either quote both halves of the return clause or quote exactly the half their sentence states. Emulator notes are `absent`/`differs`/`place`, each citing the whole `default_handler` body or the BIOS vector loop, and their negations hold against the body read whole.

QUESTIONS: none. No commit, no test, no other model.

Files left in the corrector folder: `corrections.tsv`. Regenerated in the slice's folder: `review-int31.txt`.