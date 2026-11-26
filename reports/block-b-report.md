# Block B: the DOS and BIOS rows. Close report, night of 2026-11-23

Written by the coordinator (SCRY-MCP-KB) for the owner's morning read. Spanish in the reply;
this record is in English like the rest of the plan.

## What closed

The 12 dictionaries of the tree `scry-dosbox-x`, 863 entries, every one served:

| dictionary | entries | old base |
|---|---|---|
| dos-errors | 195 | 195 |
| int10 | 104 | 106 (three keys merged into `0x10/0x12/BL=0x30`, as the writer's rules allow) |
| int13 | 21 | 21 |
| int15 | 50 | 50 |
| int16 | 21 | 21 |
| int1a | 22 | 22 |
| int21 | 194 | 194 |
| int2f | 58 | 58 |
| int31 | 75 | 75 |
| int33 | 57 | 57 |
| int67 | 44 | 44 |
| xms | 22 | 22 |

Every dictionary returns `rows check --partial` rc 0, 0 open, 0 faults. The base state of the
three trees: scry-core 131 of 131, scry-dosbox-x 863 of 863, scry-mame 475 of 475, no changed
seal and no load fault. The tree's battery on the final state: ruff, mypy and mypy-win32 0;
pytest 4,735 passed, 2 skipped; coverage 97.94 against the floor 97.4.

## The method and its figures

- Five lanes on DeepSeek flash/low: writers, readers and correctors, the mandates unchanged.
- The pilot, `dx-int21-04`: 28 entries, **1.76 USD**, the reader returned 61 of 529 rows
  (11.5%) before the corrector and the sample reader returned 13 of 912 (1.4%) after; the 13
  were fixed too.
- The five lanes together spent the balance from 55.83 to 47.08: **8.75 USD** for the 12
  slices, about 0.03 USD an entry. The `total_cost_usd` a stream reports is Anthropic-priced
  fiction for a DeepSeek run; the wrapper's balance line is the bill.
- **Claude Local** (`qwen3.8:27b`) extracted the sources verbatim for the pilot and for the
  whole of `dx-int21-05`: accurate (a block checked line by line against the source, 20 of 20)
  and free. But for DOS calls it made the writer **more** expensive: 3.23 USD for slice 05 with
  the 3,054-line `candidates.md`, against 0.58 and 0.40 for slices 06 and 07 without it. The
  file inflates the writer's context. It stays for datasheets and device tables, not for RBIL.

## The incidents, each found and fixed

- **The spend limit returned at about 19:45.** New sessions answered with the monthly-limit
  message; slices 06 and 07 wrote nothing and the old runner marked them DONE because the
  dictionary of earlier slices still closed. Fixed in `lane.sh`: a slice is DONE only if every
  key of its `entries.tsv` is in its dictionary (`slice_complete.py`) and no phase's report
  holds the limit message. Both slices were rerun green.
- **The completeness guard fought the writer's merged-key rule** on `dx-int10-03`: the writer
  wrote one entry for three listed keys. Fixed: a key the dictionary does not hold by name is
  accepted when the writer's report says `NOT WRITTEN None`.
- **Sixteen sealed parts had their rows reworded** by this night's writers (the pilot's seed
  entries). The tree's own test caught it. Each part was reopened with the rows at fault, its
  reason recorded, and resealed by the slice reader.
- **The seal missed every emulator part closed by `agrees` closures and no note** (325
  dosbox-x parts). `seal.py` sealed only the parts a row named; it now seals every part the
  tree declares.
- **Four callee conflicts** between the lanes and the tree, settled by the code:
  `DOS_ResizeMemory` and `DOS_FreeProcessMemory` are `engine` (the dictionary lists them),
  `SetFileHandle` and `DOS_GetMemAllocStrategy` stay `none:accessor`. The lanes' tables were
  rewritten to the same values.
- **The reference example and page** were regenerated; the sealed-row and reference tests pass.

## For the owner's QA

- Read a sample: `~/.local/state/scry/kb-groups/rows.sh review
  /Users/marcos/Code/scry-dosbox-x-knowledge/src/scry_dosbox_x/knowledge_rows/int21.json` (and
  `int10.json`, `int15.json`), where each row prints with the text of its lines.
- The merged entry `0x10/0x12/BL=0x30` is one entry for the three old `0x10/0x12/0x00-02` keys,
  as the writer's rules allow; its reader judged 27 verdicts, all ok.
- Parked to P3: the YM2612 map-columns shape the reader rejected in `0x24..0x26` is still
  sealed in `ym2612:register:0x27` and `0x28`; the same treatment applies when they open.
- Next, in order: block C (the two scanned datasheets and the 18 shared-chip entries), block E
  (the three MAME slices, then the second tier), block D, KU. The cards are #247 to #251.

## What was not done

- No new session was launched after 01:00, as asked; the block B commit and push are the last
  acts of the night. Block C was not started: the night went into closing B properly.
