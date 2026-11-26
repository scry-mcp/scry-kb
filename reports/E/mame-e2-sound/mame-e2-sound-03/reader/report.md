SLICE mame-e2-sound-03, rows read 30, closures read 0 (the dictionary is `source: emulator`, so it has no `doc` row and no `agrees`/`unfollowed` to read).

Verdicts: 23 `ok`, 7 `over`.

Every line that is not `ok`:

- `k007232:register:0x05:write` row 1 — over: "starts the sample" is in none of its lines (124-125, 138, 140-141), which only call `start()`; the effect and its `m_pcmlimit` condition are `start()`'s body, at 151-155 (true around: `mame:src/devices/sound/k007232.cpp:151-155`).
- `k007232:register:0x05:write` row 3 — over: 182-190 show the side-effects test, the `start()` call and `return 0`; "starts the channel" is `start()`'s effect, outside them (true around: `mame:src/devices/sound/k007232.cpp:151-155`).
- `k007232:register:0x0B:write` row 1 — over: same as `0x05` row 1, through `start(1)` (true around: `mame:src/devices/sound/k007232.cpp:151-155`).
- `k007232:register:0x0B:write` row 3 — over: 182-190 show the test, the `start()` call for offset 11 and `return 0`; "starts the channel" is `start()`'s effect, outside them (true around: `mame:src/devices/sound/k007232.cpp:151-155`).
- `k007232:register:0x0C:write` row 1 — over: 113-116 show the offset-12 branch, its comment and the handler call; "the board's [callback]" and "[which the driver] wires" are the bind accessor and a driver, neither quoted (true around: `mame:src/devices/sound/k007232.h:17`, `mame:src/mame/konami/tmnt.cpp:912`).
- `k007232:register:0x0D:write` row 1 — over: "the sound stream tests" is in none of its lines (120, 221, 236-239, 241-245); the enclosing `sound_stream_update` is line 216 (true around: `mame:src/devices/sound/k007232.cpp:216`).
- `k007232:register:0x0D:write` row 2 — over: 111 stores the byte and 118-121 show the statement-less branch, but "the stream reads" needs the enclosing function, line 216 (true around: `mame:src/devices/sound/k007232.cpp:216`).

Files written: `reader/reader.tsv`, `reader/times.tsv`. No other edit, no commit.