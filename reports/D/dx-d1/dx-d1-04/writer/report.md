SLICE: dx-d1-04, dictionary `keys` (28 listed keys, f10..pagedown), emulator DOSBox-X. Folder `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d1/dx-d1-04`.

WRITTEN: 28 entries, all of the list, each with 3 rows (2 `doc`, 1 `dosbox-x`): `keys:input:f10 keys:input:f11 keys:input:f12 keys:input:f2 keys:input:f3 keys:input:f4 keys:input:f5 keys:input:f6 keys:input:f7 keys:input:f8 keys:input:f9 keys:input:g keys:input:grave keys:input:h keys:input:home keys:input:i keys:input:insert keys:input:j keys:input:k keys:input:l keys:input:left keys:input:leftbracket keys:input:m keys:input:minus keys:input:n keys:input:o keys:input:p keys:input:pagedown`.

NOT WRITTEN: none. No key merged into a ranged entry, so no `merged.tsv`.

CHECK: `rows check --partial` on `keys.json` rc=0 (TOTAL entries 56, items 250, open 0, faults 0). Full `rows check` (no `--partial`) also rc=0, since the header declares no completeness list.

DOCUMENTS: none found, none missing, none added. The official document is Ralf Brown's list, `INTERRUP.A` Table 00006 (lines 651-741), already at its pin; a scan code table has no datasheet.

OLD ENTRY WRONG: none. The list carries no old-dictionary path for these keys, so there was nothing to contradict.

QUESTIONS:
1. The amendment's kind table sends an `input` entry drawn from "the server's own table" to `source: emulator` with no `doc` row, but this dictionary declares `source: official` and rests on RBIL Table 00006, which does document each make code. I followed the 28 sibling entries already in the dictionary; if the rule means these should carry no `doc` row at all, this dictionary and its siblings need the decision applied together.
2. `rows check` refuses a region whose `lines` is a JSON number, with the message "`lines` is `a-b` or `a`, from line 1"; the tool's own examples never show that a region needs the string form while a quote's `lines` also appears in sentence-shaped messages. One line in the format section would save the writer the round.

CALLEES: none added or changed. Every emulator row is closed by a case arm and the dispatcher lines, through `lines` regions, so no call is owed to the callee table.