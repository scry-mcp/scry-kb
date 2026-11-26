SLICE dx-g7-tandy-01 (tandy)

Rows read: 53
Closures read: 6 (`agrees dosbox-x`)
Verdicts: ok 43, over 14, vs 1, wrong 1

Not `ok` (16):

- `ibm-pc:port:0xC0` row 4, over: 291-293 give 10 bits and a double-byte transfer, not that the second byte holds the rest; the split is at 315-317 (true around: SN76494.raw.txt:315-317)
- `ibm-pc:port:0xC0` row D3, over: 323-329 show the ncr-style chip dropping them; the Tandy 1000 is not in the lines (true around: src/hardware/tandy_sound.cpp:311-312)
- `ibm-pc:port:0xC4` row 1, over: 6876-6877 give the port and its bits, never the name DAC mode register (true around: Tandy1000SL-Technical-Reference.raw.txt:6899-6922)
- `ibm-pc:port:0xC4` row 3, over: bit 2 is not in 6883-6885 or 6905-6907 (true around: Tandy1000SL-Technical-Reference.raw.txt:6899)
- `ibm-pc:port:0xC4` row 4, over: bit 3 is not in 6886-6888 or 6908-6912 (true around: Tandy1000SL-Technical-Reference.raw.txt:6899)
- `ibm-pc:port:0xC4` row 5, over: bit 4 is not in 6889-6891, and 6913-6914 say DMA EOP interrupt (true around: Tandy1000SL-Technical-Reference.raw.txt:6899)
- `ibm-pc:port:0xC4` row 6, over: bit 5 is not in 6892-6894 or 6915-6918 (true around: Tandy1000SL-Technical-Reference.raw.txt:6899)
- `ibm-pc:port:0xC4` row 7, over: bit 6 is not in 6895-6897 or 6919-6922 (true around: Tandy1000SL-Technical-Reference.raw.txt:6876)
- `ibm-pc:port:0xC4` row 8, over: bit 7 is not in 6898 or 6923 (true around: Tandy1000SL-Technical-Reference.raw.txt:6876)
- `ibm-pc:port:0xC4` row D2, wrong: the fourth value is case 3, playback, which the code acts on (src/hardware/tandy_sound.cpp:139-157); the empty case is 1
- `ibm-pc:port:0xC4` row D5, vs: absent, but the IRQ is raised on terminal count whatever bit 4 says (src/hardware/tandy_sound.cpp:122-126)
- `ibm-pc:port:0xC5` row 1, over: 1954 says only 0OC5 Write; control register is the document's at 6978-6979 (true around: Tandy1000SL-Technical-Reference.raw.txt:6978-6979)
- `ibm-pc:port:0xC6` row 1, over: 1980-1988 give the frequency lsb and F0-F7 but never the port (true around: Tandy1000SL-Technical-Reference.raw.txt:1974-1975)
- `ibm-pc:port:0xC6` row 2, over: 1980-1988 say R/W and F0-F7 but never the port (true around: Tandy1000SL-Technical-Reference.raw.txt:1974-1975)
- `ibm-pc:port:0xC6` row 3, over: 1980-1988 give the lsb but never the port (true around: Tandy1000SL-Technical-Reference.raw.txt:1974-1975)
- `ibm-pc:port:0xC7` row 2, over: bits 5-7 are not in 2004-2006 or 6982-6987 (true around: Tandy1000SL-Technical-Reference.raw.txt:1990-2006)