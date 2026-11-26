# Slice mame-sup2-05: counts

Entries written: 33 of 33 listed. Entries not written: none.

Dictionaries touched:
- z80scc (11 entries appended to the file of slices 03 and 04): WR11 to WR15 and WR7 prime (0x0B..0x0F write, 0x10 write) and RR11 to RR15 (0x0B..0x0F read). The header's official ranges gained 7082-7169, 7422-7807 and 8275-8326; the engine list gained update_baudtimer and adjust; `covers` now names WR0 to WR15 and RR11 to RR15.
- z80scc-ports (15 entries, new file): 0x100..0x107 read and write, except 0x107 write.
- z80scc-commands (7 entries, new file): the four CRC reset ranges and the commands 0x100, 0x108 and 0x110.

Rows by party: {'doc, on is': 77, 'doc, on other': 67, 'mame note': 41}

Rows by dictionary: z80scc 103 (81 doc, 22 mame notes), z80scc-ports 56 (41 doc, 15 mame), z80scc-commands 26 (22 doc, 4 mame).

Verdicts by class (notes counted by their vs; agrees and unfollowed counted by closure):
{'agrees closures': 36, 'unfollowed closures': 5, 'note differs': 23, 'note absent': 9, 'note place': 8, 'note extra': 1}

Callees added to callees.json (7 decisions, none changed):
- mame:update_extint -> engine
- mame:src/devices/machine/z80scc.cpp control_read -> engine
- mame:src/devices/machine/z80scc.cpp control_write -> engine
- mame:src/devices/machine/z80scc.cpp scc_register_read -> engine
- mame:src/devices/machine/z80scc.cpp scc_register_write -> engine
- mame:src/devices/machine/z80scc.cpp z80daisy_irq_ack -> engine
- mame:src/devices/machine/z80scc.cpp update_baudtimer -> engine

The six file-specific decisions leave the global control_read and control_write (`open`) in force for z80sio, whose entries have regions for them.

Header engine lists extended: z80scc (update_baudtimer, adjust); z80scc-ports (new: control_read, control_write, data_read, data_write, scc_register_read, scc_register_write, z80daisy_irq_ack); z80scc-commands (new: check_interrupts, update_extint).

Documents: SCC-UserManual-1992.raw.txt was already in the lane's document table (class maker-guide, text ocr, pdftotext -raw), so none was found or added and no NEEDS-OCR was raised. The document's OCR has doubtful glyphs, handled in the rows: "SB" for B/R in Table 5-8, "WRT"/"WR7" for WR7 prime, "SOLC" for SDLC, "0" for O. The Reset Highest IUS label is printed "(110)" at line 6473 where the figure and context give 111; that command belongs to another slice and was not written.

Read sides of the register file not written here: RR0 to RR10 of z80scc (11 entries of the old dictionary) and the commands 0x118 to 0x138 and the WR9 ranges of z80scc-commands remain for other slices; the checks above ran with --partial for that reason.
