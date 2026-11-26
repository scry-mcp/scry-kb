# dx-g10-imfc-02 counts

## Entries

Written: 5
- imfc:register:0x60..0x6F  Total level TL
- imfc:register:0x80..0x8F  Key scale and AR
- imfc:register:0xA0..0xAF  LFO AM enable and D1R
- imfc:register:0xC0..0xCF  Detune 2 and D2R
- imfc:register:0xE0..0xEF  First decay level and RR

Not written: none.

## Rows

By party: doc 0, dosbox-x 19, mame 0.
By subject (`on`): is 9, write 5, place 5.
By `vs`: extra 14, place 5.
Quotes: 43 (each 12 lines or fewer).

## Verdicts

None. Every entry of this slice is `source: emulator`: the dictionary's declared
official ranges (header `official`) do not speak of the OPP's register numbers, so the
entries hold no `doc` row and owe no `agrees`, `differs`, `absent` or `unfollowed`.

## Callees

Added or changed: none. No quoted line of this slice sits in an entry region, so no call
is owed a verdict and no callee decision was needed.

## Audit

One read-only audit (`opt-postwork-auditor`, sonnet) over `review-entries.txt`. One
finding, confirmed by reading and fixed: the key-scale row said "the four other rates"
where `imfc.cpp:3982-3988` recomputes three (D1R, D2R, RR).

## Documents

Found: none new. The dictionary already declares `IMFC-TechnicalReference.raw.txt`
(IBM PC Music Feature Technical Reference, March 1987; maker-guide, OCR, pdftotext -raw)
in the lane's `knowledge_index/datasheets.json`, and it is the dictionary's official
document for the card's ports. No Yamaha YM2164 (OPP) document exists in the places the
header's `searched` lists; those entries stay notes of the emulator.
NEEDS-OCR: none. `~/.local/state/scry/kb-groups/unreadable.txt` does not name this chip.
