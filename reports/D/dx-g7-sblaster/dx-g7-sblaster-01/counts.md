# dx-g7-sblaster-01, sblaster

## Entries

- Written: 24 entries in the dictionary `sblaster`, covering all 28 listed keys.
  `0x30..0x31`, `0x32..0x33`, `0x34..0x35` and `0x36..0x37` are one ranged entry each, so
  the eight listed keys they hold need no `merged.tsv` line. `0x388`, `0x620`, `0xA20` and
  `0xE20` match `entries.tsv`; the four `merged.tsv` lines keep the older spellings
  (`0x0388`, `0x0620`, `0x0A20`, `0x0E20`), cover no listed key and are left as they were.
- `0x14` (ESS 688 audio 1 play volume) is written in this pass as an `emulator` entry of
  `dosbox-x`, with its `searched` over the five fixed places. The ESS ES688 data sheet is a
  four-page image scan whose OCR tables are not quotable
  (`~/.local/state/scry/kb-groups/unreadable.txt`), so no capture is in the document table
  and no `doc` row exists; the entry notes what DOSBox-X does instead.
- `slice_complete.py` exits 0: all 28 listed keys are written.

## Rows

- 118 rows: 71 of the documents, 47 of DOSBox-X.
- The 47 emulator rows: 24 `differs`, 19 `extra`, 4 `place`, 0 `absent`.
- The 71 document rows: 41 `is`, 22 `write`, 8 `read`.
- Closures: 22 `agrees`, 1 `unfollowed`, 18 `parent`, 19 `structure`, 3 `see-also`,
  5 `layout`, 34 `key`; 102 in all.
- Quotes: 155.
- `rows check --partial` exits 0: 24 entries, 463 items, 0 open, 0 faults; 151 official
  lines, 151 owned by an entry, none closed in the dictionary, none owned by none. Full
  `rows check` also exits 0.

## Documents

- Creative Labs, Sound Blaster Series Hardware Programming Guide (`SBHWPG.raw.txt`, text
  layer, `pdftotext -raw` 26.10.0, variants SB2/SBPRO/SB16); E-mu/Creative, AWE32/EMU8000
  Programmer's Guide revision 1.00 (`EMU8KPGM.raw.txt`, text layer, same tool, variant
  AWE32). Both rows are in the lane's `knowledge_index/datasheets.json`; the PDFs and
  captures are in `~/.local/state/scry/documents/`.
- No document was added in this pass. The ESS ES688 data sheet
  (`https://www.alsa-project.org/files/pub/manuals/ess/688.pdf`) is the scan listed in
  `unreadable.txt`; it is named in entry `0x14`'s `searched` and is not in any table.

## Audit

One read-only audit (`opt-postwork-auditor`, sonnet) over `rows review` of all entries.
Seven findings, each verified by reading the pinned source:

- Fixed: `0x0A` row 4 and `0x0E` row 4 said "the command handler" where the store sits in
  the Reveal SC400 command 0xE6 (`sblaster.cpp:2585-2590`); both sentences now name the
  command and quote the case and its card guard.
- Fixed: the `agrees` verdicts of `0x26`, `0x2E` and `0x38` cited the read case of
  `CTMIXER_Read` beside the write case as evidence of a write row; the read cases are now
  closed `structure`, as the same read cases are in `0x22`, `0x28`, `0x30..0x31`,
  `0x32..0x33`, `0x34..0x35` and `0x36..0x37`. Each write row keeps its write case.
- Refuted: `0x05` row 3's `agrees` cites `CTMIXER_Write`, which the callee table marks
  `writes`, and the rule makes a call to such a callee an effect.
- Refuted: `0x05` row 2's `agrees` cites `return CTMIXER_Read();`, and the rule makes the
  return of a value an effect; the table marks `CTMIXER_Read` `none:accessor`.

## Callees

No decision was added or changed in this pass. The table holds: `SETPROVOL` writes,
`MAKEPROVOL` none:macro, `CTMIXER_Reset` open, `CTMIXER_UpdateVolumes` engine,
`CTMIXER_Write` writes, `CTMIXER_Read` none:accessor, `DSP_DoReset` engine,
`DSP_DoWrite` writes, `DSP_ReadData` open, `GUS_AdLibWrite` writes, `Inw`/`Inb`
none:accessor, `Outw`/`Outb` writes, `FillUp` engine, `PIC_DeActivateIRQ` engine,
`expand16to32` none:accessor. Header `engine`: `CTMIXER_UpdateVolumes`, `DSP_DoReset`,
`FillUp`, `PIC_DeActivateIRQ`.
