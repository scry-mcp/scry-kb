# dx-int10-02 counts

Entries written: 28 of 28 (int10 dictionary). Not written: none.

Rows: 145 by `doc`, 67 by `dosbox-x` (place 32, differs 25, extra 10, absent 0).

Verdicts, per doc row that owes one (is rows owe none): unfollowed 64, differs 25, agrees 17, absent 0.
Closures of class agrees 24 and unfollowed 64.

Callees added: RealSetVec (writes), RealGetVec (none:accessor), Real2Phys (none:accessor), INT10_LoadFont (engine). Callees changed: none.
Engine list (header): INT10_LoadFont added.

Documents: Ralf Brown's list only (already present). The AH=11h parent entry (0x10/0x11) is source: emulator: the list has no section for AH=11h of the video BIOS itself; IBM's PS/2 and PC BIOS Interface Technical Reference is a scan: NEEDS-OCR.
Seed: none of the seed entries (0x10/0x12 and its BL variants) is in this slice's list.

Audit (opt-postwork-auditor, sonnet): 8 findings, 5 distinct. Fixed: the Tseng notes said 'any other machine' (the machine check ends the call on MCGA, PCjr and non-VGA before the default); 0xF1 row 6 now quotes the two heading lines; 0xF0 BH row now quotes the BL=FFh line; the graphics_chars note says the switch is left, not the call. Not changed: extra notes of 0x11/0x30 rows 15 and 16 (UltraVision lines are another product). One finding (line 221 cut off) was the review printer's truncation, the line is complete in the source.
