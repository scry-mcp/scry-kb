SLICE mame-e2-sound-04

FIXED 13 (all 13 reader `over` lines; every row now quotes the code its sentence needs)
- `c6280:register:0x01:write` row 2: added 45, 75-79, 168-169 (the stream, left/right levels, both outputs).
- `c6280:register:0x02:write` row 1: added 224 (the selected channel).
- `c6280:register:0x04:write` row 3: added 155-160 (the waveform index).
- `c6280:register:0x04:write` row 4: added 156-160 (tick is a counter) and 224.
- `c6280:register:0x04:write` row 6: added 45 (the renderer) and 162-163 (the channel sounds).
- `c6280:register:0x05:write` row 2: added 224.
- `c6280:register:0x05:write` row 3: added 45, 75-79, 168-169.
- `c6280:register:0x06:write` row 4: added 271 (the switch tests control) and 224; sentence trimmed to the low five bits 280 stores.
- `c6280:register:0x07:write` row 2: added 45.
- `c6280:register:0x07:write` row 3: added 224.
- `c6280:register:0x08:write` row 3: added 114 and 126-131, dropped 129 (inside the range).
- `c6280:register:0x09:write` row 3: added 45 and 118, widened 101 to 101-109 (the DDA else-if and its else); merged 101/107 to stay at 6 quotes.
- `c6280:register:0x09:write` row 4: added 45, 114, 126-127.

KEPT 0 (the reader's 13 complaints all held; no row needed keeping)

CHECK c6280 rc=0 (`rows check --partial`, 10 entries, 38 items, 0 open, 0 faults)

ALSO CHANGED
- `c6280:register:0x00:write` row 3: added quote 45; the sentence says "the renderer", the slip the reader refuted in `0x04:write` row 6. Reader had marked it `ok`.
- `c6280:register:0x04:write` row 4 and `c6280:register:0x06:write` row 4: quote 224 added, and row 4's "the byte goes" corrected to the low five bits, on the same "whose channel / says more than the mask" slip; the reader named only the counter and the switch.

QUESTIONS none. `corrections.tsv` and the regenerated `review-c6280.txt` are in the slice folder.