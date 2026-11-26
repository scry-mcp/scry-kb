SLICE

dx-d1-03 (lane dx-d1, group dx), dictionary `keys`, 28 listed keys, emulator dosbox-x. Dictionary written to `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d1/pkg/knowledge_rows/keys.json` (new file, no earlier slice had touched it). Slice folder holds `review-keys.txt`, `counts.md`, `times.tsv`.

WRITTEN

28 entries: `0` `1` `2` `3` `4` `5` `6` `7` `8` `9` `a` `b` `backslash` `backspace` `c` `capslock` `comma` `d` `delete` `down` `e` `end` `enter` `equals` `esc` `escape` `f` `f1`.

Each entry: a `doc` row `is` naming the key in the list's table, a `doc` row `value 0x..` giving its make code, a `place` note of DOSBox-X (`KEYBOARD_AddKey1`, the dispatcher's paths into it), closures `agrees` on the value row citing the scan-set-1 case that sets the byte, and closures `key` over the enclosing `switch (keytype)` line and `structure` over the early `if (keyb.reset) return;`. 84 rows (56 `doc`, 28 `dosbox-x`), 115 quotes, 28 `agrees`, no `differs`/`absent`/`unfollowed`.

NOT WRITTEN

None. No `merged.tsv` is needed: an `input` key is text and takes no range, and every listed key has its own entry.

CHECK

- `keys`: `rows.sh check --partial .../keys.json` exit 0; `TOTAL entries 28, items 121, open 0, faults 0`. Raw code 0.
- `slice_complete.py dx-d1/dx-d1-03 ...` exit 0, "all entries written".

DOCUMENTS

- Found: Ralf Brown's list, release 61, already in the tool's sources: `INTERRUP.A`, Table 00006 "Values for keyboard make/break (scan) code" (lines 651-718). No download, no OCR, nothing added to a document table.
- Missing: none. No datasheet is owed for an `input` entry.
- Audit: one read-only `opt-postwork-auditor` (sonnet) over `rows review`; it reported one finding, which I confirmed by reading: for `delete`, `down`, `end` the `value` row said the E0h prefix "marks it" as a gray duplicate, while lines 683/684/687 carry no prefix on those codes and 714-715 only define what an E0h prefix indicates in general. Fixed: those rows now state only the make code, and the prefix moved into the `place` note, which proves it from the case (`extend=true`) plus lines 1879-1880 (`if (extend) KEYBOARD_AddBuffer(0xe0);`). Re-checked, exit 0.

OLD ENTRY WRONG

Nothing to compare: `entries.tsv` names no old dictionary (its last column is empty for all 28 lines), so no old entry could be contradicted.

QUESTIONS

None of the check's rules is wrong in a way that blocks a row. One gap worth recording: the table these entries describe is the server's own (`src/scry_dosbox_x/inputs.py`, `SCAN_SET1`), and the closed set of ref schemes (`rbil61:`, `dosbox-x:`, `mame:`, `datasheet:`) cannot open a file in the server's repository, so the server's table cannot be quoted. The entries therefore rest on the list's Table 00006 for the fact and on DOSBox-X's `KEYBOARD_AddKey1` for the emulator's half; the server's names appear as the entries' keys and as the `KBD_*` name each row binds them to.

CALLEES

None added or changed. The `place` note quotes the dispatcher's call lines and never follows them, so `pkg/knowledge_rows/callees.json` is untouched.