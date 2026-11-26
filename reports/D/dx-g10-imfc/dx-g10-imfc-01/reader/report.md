SLICE dx-g10-imfc-01 (dictionary `imfc`, emulator dosbox-x)
rows read: 113
closures read: 15
verdicts: ok 92, over 26, vs 7, agrees-no 3, wrong 0, unreadable 0, party 0, unfollowed-no 0

Not ok, as written in `reader/reader.tsv`:

```
imfc:register:0x00	4	over	"port 0's stored value" is not in 2472-2477, which show readPort0() and the mode-1 acknowledge only (true around: src/hardware/imfc.cpp:2467-2471)
imfc:register:0x01	4	over	"no TxRDY flag is cleared" needs the whole handler; 2508-2514 stop inside the output branch and leave the else (2515-2519) out (true around: src/hardware/imfc.cpp:2506-2520)
imfc:register:0x01	6	over	"the stored output byte" is not in 2499-2504, which call readPort1() without its body (true around: src/hardware/imfc.cpp:2494-2498)
imfc:register:0x02	1	over	base address +2 is not in 574-576; it is at 577-578 (true around: datasheet:IMFC-TechnicalReference.raw.txt:577-578)
imfc:register:0x02	5	over	"returns port 2's pins" needs readPort2's body (true around: src/hardware/imfc.cpp:2232-2241); bit 4 takes group 1's flags under group 0's mode at 2532, which the sentence's "it" reads
imfc:register:0x03	1	over	base address +3 and the register's name are not in 496-498; 642-645 name the PIU Command Register at Base Address + [3] (true around: datasheet:IMFC-TechnicalReference.raw.txt:642-645)
imfc:register:0x03	5	over	"clears every port's bits" rests on the clearAllData() call at 2625; its body is at 2249-2257 (true around: src/hardware/imfc.cpp:2249-2257)
imfc:register:0x03	6	vs	rows 2-3 and 647-655 are the Bit Set/Reset operations of PIU2, so this command's pins are their subject: a differs or agrees note naming row 3, not an extra
imfc:register:0x03	9	vs	same subject as row 6: the mode 0 write of a pin is the doc's Bit Set/Reset command (row 3), so a differs naming row 3, not an extra
imfc:register:0x04	1	over	base address +4 and the count data are not in 664-668; 673-675 give both (true around: datasheet:IMFC-TechnicalReference.raw.txt:673-675)
imfc:register:0x04	8	vs	doc row 3 speaks of what a read of base +4 returns, so the read's way through readCounterByte is its subject: a differs naming row 3, not an extra
imfc:register:0x04	9	vs	entry 0x07's rows 3 and 8 document the latch command and its low then high read, so the latch is official there: a note naming those rows, not an extra
imfc:register:0x05	1	over	base address +5 is not in 676-680; 686-687 give it with the count data (true around: datasheet:IMFC-TechnicalReference.raw.txt:686-687)
imfc:register:0x05	8	vs	the doc's read row 3 speaks of what reading +5 returns: a differs naming row 3, not an extra
imfc:register:0x06	7	vs	the doc's read row 2 speaks of what reading +6 returns: a differs naming row 2, not an extra
imfc:register:0x07	8	over	"After a latch command" is not in 723-726; the latch commands are at 712-722 (true around: datasheet:IMFC-TechnicalReference.raw.txt:712-722)
imfc:register:0x08..0x0B	6	over	758-762 print both "Bit4 —" and "Bit6 —" and attach the text to neither; the layout at 729-735 names bit 4 the transmit data bit (true around: datasheet:IMFC-TechnicalReference.raw.txt:729-735)
imfc:register:0x08..0x0B	7	over	763-767 name no bit; bit 6 is the Total IRQ mask at 733 (true around: datasheet:IMFC-TechnicalReference.raw.txt:733)
imfc:register:0x08..0x0B	12	vs	doc rows 2-8 already give each stored bit and the immediate reset of bits 0 and 1, so a write's storage is their subject: not an extra
imfc:register:0x0C..0x0F	8	over	801-810 list bits 0, 1, 7 and one "Not used" row; that every other bit is unused is not shown, and the table's labels and values are scrambled by the capture
imfc:register:0x0C..0x0F	agrees dosbox-x 2	agrees-no	2164-2168 give bit 0 = m_timerAStatus only; the IRQ status and its clearing are the flip-flop at 12604-12609, wired to the status at 12614, not cited
imfc:register:0x0C..0x0F	agrees dosbox-x 3	agrees-no	2164-2168 give bit 1 = m_timerBStatus only; timer B's flip-flop is 12610-12612, wired at 12615, not cited
imfc:register:0x0C..0x0F	agrees dosbox-x 4	agrees-no	2164-2168 give bit 7 = m_totalCardStatus only; its four sources are the OR gate's inputs at 12618-12621, not cited
imfc:register:0x10	3	over	5209 and 5215 are the two calls only; that the caller is the card's ROM routine (ROM Address 0x00AB) is at 5204-5207 (true around: src/hardware/imfc.cpp:5204-5216)
imfc:register:0x11	3	over	5209 and 5215 are the two calls only; that the caller is the card's ROM routine (ROM Address 0x00AB) is at 5204-5207 (true around: src/hardware/imfc.cpp:5204-5216)
imfc:register:0x12	3	over	5209 and 5215 are the two calls only; that the caller is the card's ROM routine (ROM Address 0x00AB) is at 5204-5207 (true around: src/hardware/imfc.cpp:5204-5216)
imfc:register:0x14	3	over	5209 and 5215 are the two calls only; that the caller is the card's ROM routine (ROM Address 0x00AB) is at 5204-5207 (true around: src/hardware/imfc.cpp:5204-5216)
imfc:register:0x18	3	over	5209 and 5215 are the two calls only; that the caller is the card's ROM routine (ROM Address 0x00AB) is at 5204-5207 (true around: src/hardware/imfc.cpp:5204-5216)
imfc:register:0x19	3	over	5209 and 5215 are the two calls only; that the caller is the card's ROM routine (ROM Address 0x00AB) is at 5204-5207 (true around: src/hardware/imfc.cpp:5204-5216)
imfc:register:0x1B	3	over	5209 and 5215 are the two calls only; that the caller is the card's ROM routine (ROM Address 0x00AB) is at 5204-5207 (true around: src/hardware/imfc.cpp:5204-5216)
imfc:register:0x20..0x27	2	over	"rebuilds that channel's algorithm" is set_connect's body at 3558-3600, not in 3845-3851 (true around: src/hardware/imfc.cpp:3558-3561)
imfc:register:0x20..0x27	3	over	5209 and 5215 are the two calls only; that the caller is the card's ROM routine (ROM Address 0x00AB) is at 5204-5207 (true around: src/hardware/imfc.cpp:5204-5216)
imfc:register:0x28..0x2F	3	over	5209 and 5215 are the two calls only; that the caller is the card's ROM routine (ROM Address 0x00AB) is at 5204-5207 (true around: src/hardware/imfc.cpp:5204-5216)
imfc:register:0x30..0x37	3	over	5209 and 5215 are the two calls only; that the caller is the card's ROM routine (ROM Address 0x00AB) is at 5204-5207 (true around: src/hardware/imfc.cpp:5204-5216)
imfc:register:0x38..0x3F	3	over	5209 and 5215 are the two calls only; that the caller is the card's ROM routine (ROM Address 0x00AB) is at 5204-5207 (true around: src/hardware/imfc.cpp:5204-5216)
imfc:register:0x40..0x4F	3	over	5209 and 5215 are the two calls only; that the caller is the card's ROM routine (ROM Address 0x00AB) is at 5204-5207 (true around: src/hardware/imfc.cpp:5204-5216)
```