## SLICE

dx-d4-01, lane dx-d4, dictionary `ports` (kind `port`, scope `ibm-pc`, emulator dosbox-x). Official source: Ralf Brown's list, `rbil61:PORTS.A`. Written to `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d4/pkg/knowledge_rows/ports.json`.

## WRITTEN

30 entries (29 written here, plus the pilot entry `0x22`, kept because it still checks clean):

`ibm-pc:port:0x00..0x1F`, `0x10..0x1F`, `0x20..0x3F`, `0x22`, `0x22..0x23`, `0x22..0x24`, `0x22..0x25`, `0x22..0x2B`, `0x24..0x25`, `0x24..0x26`, `0x24..0x27`, `0x24..0x29`, `0x26..0x27`, `0x28..0x2A`, `0x2E..0x2F`, `0x38..0x3F`, `0x40..0x5F`, `0x44..0x47`, `0x48..0x4B`, `0x50..0x52`, `0x60..0x6F`, `0x65`, `0x65..0x66`, `0x66..0x67`, `0x66`, `0x68`, `0x68..0x6F`, `0x69`, `0x6B..0x6F`, `0x70..0x7F`.

Rows: 251 (130 `doc`, 121 `dosbox-x`). Verdicts: `agrees` 23 closures, `differs` 23, `absent` 32, `extra` 11, `place` 55. No key was merged into another, so `merged.tsv` was not written.

## NOT WRITTEN

None.

## CHECK

- `rows check ports.json` (whole dictionary): exit 0. `TOTAL entries 30, items 643, open 0, faults 0`.
- `rows check --partial ports.json`: exit 0.
- `.claude/kb/slice_complete.py` over the slice: exit 0, "all entries written".

## DOCUMENTS

None found, none added, no NEEDS-OCR. The official source is the pinned list, not a datasheet.

## OLD ENTRY WRONG

Nothing contradicted the lines. Two notes:

- `entries.tsv` spells the keys with four digits (`0x0000..0x001F`) and the tool's canonical spelling is two (`0x00..0x1F`); `rows check` requires the canonical one, and the lane's completeness check compares the numbers, so both agree.
- The section title of `0x22..0x2B` says "Intel 82355" while its register lines say "82335"; the entry names both as the list does.

## QUESTIONS

None: no rule of the check blocked a row.

## CALLEES

None added, none changed. Every emulator region is a `lines` section, so the callee table is not consulted for this dictionary.

---

Resumen para el dueño: el diccionario `ports` está completo y cerrado por la herramienta, con las 30 entradas del reparto (la de 0x22 ya estaba del piloto y sigue pasando el control). El auditor leyó las 2354 líneas del `rows review` y encontró ocho defectos reales; los verifiqué uno a uno y los corregí: cinco frases decían más que sus líneas citadas y tres veredictos `agrees` citaban líneas que se quedaban antes del efecto. El `check` final da exit 0 sin faltas en los dos modos, y los archivos de cierre (`review-ports.txt`, `counts.md`, `times.tsv`) están en la carpeta del slice.