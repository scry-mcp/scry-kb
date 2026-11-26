SLICE core-sound-03 (lane core-sound; dictionaries sn76496-device, sn76496, saa1099-device, saa1099)

Rows read: 86 doc rows plus 6 emulator notes. Closures read: 32 (`agrees`; no `unfollowed` in this slice).

Verdicts: ok 113, over 6, vs 4, wrong 1, agrees-no 0, unfollowed-no 0, party 0, unreadable 0.

Non-`ok` lines (as written in `reader.tsv`):

```
sn76496-device	chip:device:sn76496	mame 101	over	lines 238-249 give both ?: branches; sega=false is only at mame src/devices/sound/sn76496.cpp:180-181 and the "device start" frame is line 231 (true around: mame:src/devices/sound/sn76496.cpp:180-181,231)
sn76496-device	chip:device:sn76496	dosbox-x 102	over	"at device start" is the function at dosbox-x src/hardware/mame/sn76496.cpp:230, outside 246-257; that the 10th argument is the Sega flag needs the signature 146-159 (true around: dosbox-x:src/hardware/mame/sn76496.cpp:146-159,230)
sn76496	sn76496:register:0x04	mame 3	vs	extra, but the noise clock from tone generator 3 is an official subject: sn76496 row 0x06/5 quotes SN76494.raw.txt 221 "Tone generator #3 output"; the class should be differs on that row
sn76496	sn76496:register:0x04	dosbox-x 4	vs	same: SN76494.raw.txt 221 speaks of the noise rate from tone generator 3, so extra is not available
sn76496	sn76496:register:0x06	5	over	"N being the input clock" is not in 215-221; the definition is line 180 (true around: datasheet:SN76494.raw.txt:180)
saa1099-device	chip:device:saa1099	mame 101	vs	differs shows no difference: 145-153 set m_all_ch_enable(false), the row's reset value; "channel state" is set by the member initialisers in saa1099.h, not these constructor lines
saa1099-device	chip:device:saa1099	dosbox-x 102	vs	differs shows no difference: 150-157 set m_all_ch_enable(0), the row's value; the write at 451-452 is the documented path
saa1099	saa1099:register:0x00..0x05	6	over	quote 378-381 is registers 00-02 while the sentence covers 00 to 05 (true around: datasheet:SAA1099.raw.txt:378-384)
saa1099	saa1099:register:0x08..0x0D	5	over	quote 387 is register 08 only while the sentence covers 08 to 0D (true around: datasheet:SAA1099.raw.txt:387-392)
saa1099	saa1099:register:0x18..0x19	1	over	"of the two channel groups" is in no line: 404-405 name envelope generator 0 and 1 only, and the capture never groups channels (grep "group" gives only line 355 "grouped together")
saa1099	saa1099:register:0x18..0x19	8	wrong	register 19's bits are E17 to E10, not E07 to E00: line 405 "19 E17 |X E15 |&14 |€13 |€12 |€11 E10"
```

`reader.tsv` and `times.tsv` are written in the slice's reader folder; nothing else was touched.