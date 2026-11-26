# Block E1: the parked slices

2026-11-24. Commit `56f0497` on `knowledge-base`, pushed. Battery: 6,081 passed, 5
skipped, coverage 99.02 (floor 98.98), rc 0.

## Slices

| Slice | Listed | Written | Check | Reader | Corrector | Cost |
|---|---|---|---|---|---|---|
| mame-sup2-05 | 33 | 33 | rc 0 | 35 lines not ok, corrected | success | 3.06 |
| mame-sup2-06 | 9 | 9 | rc 0 | success | success | 1.06 |
| mame-snd3-07 | 19 | 16 (3 merges) | rc 0 | success | success | 0.40 |
| mame-sup1-05 | 14 | 14 | rc 0 | success | success | 1.06 |

`mame-snd3-07` recorded three YM2612 merges in `merged.tsv`: 0xA0..0xA3 + 0xA4..0xA7 into
0xA0..0xA7, 0xA8..0xAB + 0xAC..0xAF into 0xA8..0xAF, and 0x1A0..0x1A3 + 0x1A4..0x1A7 into
0x1A0..0x1A7. It is the first slice the completeness and seal checks accepted through that
mechanism.

## The YM2612 shape

`ym2612:register:0x27` and `0x28` were reopened for `doc` and `mame`, rewritten from the
map-columns form into the shape `0x24..0x26` use, and sealed by reader3, who judged 13 of 13
rows and closures ok. The seal names `E1 reader3`.

## Seal

`seal.py mame-` sealed 1,257 parts. Four parts were refused: the two YM2612 entries (sealed by
hand after reader3) and two MC68681 entries (parked, below).

## Parked: the fixup's two MC68681 entries

The `mame-sup1` prelude's fixup changed `mc68681:register:0x00:write` and `0x04:write` after
P0 sealed them, so the stale seals were reopened for `doc` and `mame`. Four reader passes then
found, each time in different rows, closures that cited only the store and not the rest of
their row: incomplete `agrees`, one wrong `extra`, and a row claiming an IMR[7] gate the code
does not test. The correctors fixed each round, but a new reader found another, past the two
passes the plan allows. The two entries are left unsealed; the base counts them and holds
them back (547 entries, 545 served, 2 unsealed). The block's QA decides whether to reopen the
correction or to accept a narrower closure set.

## Questions from the writers

- `mame-sup2-05` writer: the check lets an `agrees` cite only lines the lister reads inside the
  entry's regions; a store made in the constructor or the reset is invisible unless those code
  lines are declared as an extra region. It declared them; it asks whether a verdict should be
  able to cite any line of its party. This blocked RR12.
- The MC68681 `engine` list in the dictionary header still names `set_data_frame`, which is no
  longer an `engine` call in that dictionary. Harmless to the check; a header cleanup the task
  did not ask.

## Cost

Balance 40.61 to 33.05: 7.56 USD. The four slices 5.58; the YM2612 and MC68681 correction
passes 1.90; a failed background dispatch 0.07. About 0.078 USD per written entry with the
corrections included.

## Base

core 149/149, DOSBox-X 863/863, MAME 547 entries with 545 served. Reference example and page
regenerated (page served 696).
