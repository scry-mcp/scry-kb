SLICE dx-d4-06

rows read: 139
closures read: 7
verdicts: ok 138, over 6, vs 2

ports	ibm-pc:port:0x2E0..0x2E8	2	over	1607 gives "Range: base address selectable from 0260, ..." with no owner; "The card's" is not in the quote (true around: rbil61:PORTS.B:1606-1607).
ports	ibm-pc:port:0x2F0..0x2F8	2	over	1649 is only "selectable from 260, 2E0, ..."; "The card's base address" is not shown (true around: rbil61:PORTS.B:1648-1649).
ports	ibm-pc:port:0x300..0x31F	2	over	1643-1645 gives base from nicbase, 1682-1686 installs at s.base_address; the link "base_address=(uint32_t)base" is not quoted (true around: dosbox-x:src/hardware/ne2000.cpp:1676).
ports	ibm-pc:port:0x30C..0x30F	R	vs	the note is a differs on row 3, but its subject is a read of 030C-030F while row 3 is bit 1 of 020Eh; the cited lines show no difference at 020E.
ports	ibm-pc:port:0x320..0x323	1	over	2134-2135 say "XT HDC 1" and "SeeAlso: PORT 01F0h-01F7h"; "the fixed disk's" is not in them (true around: rbil61:PORTS.B:421, "HDC 1 (1st Fixed Disk Controller)").
ports	ibm-pc:port:0x320..0x323	4	over	2144-2150 give the bitfields of the controller hardware status but not "at 0321h" (true around: rbil61:PORTS.B:2139, "read controller hardware status (see #P0574)").
ports	ibm-pc:port:0x320..0x323	S	vs	extra whose subject rows 2 and 3 speak of: writes at 0321 reset, at 0322 pulse select, at 0323 write the mask; nothing observable in an empty body is absent/differs, not extra.
ports	ibm-pc:port:0x330..0x331	4	over	2181-2188 give the bits but not that the table is the status register; that name is on 2180, outside the quote (true around: rbil61:PORTS.B:2180).

NOTE (not a verdict): seven entries of this slice's entries.tsv (`0x2E8`, `0x2EA`, `0x2EB`, `0x2EC`, `0x300`, `0x32B`, `0x32C`) exist in `ports.json` but appear in no `reader-entries.tsv` under `lanes/dx-d4/`, so this reading left them unjudged.