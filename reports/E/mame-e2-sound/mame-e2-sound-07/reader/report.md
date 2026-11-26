SLICE mame-e2-sound-07

rows read: 43 · closures read: 0
ok: 30 · over: 13 · wrong: 0 · vs: 0 · party: 0 · agrees-no: 0 · unfollowed-no: 0 · unreadable: 0

Las líneas que no son `ok` (id, fila, veredicto, evidencia):

```
k054539:register:0x00..0x02:write	1	over	"pitch" is the header's word (k054539.cpp:38), the channel block is 133 and the per-sample loop is 123, none quoted; 197 is only the 8-bit branch's add (true around: k054539.cpp:38,123,133)
k054539:register:0x00..0x02:write	2	over	470 and 137 show the store and the rebuild; that 137 runs inside the stream's update is 109/123 and "at its next update" is 348, neither quoted (true around: k054539.cpp:109,123,348)
k054539:register:0x08..0x0A:write	1	over	the quoted tests use base2[1]&1; that base2[1] is register 0x201 and bit 0 its loop enable is 134 and 51, not quoted (true around: k054539.cpp:51,134)
k054539:register:0x200:write	1	over	174 and 195 show the two masks only; "sample type" and "reverse" are 196-240 and 175-177, and base2 as 0x200 is 134 (true around: k054539.cpp:134,175-181,196-240)
k054539:register:0x200:write	2	over	174-181 negate delta and set pdelta; that delta is the pitch step (137) and that cur_pos walks by pdelta (200) are not quoted (true around: k054539.cpp:137,200)
k054539:register:0x200:write	4	over	470 stores and 134 gives base2's address; the type and direction use of it (174,195) is not quoted (true around: k054539.cpp:174,195)
k054539:register:0x201:write	1	over	the tests at 204, 227 and 255 use base2[1]&1; that it is register 0x201 and bit 0 its loop enable is 134 and 51, not quoted (true around: k054539.cpp:51,134)
k054539:register:0x13F:write	1	over	385-388 give the range and the else value 7; "the middle" rests on the pan table (527-528) and the comment 146, not quoted (true around: k054539.cpp:146,527-528)
k054539:register:0x214:write	2	over	393-405 copy the latch and call keyon; the active bit is keyon's store at 100, not quoted (true around: k054539.cpp:97-101)
k054539:register:0x22D:write	1	over	431-436 store under m_rom_addr==0x80 and advance; that m_ram is the reverb RAM is 118-129 and the header 63, not quoted (true around: k054539.cpp:63,118-129)
k054539:register:0x22D:write	2	over	480-489 read m_ram or the ROM bank and advance; "reverb RAM" for m_ram is 118-129 and 63, not quoted (true around: k054539.cpp:63,118-129)
k054539:register:0x22D:write	3	over	432-436 advance always and store only under 0x80; "the reverb RAM" is 118-129 and 63, not quoted (true around: k054539.cpp:63,118-129)
k054539:register:0x22E:write	1	over	439-442 set the bank and 483 picks m_ram at 0x80; "the reverb RAM" is 118-129 and 63, not quoted (true around: k054539.cpp:63,118-129)
```

Las 303 líneas citadas se compararon una a una contra `~/.local/state/scry/sources/mame-mame0289/src/devices/sound/k054539.cpp`: todas coinciden con su número de línea. Las 13 filas `over` dicen algo que sus líneas no muestran pero que el código alrededor confirma; el arreglo es ampliar la cita en el punto que cada línea indica.