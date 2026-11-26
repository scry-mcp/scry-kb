All artefacts are written and the final check is green. Report follows, in the order the mandate fixes.

**SLICE**
dx-g10-imfc-02, lane dx-g10-imfc, dictionary `imfc` (kind `register`, scope `imfc`), emulator dosbox-x. Five listed keys, each already a ranged key, so no `merged.tsv` was needed.

**WRITTEN** (5)
- `imfc:register:0x60..0x6F` Total level TL
- `imfc:register:0x80..0x8F` Key scale and AR
- `imfc:register:0xA0..0xAF` LFO AM enable and D1R
- `imfc:register:0xC0..0xCF` Detune 2 and D2R
- `imfc:register:0xE0..0xEF` First decay level and RR

19 rows (14 `extra`, 5 `place`), 43 quotes, no `doc` row and no verdict: these are `source: emulator` entries, because the declared official ranges of the IBM PC Music Feature Technical Reference never number the OPP's registers. Each entry has one region (`ym2151_device::write_reg`, its case), the switch line closed `structure`, and a `place` note on the card's `register_w`/`data_w` two-port path.

**NOT WRITTEN**
None.

**CHECK**
`rows check imfc.json --partial` → exit **0**. Final line: `TOTAL entries 27, items 605, open 0, faults 0`; official lines 293, 244 owned by an entry, 49 closed in the dictionary, 0 unowned.

**DOCUMENTS**
Found none new, added none, no NEEDS-OCR. `IMFC-TechnicalReference.raw.txt` was already in the lane's document table (maker-guide, OCR, `pdftotext -raw`); no YM2164/OPP document exists in the places the header's `searched` lists, and `unreadable.txt` does not name this chip. The chapter 8 voice-parameter text does describe these parameters' meaning, but not the OPP's register numbers or bit layout, which is what these entries are about.

**OLD ENTRY WRONG**
`entries.tsv` carries no old-dictionary path, so there was nothing to compare. The pointer in `candidates.md` was checked line by line: its case numbers 3959, 3963, 3992, 3999 and 4013 are correct. Its one false sentence is about the dictionary, not an entry: it says the dictionary covers "the PIA ports and its MIDI interfaces", while the header covers the card's sixteen ports and the OPP register file.

**QUESTIONS**
None: no row is blocked by a check rule I believe wrong.

**CALLEES**
None added or changed.