SLICE dx-d4-04 (lane dx-d4, dictionary `ports`, 25 entries, ports 0170h-0237h).

- Rows read: 202 (195 rows + 7 `agrees` closures).
- Closures read: 33 `closed … as` items.
- Verdicts: 172 `ok`, 60 `over`, 3 `wrong`. No `vs`, no `agrees-no`, no `unfollowed-no`, no `party`, no `unreadable`.

Every line that is not `ok` (entry | row | verdict | evidence):

```
ibm-pc:port:0x170..0x176 | 1 | over | 351 names the range as the secondary IDE controller; "registers" is only 357-362 (true around: rbil61:PORTS.B 351-362)
ibm-pc:port:0x170..0x176 | 4 | over | 361-362 give 0175 strap and 0176 miscellaneous; "no 0174h" needs the section (true around: rbil61:PORTS.B 351-362)
ibm-pc:port:0x170..0x176 | E | over | 9269-9273 install at base_io; "secondary", "enabled by default", "0170h-0177h" and "command block" are not in them (true around: dosbox-x:src/hardware/ide.cpp 111-112,9181,9648-9649,9265-9274)
ibm-pc:port:0x170..0x176 | P | over | 9269-9273 install at base_io; which controller and that base is 0x170 is ide.cpp 111-112,9181 with 9648-9649
ibm-pc:port:0x170..0x177 | 1 | over | 364-365 give HDC 2 and the two ranges; "command block" is not in the section 364-366
ibm-pc:port:0x170..0x177 | P | over | 9269-9273 install at base_io; which controller and that base is 0x170 is ide.cpp 111-112,9181 with 9648-9649
ibm-pc:port:0x170..0x17F | E | over | the secondary controller at 0170h-0177h needs ide.cpp 111-112,9181,9648-9649 and "command block" is not in 9265-9274; 0178h-017Fh unclaimed is not shown at all (true around: no Install at 0178h-017Fh)
ibm-pc:port:0x178..0x179 | R | over | 58-60,533 are the general blocked read; a read of 0178h-0179h taking it is not shown (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at 0178h-0179h)
ibm-pc:port:0x178..0x179 | S | over | 62-66 is only the fallback body; that 0178h-0179h reach it is not shown (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at 0178h-0179h)
ibm-pc:port:0x178..0x17F | E | over | 58-60,533 show the fallback only; these ports answering it and "no started state" are not shown (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at 0178h-017Fh)
ibm-pc:port:0x178..0x17F | S | over | 62-66 only; that 0178h-017Fh reach it is not shown (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at 0178h-017Fh)
ibm-pc:port:0x1CE..0x1CF | E | over | 63-65,67-77,105-108 give the index store and the 0BBh/0 read; "with machine=ati" is the call at vga.cpp 2012-2014, not cited (true around: dosbox-x:src/hardware/vga.cpp 2012-2014)
ibm-pc:port:0x1CE..0x1CF | F | over | 2012-2014 show the ati case; that an unanswered one-byte read is routed to IO_ReadBlocked is 183-184,239, not cited (no Install at 01CEh-01CFh)
ibm-pc:port:0x1CE..0x1CF | G | over | 78-88,2012-2014 give the index store and ati case; the call at 298 is not cited for "reaches IO_WriteBlocked" (true around: dosbox-x:src/hardware/iohandler.cpp 245-246,298)
ibm-pc:port:0x1E8..0x1EF | 1 | over | 404 names the chipsets and "SYSTEM CONTROL"; "registers" is only 406-408 (true around: rbil61:PORTS.B 404-408)
ibm-pc:port:0x1E8..0x1EF | 2 | over | 406-407 give 01ED select and 01EE R- ???; 01EF's RW "value" is 408, not cited (true around: rbil61:PORTS.B 406-408)
ibm-pc:port:0x1E8..0x1EF | E | over | 9648 is the if only (return is 9649) and 58-60,533 give the body and truncation; routing is 183-184,239, not cited (true around: ide.cpp 9648-9649; conf 1471)
ibm-pc:port:0x1E8..0x1EF | S | over | 62-66 is the fallback body only; that 01E8h-01EFh reach it is not shown (true around: iohandler.cpp 298; ide.cpp 9648-9649, conf 1471)
ibm-pc:port:0x1F0..0x1F7 | 1 | over | 421-422 name HDC 1 and the two ranges; "command block" is the list's register set at 425-437 (true around: rbil61:PORTS.B 425-437)
ibm-pc:port:0x1F0..0x1F7 | 6 | over | 483-494 cover 00h/08h/1xh/20h-23h/30h-31h; 32h-33h and 3Ch write verify are 495-497, not cited (true around: rbil61:PORTS.B 495-497)
ibm-pc:port:0x1F0..0x1F7 | 8 | over | 507-518 give 95h-99h, A0h, A1h, B0h; 92h download microcode and 94h are 505-506, not cited (true around: rbil61:PORTS.B 505-506)
ibm-pc:port:0x1F0..0x1F7 | 9 | over | 519-530 give C6h on; C4h/C5h read and write multiple are 517-518, not cited (true around: rbil61:PORTS.B 517-518)
ibm-pc:port:0x1F0..0x1F7 | 14 | over | 593-604 start at 64h's bit 14; 64h security mode, 66h/68h timings and 6Ah validity are 591-596, not cited (true around: rbil61:PORTS.B 591-596)
ibm-pc:port:0x1F0..0x1F7 | 15 | over | 605-616 start at 76h's bit 8; the word 76h is 603-605, not fully cited (true around: rbil61:PORTS.B 603-605)
ibm-pc:port:0x1F0..0x1F7 | 24 | over | 768-792 give geometry and capacity; 64h security mode, 66h/68h timings and 6Ah validity are 761-765, not cited (true around: rbil61:PORTS.B 761-765)
ibm-pc:port:0x1F0..0x1F7 | 40 | over | 9269-9273 install at base_io; "primary" and 01F0h-01F7h need the default base ide.cpp 111,9181, not cited
ibm-pc:port:0x1F0..0x1F6 | 1 | over | 993 names the range as the primary IDE controller; "registers" is only 999-1004 (true around: rbil61:PORTS.B 993-1004)
ibm-pc:port:0x1F0..0x1F6 | 4 | over | 1003-1004 give 01F5 strap and 01F6 miscellaneous; "no 01F4h" needs the section (true around: rbil61:PORTS.B 993-1004)
ibm-pc:port:0x1F0..0x1F6 | E | over | 9269-9273 install at base_io; primary, 01F0h-01F6h, the device registers returned and "not the OPTi timing registers" are not in them (true around: ide.cpp 110-112,9181,9456-9485)
ibm-pc:port:0x1F0..0x1F6 | F | over | 9269-9273 install at base_io; primary, 01F0h-01F6h and "not the OPTi registers" are not in them (true around: ide.cpp 110-112,9181,9567-9568)
ibm-pc:port:0x1F0..0x1F6 | P | over | 9269-9273 install at base_io; "primary" and 01F0h-01F7h need the default base ide.cpp 111,9181, not cited
ibm-pc:port:0x1F9..0x1FF | E | over | 58-60,533 show the fallback only; these ports answering it and "no started state" are not shown (true around: iohandler.cpp 183-184,239; no Install at 01F9h-01FFh)
ibm-pc:port:0x1F9..0x1FF | S | over | 62-66 only; that 01F9h-01FFh reach it is not shown (true around: iohandler.cpp 298; no Install at 01F9h-01FFh)
ibm-pc:port:0x200..0x20F | R | over | 58-60,533 give the fallback only; the ports' unanswered state is not shown, and PS/1 sound takes 0200h and 0202h-0207h when ps1audio is on (ps1_sound.cpp 368-372; default off)
ibm-pc:port:0x200..0x20F | S | over | 62-66 gives the fallback only; the ports' unanswered state is not shown, and PS/1 sound takes those writes when ps1audio is on (ps1_sound.cpp 371-372; default off)
ibm-pc:port:0x200..0x2FF | E | wrong | "any other port of the range reaches IO_ReadBlocked" is false: adlib.cpp 1765-1774 install OPL_Read at 0x220 and 0x228 (sbbase=220, sbtype=sb16 by default)
ibm-pc:port:0x200..0x2FF | F | wrong | "a write of any other port of the range reaches IO_WriteBlocked" is false: adlib.cpp 1765-1774 install OPL_Write at 0x220 and 0x228 (sbbase=220 by default)
ibm-pc:port:0x208..0x209 | R | over | 58-60,533 are the fallback; that reads of 0208h-0209h take it is not shown (true around: iohandler.cpp 183-184,239; no Install at 0208h-0209h)
ibm-pc:port:0x208..0x209 | S | over | 62-66 is the fallback only; that writes of 0208h-0209h take it is not shown (true around: iohandler.cpp 298; no Install at 0208h-0209h)
ibm-pc:port:0x208..0x20A | R | over | 58-60,533 are the fallback; that reads of 0208h-020Ah take it is not shown (true around: iohandler.cpp 183-184,239; no Install at 0208h-020Ah)
ibm-pc:port:0x208..0x20A | S | over | 62-66 is the fallback only; that writes of 0208h-020Ah take it is not shown (true around: iohandler.cpp 298; no Install at 0208h-020Ah)
ibm-pc:port:0x20C..0x20F | R | over | 58-60,533 are the fallback; that 020Eh takes it is not shown (true around: iohandler.cpp 183-184,239; no Install at 020Eh)
ibm-pc:port:0x20C..0x20F | S | over | 62-66 is the fallback only; that writes of 020Ch-020Fh take it is not shown (true around: iohandler.cpp 298; no Install at 020Ch-020Fh)
ibm-pc:port:0x210..0x217 | R | over | 58-60,533 are the fallback; reads of 0210h-0215h taking it are not shown (true around: iohandler.cpp 183-184,239; no Install at 0210h-0215h by default)
ibm-pc:port:0x210..0x217 | S | over | 62-66 is the fallback only; writes of 0210h-0215h taking it are not shown (true around: iohandler.cpp 298)
ibm-pc:port:0x210..0x211 | E | over | 129-140 install CMS at cmsBase (sbbase) only; reads of 0210h-0211h taking the blocked path and "0220h by default" are not shown (true around: conf sbbase=220; iohandler.cpp 183-184,239)
ibm-pc:port:0x210..0x211 | F | over | 129-140 install CMS at cmsBase (sbbase) only; writes of 0210h-0211h storing nothing is not shown (true around: iohandler.cpp 298; no Install at 0210h-0211h for sbbase=220)
ibm-pc:port:0x218..0x219 | R | over | 58-60,533 are the fallback; reads of 0218h-0219h taking it is not shown (true around: iohandler.cpp 183-184,239; no Install at 0218h-0219h)
ibm-pc:port:0x218..0x219 | S | over | 62-66 is the fallback only; writes of 0218h-0219h taking it is not shown (true around: iohandler.cpp 298; no Install at 0218h-0219h)
ibm-pc:port:0x218..0x21A | R | over | 58-60,533 are the fallback; reads of 0218h-021Ah taking it is not shown (true around: iohandler.cpp 183-184,239; no Install at 0218h-021Ah)
ibm-pc:port:0x218..0x21A | S | over | 62-66 is the fallback only; writes of 0218h-021Ah taking it is not shown (true around: iohandler.cpp 298; no Install at 0218h-021Ah)
ibm-pc:port:0x220..0x227 | E | over | 4119-4126 install at sb[ci].hw.base+i; 0224h-0227h need base=0x220, which no cited line gives (true around: dosbox-x.reference.conf sbbase=220)
ibm-pc:port:0x220..0x227 | F | over | 4119-4126 install at sb[ci].hw.base+i; that 0224h-0227h are those offsets needs the base 0x220, not cited (true around: dosbox-x.reference.conf sbbase=220)
ibm-pc:port:0x220..0x228 | R | over | 4119-4126 install at sb[ci].hw.base+i and adlib at base; that base is 0x220 is not cited (true around: dosbox-x.reference.conf sbbase=220)
ibm-pc:port:0x220..0x228 | S | over | 4119-4126 install at sb[ci].hw.base+i and adlib at base; that base is 0x220 is not cited (true around: dosbox-x.reference.conf sbbase=220)
ibm-pc:port:0x220..0x22F | 8 | over | 1221-1232: 3Ah Microphone is bits 7-3 gain, not left and right volume, and it is one index (1231)
ibm-pc:port:0x220..0x22F | E | over | 4119-4126 install at sb[ci].hw.base+i, base 0x220 not cited; the 022Eh read status case is DSP_READ_STATUS at 3222-3241, not cited
ibm-pc:port:0x220..0x22F | F | over | 3308-3325 show the handlers; 0224h-0226h and 022Ch are base+i with base 0x220, not cited (true around: dosbox-x.reference.conf sbbase=220)
ibm-pc:port:0x220..0x22F | closed rbil61:PORTS.B 1256 | wrong | 1256 is a note that bits 7-5 are ignored for Sound Output, not a line stating the key; row 9 (3Ch) is its subject
ibm-pc:port:0x230..0x233 | R | over | 58-60,533 are the fallback; that 0230h-0233h take it is not shown (true around: iohandler.cpp 183-184,239; no Install at 0230h-0233h)
ibm-pc:port:0x230..0x233 | S | over | 62-66 is the fallback only; that 0230h-0233h take it is not shown (true around: iohandler.cpp 298; no Install at 0230h-0233h)
ibm-pc:port:0x234..0x237 | R | over | 58-60,533 are the fallback; that 0234h-0237h take it is not shown (true around: iohandler.cpp 183-184,239; no Install at 0234h-0237h)
ibm-pc:port:0x234..0x237 | S | over | 62-66 is the fallback only; that 0234h-0237h take it is not shown (true around: iohandler.cpp 298; no Install at 0234h-0237h)
```

Written in the slice's `reader/` folder: `reader.tsv` (235 verdict lines) and `times.tsv`. Nothing else was edited, committed, or tested.