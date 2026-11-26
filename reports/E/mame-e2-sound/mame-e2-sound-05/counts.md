# nes_apu slice, counts

Slice mame-e2-sound-05 of lane mame-e2-sound. Dictionary `nes_apu` in
`pkg/knowledge_rows/nes_apu.json`, source `emulator`.

## Documents

Found: none. Added to the table: none. NEEDS-OCR: none.
Searched, each recorded in the header's `searched`:

- `mame-header`: the header of `nes_apu.cpp` names Matthew Conte's Nofrendo core and its
  authors, and cites no document.
- `maker`: a web search for a Ricoh RP2A03 or 2A03 datasheet returned Wikipedia, nesdev and
  visual6502 die analyses, no page of Ricoh or Nintendo holding one.
- `bitsavers`: the `components/ricoh/` folder holds two data books, 1988 and 1993. Both were
  downloaded and extracted here; neither names the `2A03`, the `RP2A` or the `2A07`, so the
  custom NES part is not in Ricoh's published catalogue. Nothing was added to the table.
- `archive-org`: searches for RP2A03 and for 2A03 found community write-ups and die analyses,
  no maker document.
- `index`: datasheetarchive.com answered a search for 2A03 with rectifier diodes and
  connectors, no Ricoh document.

The chip's dictionaries are therefore notes of MAME only, as the mandate says for a part with
no official document after the fixed list of places.

## Entries

Written: 23 (all of `entries.tsv`, two of them on `0x4015`: `:write` and `:read`).
Not written: none. No `merged.tsv`: no key of the list is covered by a ranged entry.

| Key | Name | Rows | Quotes |
|---|---|---|---|
| 0x4000 | SQ1 volume | 8 | 15 |
| 0x4001 | SQ1 sweep | 7 | 11 |
| 0x4002 | SQ1 freq low | 3 | 6 |
| 0x4003 | SQ1 freq high | 4 | 11 |
| 0x4004 | SQ2 volume | 7 | 14 |
| 0x4005 | SQ2 sweep | 7 | 11 |
| 0x4006 | SQ2 freq low | 3 | 6 |
| 0x4007 | SQ2 freq high | 4 | 11 |
| 0x4008 | TRI linear counter | 5 | 10 |
| 0x4009 | TRI unused reg | 3 | 8 |
| 0x400A | TRI freq low | 4 | 9 |
| 0x400B | TRI freq high | 4 | 11 |
| 0x400C | NOISE volume | 6 | 8 |
| 0x400D | NOISE unused reg | 3 | 8 |
| 0x400E | NOISE freq low | 5 | 11 |
| 0x400F | NOISE freq high | 3 | 6 |
| 0x4010 | DMC control | 6 | 12 |
| 0x4011 | DMC level | 3 | 5 |
| 0x4012 | DMC address | 2 | 6 |
| 0x4013 | DMC length | 2 | 6 |
| 0x4015 | APU enable (write) | 7 | 16 |
| 0x4015 | APU status (read) | 5 | 13 |
| 0x4017 | Frame counter | 7 | 9 |
| **total** | | **108** | **223** |

## Rows by party

- `of: mame` 108
- `of: dosbox-x` 0
- `of: doc` 0

## Verdicts by class

- `extra` 104
- `place` 4 (0x4000, 0x4015 write, 0x4015 read, 0x4017)
- `differs` 0, `absent` 0
- closures `agrees` 0, `unfollowed` 0

No `doc` row exists, so no emulator owes a verdict: every row is a note of what MAME does.

## Closures

25 non-row closures over the emulator's code: 20 `as: key` (the `switch (offset)` line, one per
entry, plus the two unused ports' switch line), 5 `as: structure` (the fall-through cases
`apu_t::WRB0`, `WRB1`, `WRB3`, the two literal cases of `0x4009`/`0x400D` sharing an offset, and
the switch line of the two unused ports).

## Items

`rows check` listed 136 items over the 23 entries, all closed, none open. The 37 items of the
0x4015 write are the per-channel enable bodies, the DMC's reload helper and the
interrupt-clearing tail; the 14 of 0x4017 are the timer arm/stop paths.

## Callees

Added: `mame:apu_dpcmreset -> open`. The reload helper is a static function with a body in the
same file; `rows check` needs a decision for it and the body is a region of the 0x4015 write
entry (its stores are claimed by that entry's bit-4 row). Nothing else changed.

`m_irq_handler` was already `writes`, `BIT` `none:accessor`, `adjust`/`reset`/`update` `engine`
(and the last three are listed in the header's `engine`).

## The two unused ports

MAME's `write()` switches on the register offset, which the address map passes relative to the
entry's start (`(offset - m_address_base) & m_address_mask`, `src/emu/emumem_hedp.cpp:15`),
while the two cases read `case 0x4009:` and `case 0x400D:` (full addresses). They never match, so
a write to either port reaches `default:` and stores nothing. The entries say so, with the map
line, the core's offset arithmetic and the whole `default` body quoted.

## Checks

- `rows check --partial nes_apu.json`: rc 0 (TOTAL entries 23, items 136, open 0, faults 0).
- `rows check nes_apu.json` (whole): rc 0.
- Red control in `/tmp/nesbuild/red/`: one quote's digest falsified, rc 1 with the row named
  ("row 1: ... 517 no longer gives its digest"). Earlier drafts with unclosed items gave rc 1
  with the OPEN item listed.
- `rows review nes_apu.json`: rc 0, output in `review-nes_apu.txt`.

## Audit

One read-only audit (`opt-postwork-auditor`, sonnet), one pass over `rows review` and the
dictionary, 11 findings. Each was verified by reading the cited lines; all 11 stood and all
were fixed:

1. 0x4008 row 5 said the linear length stays zero and the channel returns until the counter
   starts; 593 loads it and 344 tests the lengths. Rewritten to what 320 and 322-328 show.
2. 0x400A row 3 said a stored zero still clocks (freq 1), but 350 returns below 2. Now says a
   period of 1 returns, quoting 347 and 350-351.
3. 0x4008 row 3 reloaded "each frame step"; the reload runs per renderer call and only once
   `counter_started` (330). Now cites 320 and the whole block 330-338.
4. 0x4009/0x400D rows 1-2 rested on the map's relative offset without quoting it. Both now
   quote `rp2a03.cpp:22` and `emumem_hedp.cpp:15`.
5. 0x4015 write row 1 skipped bit 1 (square 2); row 2 claimed "each bit" from the bit-0 branch.
   Row 1 now quotes 678-679; row 2 names the clearing branch and quotes 672-676 and 680-684.
6. 0x4011 row 3 had the increment/decrement guards backwards (2 falls to 0; a set bit at 126
   falls). Rewritten to the shape of 495-500.
7. 0x400B row 2 claimed what the latency does from 587 alone. Now quotes 591 and 322-328.
8. 0x4010 row 2 (bit 7) started its quote inside the end-of-length branch. Now quotes 470-475.
9. 0x4000/0x4004 row 6 reset the envelope at 0 on any length write; 538 gates it on the channel
   being enabled. Rewritten, with 538-543 quoted.
10. Fifteen `is` rows named a channel or a bit layout from unquoted lines. Each now quotes the
    defining line (512, 531, 540, 542, 592, 347, 408, 430, 618, 649-654) or was trimmed to what
    its store line says.
11. Five `write` rows said "where the renderer reads it" without citing a read. The clause is
    gone; the rows say what the store does.

The audit also noted the review file was a stale rendering; it was regenerated after the fixes.
