SLICE dx-g10-wss-01

Rows read: 138
Closures read: 165
Verdicts: ok 289, over 9, vs 3, agrees-no 1, wrong 1

Not ok:

```
wss.json	wss:register:0x04	row 9	over	"no transfer stops while it is set" is a negation no cited line shows; trd is read nowhere (true around: cs4231.cpp:612-740 Generate has no trd test)
wss.json	wss:register:0x09	row 4	over	"onto the playback channel" is in 2489-2491, cut by the quote that starts at 2492 mid-sentence (true around: datasheet:CS4231A.raw.txt:2489-2491)
wss.json	wss:register:0x09	row 7	over	"both directions stay on their own channel" no cited line shows; cs4231.cpp has no capture path (row 6 says nothing captures through CEN)
wss.json	wss:register:0x0A	row 5	over	"so no dither is added" is a negation the write case cannot show; nothing in Generate reads DEN (true around: cs4231.cpp:612-740)
wss.json	wss:register:0x0B	row 6	vs	differs that shows no difference: 548-551 is the empty case, so the write is dropped exactly as row 4 says
wss.json	wss:register:0x0E	agrees dosbox-x 5	agrees-no	594 is the default arm; I14 takes case CS4231_PLAYCNTM at cs4231.cpp:559-560 and the cited line never runs for 0x0E
wss.json	wss:register:0x10	row 6	over	"with no centre-scale path" is not shown by the output tail cited; the underrun branch it would sit in is 621-730 (true around: cs4231.cpp:612-740)
wss.json	wss:register:0x10	row 7	over	"so no serial port is driven" is shown by no cited line; no line of cs4231.cpp touches SPE, SDOUT or SDIN
wss.json	wss:register:0x11	row 6	wrong	cs4231.h:135 defines CS4231_APAR as (1 << 3), the res bit; the documented APAR is bit 2, so setting the row's bit 2 clears no predictor
wss.json	wss:register:0x16	row 4	over	"the byte the write stored" needs the write store at cs4231.cpp:594, which this note does not cite (true around: cs4231.cpp:594)
wss.json	wss:register:0x18	row 4	over	"sets no CI" is a negation no cited line shows; the only IRQSTAT stores are cs4231.cpp:298, 420, 587 and 604, and none is cited (true around: cs4231.cpp:298,420,587,604)
wss.json	wss:register:0x18	row 5	vs	extra whose subject 3022-3024 speaks of; the agrees on row 3 already closes 602-604 for it
wss.json	wss:register:0x19	row 5	vs	extra whose subject official row 3 speaks of (CID2-CID0 read 000); the read is already closed by the agrees on row 3
wss.json	wss:register:0x1B	row 4	over	"the byte the write stored" needs the write store at cs4231.cpp:594, which this note does not cite (true around: cs4231.cpp:594)
```

Written: `reader/reader.tsv` (303 verdict lines) and `reader/times.tsv`. Nothing else changed.