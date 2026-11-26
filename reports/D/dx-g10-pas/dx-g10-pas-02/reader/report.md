SLICE dx-g10-pas-02
Rows read: 87
Closures read: 33
Verdicts: ok 114, over 6

pas	pas:register:0x1802	B	over	says 'register 6' for ym_reg[2]; no cited line maps bank index to register number (true around: src/hardware/pas.cpp:624)
pas	pas:register:0x1802	C	over	says 'register 6'/'register 5' for ym_reg[2]/ym_reg[1]; the mapping is not in the quote (true around: src/hardware/pas.cpp:624)
pas	pas:register:0x1803	4	over	the 'Plus and 16' qualifier rests on the orig branch the quote omits (true around: src/hardware/pas.cpp:753-756)
pas	pas:register:0x8001	C	over	names D2 but cites only SC2_16BIT, and 'no compression ratio' is an absence no line shows (true around: src/hardware/pas.cpp:59)
pas	pas:register:0x8001	D	over	names D4/D3 but cites only SC2_MSBINV/SC2_12BIT; their values are at line 59, not quoted (true around: src/hardware/pas.cpp:59)
pas	pas:register:0x8001	E	over	'stored and read back' is not in the quoted fetch body (true around: src/hardware/pas.cpp:773,893)