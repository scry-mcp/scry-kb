**SLICE** dx-d1-03, dictionary `keys`, 28 entries (`keys:input:0` … `keys:input:f1`).

**FIXED** 0

**KEPT** 0

**CHECK** `keys`: rc=0 (`TOTAL entries 28, items 121, open 0, faults 0`)

**ALSO CHANGED** none. The reader returned 168 lines, all `ok`, and the second pass over every `agrees` and place note found nothing to change: the list's lines 651-710 give each make code claimed (0Bh for `0 )` on 663, 02h for `1 !` on 654, … 3Bh for `F1` on 663, 53h for `Del` on 687), and the DOSBox-X cases set the same values (`case KBD_delete:extend=true;ret=83`, 1776; `case KBD_0:ret=11`, 1639), with the E0h prefix at 1879-1880 and the `keyb.cb_xlat` / scan set 1 dispatch at 1917-1924. The lines that carry two keys, 662 (`9 (` and `CapsLock`), 663 (`0 )` and `F1`), 655 (`2 @` and `, <`) and 684 (`D` and `DownArrow`), are quoted whole and each row names only its own key, so no quote is ambiguous. The slice holds no `unfollowed` closure, no `differs`, no `absent` and no negation.

Left in the corrector folder: `corrections.tsv` (header only, no line of `reader.tsv` was outside `ok`). Regenerated: `review-keys.txt` in the slice folder (`rows review`, rc=0, byte-identical to the writer's, since nothing changed).

**QUESTIONS** none.