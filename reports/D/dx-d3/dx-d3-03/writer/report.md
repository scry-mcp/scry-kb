SLICE

dx-d3-03, lane dx-d3, dictionary `bda` (kind `memory`, scope `ibm-pc`), the 30 listed keys 0040:0088 through 0040:00B9. Written into `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d3/pkg/knowledge_rows/bda.json` (60 entries of earlier slices untouched, verified identical).

WRITTEN

30 entries, all of this slice's list:
`bda:memory:0040:0088`, `:0089`, `:008A`, `:008B`, `:008C`, `:008D`, `:008E`, `:008F`, `:0090`, `:0091`, `:0092`, `:0093`, `:0094`, `:0095`, `:0096`, `:0097`, `:0098`, `:009C`, `:009F`, `:00A0`, `:00A1`, `:00A2`, `:00A4`, `:00A8`, `:00AC`, `:00B0`, `:00B4`, `:00B5`, `:00B6`, `:00B9`.
142 rows (106 `doc`, 30 `place`, 6 `extra`), 144 quotes, 163 official lines closed. No `merged.tsv` (no key needed a ranged entry).

NOT WRITTEN

None. `slice_complete.py` on the slice folder exits 0, "all entries written".

CHECK

- `bda`: `rows check --partial` exit code 0, quoted output: `TOTAL entries 90, items 1135, open 0, faults 0`.
- The read-only audit (`opt-postwork-auditor`, sonnet) over `rows review` returned 5 findings; I verified each by reading the lines. Two stood and were fixed (0088 row 7 said "seven flags" over eight defined bits; 0091 row 1 quoted lines that did not carry its "same bitfields" claim), and three had already been fixed in the self-pass before the audit returned (0089 row 4, 00A8 row 19, 009C row 3 each now quote the line carrying their claim). `rows check --partial` re-run after the fixes: exit 0, `TOTAL entries 90, items 1135, open 0, faults 0`.

DOCUMENTS

None found, none added, none NEEDS-OCR. The official document of every entry is Ralf Brown's Interrupt List, `MEMORY.LST` at the pinned `rbil61` source; the dictionary's header names no external document, as the earlier slices of this dictionary left it.

OLD ENTRY WRONG

None found. The slice's list carried only truncated titles; where those described the cell, the list's lines agreed with them. The lines contradicted nothing in the list.

QUESTIONS

One rule I believe wrong: the `memory` kind requires a row whose `on` is `place` (`REQUIRED["memory"]`), but for a cell DOSBox-X never names there is no placement to give. Eight entries (009F, 00A4, 00AC, 00B0, 00B4, 00B5, 00B6, 00B9) satisfy it only by repeating the generic BDA base macro row ("DOSBox-X addresses the BIOS data area at its linear base, offset by the byte address minus 0x400", `src/ints/bios.cpp:6320-6322`). A better rule would accept an `absent` closure, or ask for `place` only where the emulator gives the thing a name. Also worth noting, not a fault: an `agrees` closure can only be written over a declared emulator region, so the two true verdicts available this slice (the data-rate store at `floppy.cpp:2824` and the cylinder store at `2820`) were left as notes rather than closures.

CALLEES

None added, none changed; `callees.json` was not edited.

Artifacts in the slice folder: `review-bda.txt` (`rows review` of the whole dictionary), `counts.md`, `times.tsv` (1795554297 to 1795555095).