SLICE
mame-snd1-01 (lane mame-snd1, emulator mame).

WRITTEN
9 entries, written by me:
- okim6295-device: `okim6295:device:okim6295`
- okim6295: `okim6295:register:0x00:read`, `okim6295:register:0x00:write`
- okim6295-commands: `okim6295:command:0x00..0x7F`, `okim6295:command:0x80..0xFF`
- msm5205-device: `msm5205:device:msm5205`
- msm5205: `msm5205:register:0x00`, `msm5205:register:0x01`, `msm5205:register:0x02`

The 8 entries of ay8910-device and ay8910 were already in the folder from a pilot. I did not write them again; I brought them to the rules. For these I changed some rows and quotes after the audit; I did not rewrite any entry.

NOT WRITTEN
None.

CHECK
`rows check`, run both with `--partial` and without it:

| Dictionary | Partial | Full |
|---|---|---|
| ay8910-device | 0 | 0 |
| ay8910 | 0 | 0 |
| okim6295-device | 0 | 0 |
| okim6295 | 0 | 0 |
| okim6295-commands | 0 | 0 |
| msm5205-device | 0 | 0 |
| msm5205 | 0 | 0 |

The `msm5205` full check is green only because its header declares just the official lines my three entries own. Slice 02 has to add its own lines, and then re-check.

The audit (one pass, `opt-postwork-auditor`, sonnet) gave 28 findings. I fixed those that stood:
- Unsupported sentences were reworded.
- Missing lines were added to the verdicts and quotes.
- Two notes about `extra` were reworded.

I left these unchanged:
- The `ay8910` note on `ay8910.h` line 278: the source line is complete; the review output truncated it.
- The finding that the two `extra` notes in msm5205-device have official lines that speak of the subject. I kept them `extra` and reworded one.

No second pass was run.

DOCUMENTS
- Found and added: `OKI-VoiceSynthesis-1994.raw.txt`, the 1994 OKI voice synthesis data book. It is a bitsavers copy with an OCR text layer (class `maker-datasheet`, text `ocr`, made with `pdftotext -raw` 26.10.0). It covers the MSM6295 and the MSM5205. The row is in `pkg/knowledge_index/datasheets.json`. The files are `OKI-VoiceSynthesis-1994.pdf` and `.raw.txt` in `~/.local/state/scry/documents/`.
- The `bitsavers.org` URL answers 403 to curl, so I used the mirrorservice copy for the capture. The `archive` field is the `web.archive.org` copy (snapshot 2024-05-28), which I only saw listed as available and did not download.
- The OCR is poor in places: columns are interleaved and some bit names are lost. Where a glyph is doubtful, the row says so.
- NEEDS-OCR: none.

OLD ENTRY WRONG
- The old `ay8910` list has 13 lines. The pilot dictionary has 7 entries: 0x07 write and read are merged, 0x0D write and read are merged, and 0x0E and 0x0F are one entry. I kept the pilot layout.
- The old `msm5205` dictionary calls its handlers "register" keys 0x00 to 0x08. The chip has no registers. The keys are MAME handlers and pins, and I kept them as keys.
- The old `okim6295` description says a stop command "never follows a start byte". In MAME, `write` at line 235 treats any byte received while a phrase is pending as the second byte of a start. That is what the old text says, but the second-byte part is held by the `command` write entry and not by the stop entry.
- The datasheet says 6.5 kHz at 1.056 MHz with SS low. MAME divides the clock by 165, which gives 6.4 kHz. This is written as a `differs` note.

QUESTIONS
- A verdict `agrees` is refused on a line that is a local assigned from a call (`okim6295.cpp` 348, the nibble order; also the `base = m_command * 8` line). The tool says "closes no listed item". The nibble order is therefore only an `is` row with no verdict, and rows 9 to 11 of the command entry (the ROM table) are `is` rows for the same reason. I believe this is a gap, but it is a rule of the check and I did not work around it.
- The MAME handler `get_prescaler` has two bodies (`msm5205` and `msm6585`). I followed only the MSM5205 base body with `open:msm5205_device::get_prescaler`, because this dictionary is about the MSM5205 chip. The MSM6585 is `left_out` in the old dictionary.

CALLEES
Added, none changed:
- `started` (none:assert)
- `logerror` (none:log)
- `device_clock_changed` (open)
- `generate_adpcm` (open)
- `timer_alloc`, `toggle_vck`, `update_adpcm`, `m_vck_legacy_cb`, `m_vck_cb`, `fill`, `compute_tables`, `bind`, `from_ticks`, `adjust`, `clocks_to_attotime`, `adpcm_capture_divisor` (engine)
- `sample_t`, `BIT` (none:macro)
- `get_prescaler` (open:msm5205_device::get_prescaler)

For slice 02, which also writes entries of `msm5205`:
- My `0x00` entry owns the S1/S2 pin lines (datasheet lines 1200 and 1245-1261) and the 3-bit/4-bit data width line (1214-1215).
- The `msm5205-device` entry owns the RESET pin lines 1234-1238.
- My `0x01` entry owns `device_clock_changed` and `toggle_vck`.
- My `0x00` entry owns `get_prescaler`.
- Slice 02's `playmode_w`, `s1_w`, `s2_w`, `reset_w` and `data_w` have to point at those lines and functions with `elsewhere` or `parent` closures.

Other files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-snd1/mame-snd1-01/`: `review-<dictionary>.txt` for each of the 7 dictionaries, `counts.md` and `times.tsv`. The run took about 25 minutes.

I also made one call to `Workflow` by mistake; it started 0 agents and did nothing.