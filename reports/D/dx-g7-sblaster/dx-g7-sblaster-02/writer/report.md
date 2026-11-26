SLICE
dx-g7-sblaster-02: the seven mixer registers 0x39, 0x3A, 0x3E, 0x40, 0x80, 0x81 and 0x82 of the `sblaster` dictionary, against the Creative Labs Sound Blaster hardware programming guide and DOSBox-X at its pin.

WRITTEN
7 entries: `sblaster:register:0x39`, `0x3A`, `0x3E`, `0x40`, `0x80`, `0x81`, `0x82`. 41 rows (23 doc, 18 of dosbox-x): 18 `is`, 16 `write`, 7 `read`. Verdicts: 6 `agrees` closures, 2 `differs` notes, 1 `absent` note, 15 `extra` notes, 0 `unfollowed`.

NOT WRITTEN
None. No key needed merging: each listed key has its own entry, so there is no `merged.tsv`. Two entry names were shortened to the 24-character limit: `0x39` is "line-in volume R (SB16)" and `0x3E` is "input mixer R switches".

CHECK
`sblaster` → `rows check --partial` exit 0 (the full `rows check`, without `--partial`, also exits 0). The dictionary declares 231 official lines of `SBHWPG.raw.txt`, 230 owned by an entry and 1 closed as `layout`; none unowned.

DOCUMENTS
Found: the Creative guide (`SBHWPG.raw.txt`, already in the package's document table) answers all seven keys, including 80h/81h/82h in its DSP 4.xx chapter. Added: none. NEEDS-OCR: none for this slice; the ESS ES688 data sheet is already in `kb-groups/unreadable.txt`, so the ESS behaviour at 0x3E and 0x40 is a note of the emulator.

OLD ENTRY WRONG
The old names are the emulator's reading, not the document's. `0x3E` was called "line volume (ESS 688)", but the guide makes 0x3E the right input mixer switches of the CT1745, and the ESS line volume is only DOSBox-X's use of the register; the entry is documented as the switches and the ESS use is an `extra` note. `0x40` was called "ESS identification / new SB16 register", but the guide makes 0x40 the right input gain field (2 bits, 0 dB to 18 dB); the ESS identification is the `extra` note. `0x39`, `0x3A`, `0x80`, `0x81` and `0x82` match the document.

QUESTIONS
An `absent` note may only cite a section of the entry's own region, so the one true absence I had to drop is that DOSBox-X's `CTMIXER_Reset` restores neither `mixer.lin` nor `mixer.mic` nor the 0x3B-0x47 shadow bytes, while the document says a mixer reset restores every register's default. The body that shows it belongs to entry 0x00, so it cannot be cited here; if a `parent`-style owner were allowed on an `absent`, that fact would be recordable where the 0x39/0x3A/0x40 defaults are.

CALLEES
None added or changed. Used as already decided: `expand16to32 none:accessor`, `LOG none:log`.

One audit was run (`opt-postwork-auditor`, sonnet) over `rows review`; both of its findings stood and were fixed: 0x40 row 6 now says "On a card with no ESS chip that is not an SB16…" (an ES1688 is not an SB16 and returns its identification bytes), and 0x82 row 2 no longer claims a single shared bit for 8-bit DMA and SB-MIDI, which its quoted lines do not say.