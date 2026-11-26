SLICE: dx-g10-ide / dx-g10-ide-01 (dictionary `ide`, 13 entries).

- Rows read: 103
- Closures read: 257 (14 `agrees`, 3 `unfollowed`, 240 `closed`)
- Verdicts: ok 340, over 13, vs 1, agrees-no 6, wrong 0, absent 0, party 0, unfollowed-no 0, unreadable 0

Files written: `reader/reader.tsv` and `reader/times.tsv`. Every row and closure printed by `rows review` is present and matched against the review; nothing outside my slice was touched.

Every line that is not `ok`:

| entry | row | verdict | evidence |
|---|---|---|---|
| ide:register:0x1F0 | 2 | over | 1091-1092 stop at "the device data"; "buffer and the host" and the read direction are 1093 and 2047-2048/2055-2056 (true around: datasheet:ATA-ATAPI-1.raw.txt:1093,2047-2048,2055-2056) |
| ide:register:0x1F0 | 3 | over | 1092 alone stops at "the device data"; the host and the write direction are 1093 and 2095 (true around: datasheet:ATA-ATAPI-1.raw.txt:1093,2095) |
| ide:register:0x1F0 | 7 | over | 9523-9525 drop the same-drive drive/head write silently, with no LOG; the clause "that keeps the same drive" reads as including it in "dropped and logged", while 9527-9529 reserve the LOG for the others |
| ide:register:0x1F1 | 11 | over | 9461 only tests ide->hob and returns hob_feature; that hob_feature holds the previous contents is 9556 and the flag comes from 0x3F6 bit 7 at 9375 (true around: dosbox-x:src/hardware/ide.cpp:9459,9556,9375) |
| ide:register:0x1F1 | agrees dosbox-x 2 | agrees-no | 9461 only hands out feature; the Diagnostic Code after EDD is stored at 6374 (feature=0x01), failures at 6380 (feature=err) and 1206 (ATAPI sense), closed unseen and not cited |
| ide:register:0x1F2 | 6 | over | 9464 only picks hob_count under ide->hob; that hob_count holds the previous count is 9557 and the flag comes from 0x3F6 bit 7 at 9375 (true around: dosbox-x:src/hardware/ide.cpp:9459,9557,9375) |
| ide:register:0x1F2 | agrees dosbox-x 2 | agrees-no | 9464 only hands out count; zero meaning 256 is 2944-2945 and the completion values (zero on success, remaining on error) are 3147-3150 and 3011, closed unseen and not cited |
| ide:register:0x1F3 | 6 | over | 9467 only picks hob_lba[0] under ide->hob; that hob_lba[0] holds the previous byte is 9558 and the flag comes from 0x3F6 bit 7 at 9375 (true around: dosbox-x:src/hardware/ide.cpp:9459,9558,9375) |
| ide:register:0x1F3 | agrees dosbox-x 2 | agrees-no | 9467 only hands out lba[0]; the sector number as 1..sectors per track and the LBA bits 0-7 mapping are 2956 and 2987 (CHS) and 2980 (LBA), closed unseen and not cited |
| ide:register:0x1F4 | 5 | over | 9470 only picks hob_lba[1] under ide->hob; that hob_lba[1] holds the previous byte is 9559 and the flag comes from 0x3F6 bit 7 at 9375 (true around: dosbox-x:src/hardware/ide.cpp:9459,9559,9375) |
| ide:register:0x1F4 | agrees dosbox-x 2 | agrees-no | 9470 only hands out lba[1]; the low cylinder byte and its LBA bits 8-15 mapping are 2988 (CHS) and 2981 (LBA), closed unseen and not cited |
| ide:register:0x1F5 | 6 | over | 9473 only picks hob_lba[2] under ide->hob; that hob_lba[2] holds the previous byte is 9560 and the flag comes from 0x3F6 bit 7 at 9375 (true around: dosbox-x:src/hardware/ide.cpp:9459,9560,9375) |
| ide:register:0x1F5 | agrees dosbox-x 2 | agrees-no | 9473 only hands out lba[2]; the high cylinder byte and its LBA bits 16-23 mapping are 2989 (CHS) and 2982 (LBA), closed unseen and not cited |
| ide:register:0x1F6 | agrees dosbox-x 11 | agrees-no | 9570-9581 only call dev->select, an engine callee; the selected device's store is its body at 9117 (drivehead = ndh when allow_writing), closed unseen and not cited; 9586 stores the other device only |
| ide:register:0x1F7 | 2 | over | the acknowledge clause is lost in the OCR of 1213 ("it is considered to"); 1062-1063 carry the acknowledge the status read implies and 1214 the clear (true around: datasheet:ATA-ATAPI-1.raw.txt:1062-1063) |
| ide:register:0x1F7 | 12 | over | "the cause in the error register" completes on 1263 ("information regarding the cause of the error"); 1262 alone stops at "have additional" (true around: datasheet:ATA-ATAPI-1.raw.txt:1263) |
| ide:register:0x1F7 | 17 | over | the quoted 1228-1229 are the parenthetical; "this bit is set by the drive" is 1227, not quoted (true around: datasheet:ATA-ATAPI-1.raw.txt:1227) |
| ide:register:0x1F7 | 18 | vs | official lines 987-994 (ide:register:0x1F6 row 2) speak of Execute Diagnostics executed by both drives, so the note is not extra; it should be differs/absent naming that row |
| ide:register:0x3F7 | 7 | over | "embedded controllers" needs 1133 ("controller."), the quote 1129-1132 stopping at "embedded" (true around: datasheet:ATA-ATAPI-1.raw.txt:1133) |
| ide:register:0x430 | 1 | over | 9334-9335 only return pc98_ide_select; that the latch is one bit is the mask in IDE_PC98_Select at 9304 (true around: dosbox-x:src/hardware/ide.cpp:9303-9305) |