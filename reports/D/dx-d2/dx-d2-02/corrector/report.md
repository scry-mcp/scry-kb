SLICE: dx-d2 / dx-d2-02 — dictionary `vectors` (DOSBox-X), 22 entries 0x16..0x2B.

FIXED: 6 (all six non-`ok` lines of `reader.tsv`; details in `corrector/corrections.tsv`)
- `ibm-pc:vector:0x16` agrees 2: added a second `agrees` over `dos_keyboard_layout.cpp:675`, where the word is packed `(key<<8)|char`; with `reg_ax=temp` at `bios_keyboard.cpp:1336` the verdict now shows AH=scan, AL=char.
- `ibm-pc:vector:0x24` row 4 (place): quote widened with `dos_execute.cpp:128-133`, where `curpsp.RestoreVectors()` (131) runs inside `DOS_Terminate`.
- `ibm-pc:vector:0x24` agrees 3: second `agrees` over `dos_execute.cpp:128-133`, the call site of the restore.
- `ibm-pc:vector:0x27` agrees 2: second `agrees` over `dos_execute.cpp:146-155`, where the INT 22 CS:IP is written back to the stack (150-152), showing "never returns".
- `ibm-pc:vector:0x2B` row 3 (place): added quote `callback.cpp:878-879`, where `call_default` is set up as `CB_IRET`.
- `ibm-pc:vector:0x2B` agrees 2: split the doc row into "not used" (new row 2) and "points at an IRET instruction" (new row 3). Row 2 closes with six `agrees` closures over the whole DOS install list `dos.cpp:4781-4841`, which has no 2Bh entry; row 3 closes with `bios.cpp:10151-10154` and `callback.cpp:878-879`. The two old closures could not also carry a 61-line list: a verdict cites at most 6 places and 12 lines a closure.

KEPT: 0.

CHECK: `rows check --partial vectors.json` → rc=0 (TOTAL entries 44, items 744, open 0, faults 0). Output kept in `corrector/check-vectors.txt`.

ALSO CHANGED: the new doc row 3 of `0x2B` exists only because of the split (same quote as row 2, one clause each); the place notes of `0x24` and `0x2B` gained the quotes named above as the fix of their `over` verdicts. No other row, `agrees`, `unfollowed` or negation of the 22 entries was changed; I re-read each against its lines with the reader's four complaints in mind and found the same slip nowhere else.

QUESTIONS: none against a rule of the check. One note for the lane: a negation that needs a whole code body longer than 12 lines (here the DOS install list, 61 lines) cannot be carried by one row's verdict under the 6-place/12-line caps together with its other half, so the writer's only route is splitting the doc row, as prescribed for two halves.