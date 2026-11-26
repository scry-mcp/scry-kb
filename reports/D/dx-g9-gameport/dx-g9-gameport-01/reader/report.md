SLICE dx-g9-gameport-01 (entry `gameport:register:0x201`, dictionary gameport)

rows read: 14
closures read: 14 (4 `agrees dosbox-x`, 10 `closed`)

verdict counts: ok 27, over 1, wrong 0, vs 0, party 0, agrees-no 0, unfollowed-no 0, unreadable 0

Every line that is not `ok`:

gameport	gameport:register:0x201	13	over	the microsecond unit is not in 34-35, which give 0.0000242 and 0.000000011 with no unit; with timed off 79-88 and 128-133 show the counter (true around: src/hardware/joystick.cpp 142-143)

Files written in `.../dx-g9-gameport-01/reader/`: `reader.tsv`, `times.tsv`.