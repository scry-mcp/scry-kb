SLICE dx-g7-mpu401-cmd-01

Rows read: 67. Closure lines read: 13 verdict closures (agrees), plus 18 item closures (`closed ... as structure` / `as layout`), all matching their line ranges.

Verdicts: ok 61, over 13, agrees-no 6. No wrong, vs, party, unfollowed-no or unreadable.

Every line that is not ok:

```
mpu401:command:0x3F  1  over  the cites 813-815 say only 'the next command' and never name $3F (true around: MPU401-TRM.raw.txt:816)
mpu401:command:0x8E  1  over  line 990 is only the name CONDUCTOR OFF; the command number $8E is in the column at 963 (true around: MPU401-TRM.raw.txt:959-991)
mpu401:command:0x8E  2  over  line 990 is only the name; the $8E of the write row comes from the column at 963 (true around: MPU401-TRM.raw.txt:959-991)
mpu401:command:0x8F  1  over  line 991 is only the name CONDUCTOR ON; the command number $8F is in the column at 964 (true around: MPU401-TRM.raw.txt:959-991)
mpu401:command:0x8F  agrees dosbox-x 2  agrees-no  cited lines show cond_set and the $F9 request path (540-554, 604-611) but the PLAY-mode gate is mpu401.cpp:560-570, not cited: does only part
mpu401:command:0x94  1  over  line 1035 is only CLOCK TO HOST OFF; $94 is in the number column 1020-1031 (true around: MPU401-TRM.raw.txt:1020-1035)
mpu401:command:0x94  2  over  line 1035 names no command; the $94 of the write row comes from the column 1020-1031 (true around: MPU401-TRM.raw.txt:1020-1035)
mpu401:command:0x95  1  over  line 1036 is only CLOCK TO HOST ON; $95 is in the number column 1020-1031 (true around: MPU401-TRM.raw.txt:1020-1036)
mpu401:command:0xA0..0xA7  2  over  1074-1075 say only that the command requests the value; that it is sent back to the HOST is 1070-1073 (true around: MPU401-TRM.raw.txt:1070-1073)
mpu401:command:0xAB  2  over  1076 has the request and the clear but not that the value goes to the HOST (true around: MPU401-TRM.raw.txt:1070-1073)
mpu401:command:0xAC  agrees dosbox-x 2  agrees-no  236-239 queue MSG_MPU_ACK before MPU401_VERSION; the row names only the version byte and the region 1077-1079 has no ACK: does more
mpu401:command:0xAD  agrees dosbox-x 2  agrees-no  240-243 queue MSG_MPU_ACK before MPU401_REVISION; the row names only the revision byte: does more
mpu401:command:0xAF  agrees dosbox-x 2  agrees-no  244-247 queue MSG_MPU_ACK before mpu.clock.tempo; the row names only the tempo: does more
mpu401:command:0xB9  2  over  the cites 1108-1112 and 1121-1122 never carry $B9; it is line 1107 (true around: MPU401-TRM.raw.txt:1107)
mpu401:command:0xD0..0xD7  agrees dosbox-x 2  agrees-no  175-181 only set wsd, wsm, wsd_start and the channel; the byte expectation the row describes is mpu401.cpp:374-403, not cited: does only part
mpu401:command:0xDF  2  over  the cites 1180-1185 do not carry $DF; it is line 1174 (true around: MPU401-TRM.raw.txt:1174)
mpu401:command:0xDF  agrees dosbox-x 2  agrees-no  184-188 only set wsm and wsd_start; sending the message and ending it on EOX is mpu401.cpp:404-421, not cited: does only part
mpu401:command:0xE0..0xEF  1  over  1191-1193 say only 'these commands'; $E0 and $EF are at 1194 and 1291 (true around: MPU401-TRM.raw.txt:1194-1291)
mpu401:command:0xE0..0xEF  7  over  the cites 1253-1254 say only 'the default value is 240'; the command $E7 is at 1247 (true around: MPU401-TRM.raw.txt:1247)
```

Files written: `reader/reader.tsv` and `reader/times.tsv` in the slice folder. Nothing else was edited.