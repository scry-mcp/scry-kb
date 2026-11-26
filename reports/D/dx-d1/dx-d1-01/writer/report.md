SLICE
dx-d1-01, lane dx-d1: the dictionary `irqs` (kind `irq`, scope `ibm-pc`, source `official`, DOSBox-X).

WRITTEN
16 of 16 entries: `ibm-pc:irq:0` through `ibm-pc:irq:15`, in
`~/.local/state/scry/kb-groups/lanes/dx-d1/pkg/knowledge_rows/irqs.json`.
31 `doc` rows from Ralf Brown's list (24 `is`, 7 `when`); 19 DOSBox-X notes (14 `place`,
4 `differs`, 1 `absent`); 22 `agrees` verdict closures and 1 `structure` closure over 214 listed
items. The slice folder holds `merged.tsv`, `review-irqs.txt`, `counts.md` and `times.tsv`.

NOT WRITTEN
None.

CHECK
- `rows check --partial irqs.json`: exit 0 (`TOTAL entries 16, items 214, open 0, faults 0`).
- `rows check irqs.json` without `--partial`: exit 0, same totals.
- `slice_complete.py` over the slice against that folder: exit 0 (`all entries written`).

DOCUMENTS
None found, none added, no `NEEDS-OCR`. The official source is Ralf Brown's list already pinned at
the tool (`rbil61:INTERRUP.A`, `rbil61:INTERRUP.Q`); no datasheet applies to an `irq` kind.

OLD ENTRY WRONG
There was no old `irqs` dictionary, so nothing to contradict. Two notes on the dispatch list itself:
- Its keys are spelled in hex (`0x00`..`0x0F`), while an `irq` key is decimal in the rows format
  (`rows check` refuses `0x00` as a misspelling of `0`). I wrote the decimal entries and recorded
  the 16 listed keys in `merged.tsv` against their covering entry, which is what the lane reads.
- Its names disagree with the list for irq 9, 10 and 11 (`free` where Ralf Brown's list says
  "redirected to INT 0A by BIOS", "reserved", "reserved"), and for irq 5 it names only the AT half.
  The lines won: the entries are named `IRQ9 redirect`, `reserved line 10`, `reserved line 11`,
  `LPT2`.

QUESTIONS
None. No rule of `rows check` blocked a row I believe right.

CALLEES
None added or changed. Every DOSBox-X region is a `lines` section, so no call is listed and no
callee decision is owed.

The one read-only audit (`opt-postwork-auditor`, sonnet) raised three findings; all three stood on
reading and are fixed: the irq 14 and irq 15 `agrees` now also cite the default IRQ table and the
BIOS vector install that carry the number and vector, and irq 7's note is now a `differs` on the
printer path that prints the byte and schedules its own timeout, instead of an `absent` citing a
handler DOSBox-X never schedules.