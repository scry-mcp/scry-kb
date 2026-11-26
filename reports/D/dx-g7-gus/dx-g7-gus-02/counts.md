# Slice dx-g7-gus-02, dictionary gus

## Entries
- Written: 28 of 28 listed keys.
  - 17 keys as their own entries: 0x08, 0x09, 0x0A, 0x0B, 0x0C, 0x0D, 0x0E, 0x10, 0x41,
    0x42, 0x45, 0x49, 0x4C (13 single) plus two ranged entries, 0x43..0x44 and 0x46..0x47,
    which hold four listed keys.
  - 11 read aliases merged into their write entries, recorded in `merged.tsv`: 0x80..0x85 into
    0x00..0x05 (slice 01's entries, extended with a read row and a read verdict each),
    0x89..0x8D into 0x09..0x0D.
- Not written: none.
- The dictionary's header gained the official ranges of the sections this slice owns, and its
  title and `covers` now name the voice and global registers.

## Rows (the 15 entries this slice wrote whole)
- doc: 49 rows, 98 quotes in the 15 entries; the 6 extended entries add one doc row and one closure each.
- dosbox-x: 21 rows (16 extra, 5 differs)
- mame: 0 (the dictionary declares dosbox-x only)

## Verdicts (the 15 new entries)
- agrees: 23 closures
- unfollowed: 2 closures (the reset register's writes go through GUSReset, which the callee
  table leaves to the engine)
- differs: 5 notes (the active voice count's bits and 14-voice floor; each timer's count
  reaching 0x100; the sampling control byte's bits 0-2 and bits 5 and 7, acted on by
  DMAControl instead)
- absent: 0
- The 6 extended entries add one `agrees` each over the read case.

## Callees (added to `<dict folder>/callees.json`)
- No decision was added or changed by this slice: the read cases it cites hold their calls in
  `lines` regions, where no call is listed as an item, and every other call it meets already
  had a decision (`writes`, `engine`, `none:log`).

## Documents
- Found: none new. The slice quotes `GUS-Lowlevel-Toolkit-222.raw.txt`, already in
  `pkg/knowledge_index/datasheets.json` from slice 01.
- NEEDS-OCR: none.

## Old entry wrong
- The old list named register 0x10 as an unknown register "used by Fast Tracker 2" and left it
  at that. The document speaks of no register 0x10 at all (its global table runs 41-4C), so it
  is written `source: emulator`.
- The old list gave the read registers their own entries. The document gives each write and its
  read alias one section, titled "(8,88)" and the like, so the read keys are merged into the
  write entries of `merged.tsv`.

## Audit
- One read-only audit (opt-postwork-auditor, sonnet) over `rows review` of this slice, asked for
  sentences saying more than their lines and `agrees` whose lines do not show their row.
- 15 findings returned, 10 about this slice's entries. Verified against gus.cpp and fixed:
  the 0x41 polling-read condition (the channel must be unmasked), the 0x4C 0xC4/0xCC alias and
  the AdLib command byte set to 85 rather than cleared, the option gating the 0x0E refusal, the
  capture bits of the 0x45 timer control (an extra note), the 0x42 read (an emulator note, not
  a document row), the 0x0D ramp IRQ clear, and the 0x0C reserved-bits wording.
- Rejected: two findings that call `WriteRampCtrl` and `WritePanPot` unfollowed; the callee
  table marks both `writes`, which the tool counts as an effect for a verdict.
- Reported, not fixed (they are slice 01's entries, outside this slice's keys): 0x20B rows X and
  Y, 0x20A row 1, 0x20F row X.
