# Inventory

What this repository holds, written from the three knowledge trees and `manifest.tsv`.
Regenerate it with `python3 harness/inventory.py --write`; a run without `--write`
fails when the file and the trees disagree.

## Summary

| tree | dictionaries | entries | rows | documents |
|---|---|---|---|---|
| DOSBox-X, the DOS PC and its boards | 51 | 2095 | 13858 | 24 |
| MAME, the arcade and console machines | 74 | 859 | 4724 | 32 |
| scry-core, the chips both servers share | 21 | 149 | 1458 | 12 |
| **total** | **146** | **3103** | **20040** | **68** |

## DOSBox-X, the DOS PC and its boards

### Video: the VGA and its chips

14 dictionaries, 419 entries, 2576 rows.

| dictionary | entries | rows |
|---|---|---|
| `int10` | 104 | 910 |
| `vgfx` | 12 | 89 |
| `vseq` | 7 | 48 |
| `vattr` | 8 | 61 |
| `vcrtc` | 27 | 113 |
| `vdac` | 4 | 40 |
| `vmisc` | 5 | 40 |
| `vother` | 49 | 218 |
| `vga_ati` | 3 | 13 |
| `vga_paradise` | 9 | 121 |
| `vga_s3` | 49 | 255 |
| `vga_tseng` | 22 | 117 |
| `vga_xga` | 119 | 546 |
| `tandy-palette` | 1 | 5 |

### Sound

14 dictionaries, 305 entries, 1570 rows.

| dictionary | entries | rows |
|---|---|---|
| `cms` | 9 | 23 |
| `disney` | 3 | 25 |
| `gus` | 45 | 195 |
| `imfc` | 27 | 130 |
| `innova` | 15 | 82 |
| `mpu401` | 7 | 38 |
| `mpu401-commands` | 19 | 71 |
| `pas` | 41 | 284 |
| `ps1_sound` | 6 | 49 |
| `sblaster` | 31 | 159 |
| `sblaster-commands` | 65 | 279 |
| `speaker` | 1 | 24 |
| `tandy` | 7 | 56 |
| `wss` | 29 | 155 |

### Storage

3 dictionaries, 42 entries, 655 rows.

| dictionary | entries | rows |
|---|---|---|
| `fdc` | 8 | 50 |
| `ide` | 13 | 103 |
| `int13` | 21 | 502 |

### Buses and board devices

7 dictionaries, 386 entries, 2398 rows.

| dictionary | entries | rows |
|---|---|---|
| `pci_bus` | 20 | 80 |
| `kbc8042` | 36 | 113 |
| `lpt` | 9 | 79 |
| `gameport` | 1 | 14 |
| `irqs` | 16 | 50 |
| `vectors` | 64 | 214 |
| `ports` | 240 | 1848 |

### DOS and BIOS services

13 dictionaries, 943 entries, 6659 rows.

| dictionary | entries | rows |
|---|---|---|
| `bda` | 117 | 428 |
| `memory` | 8 | 24 |
| `dos-errors` | 195 | 220 |
| `int15` | 50 | 752 |
| `int16` | 21 | 160 |
| `int1a` | 22 | 233 |
| `int21` | 194 | 2083 |
| `int2f` | 58 | 548 |
| `int31` | 75 | 820 |
| `int33` | 57 | 585 |
| `int67` | 44 | 422 |
| `xms` | 22 | 144 |
| `keys` | 80 | 240 |

## MAME, the arcade and console machines

### Sound

36 dictionaries, 490 entries, 2340 rows.

| dictionary | entries | rows |
|---|---|---|
| `aica` | 34 | 85 |
| `ay8910` | 7 | 56 |
| `ay8910-device` | 1 | 42 |
| `c140` | 15 | 44 |
| `c219` | 20 | 58 |
| `c352` | 10 | 44 |
| `c6280` | 10 | 34 |
| `es5505` | 6 | 98 |
| `es5506` | 10 | 131 |
| `k007232` | 14 | 30 |
| `k054539` | 17 | 43 |
| `msm5205` | 9 | 43 |
| `msm5205-device` | 1 | 14 |
| `nes_apu` | 23 | 108 |
| `okim6295` | 2 | 25 |
| `okim6295-commands` | 2 | 13 |
| `okim6295-device` | 1 | 21 |
| `pokey` | 15 | 123 |
| `qsound` | 7 | 15 |
| `rf5c68` | 9 | 42 |
| `scsp` | 22 | 74 |
| `upd7759` | 5 | 44 |
| `upd7759-commands` | 5 | 12 |
| `upd7759-device` | 1 | 23 |
| `x1010-device` | 1 | 9 |
| `x1010-registers` | 11 | 39 |
| `ym2151` | 21 | 70 |
| `ym2203` | 29 | 139 |
| `ym2608` | 60 | 318 |
| `ym2610` | 57 | 211 |
| `ym2612` | 29 | 94 |
| `ym3526` | 13 | 59 |
| `ym3526-device` | 1 | 22 |
| `ymf278b` | 17 | 80 |
| `ymopm-device` | 1 | 24 |
| `ymopn-device` | 4 | 53 |

### Video and display

11 dictionaries, 135 entries, 742 rows.

| dictionary | entries | rows |
|---|---|---|
| `ppu2c0x` | 9 | 53 |
| `sega315_5124` | 6 | 68 |
| `sega315_5124-device` | 1 | 10 |
| `sega315_5124-regs` | 12 | 109 |
| `sega315_5313` | 9 | 55 |
| `sega315_5313-commands` | 3 | 24 |
| `sega315_5313-device` | 1 | 20 |
| `sega315_5313-regs` | 28 | 80 |
| `tms9928a` | 9 | 63 |
| `v9938` | 49 | 200 |
| `hd44780` | 8 | 60 |

### Controllers and peripherals

24 dictionaries, 188 entries, 1365 rows.

| dictionary | entries | rows |
|---|---|---|
| `6821pia-device` | 1 | 19 |
| `6850acia-device` | 1 | 10 |
| `acia6850` | 4 | 39 |
| `i8251` | 4 | 38 |
| `i8251-commands` | 8 | 31 |
| `i8251-device` | 1 | 24 |
| `i8255` | 8 | 32 |
| `i8255-commands` | 2 | 18 |
| `i8255-device` | 1 | 18 |
| `mc68681` | 31 | 216 |
| `mc68681-commands` | 10 | 57 |
| `mc68681-device` | 1 | 12 |
| `pia6821` | 8 | 65 |
| `z80scc` | 22 | 302 |
| `z80scc-commands` | 16 | 52 |
| `z80scc-device` | 1 | 21 |
| `z80scc-ports` | 15 | 56 |
| `z80sio` | 11 | 141 |
| `z80sio-commands` | 11 | 44 |
| `z80sio-device` | 1 | 14 |
| `z80sio-ports` | 4 | 15 |
| `upd1990a` | 10 | 37 |
| `upd1990a-commands` | 16 | 74 |
| `upd1990a-device` | 1 | 30 |

### CPUs

3 dictionaries, 46 entries, 277 rows.

| dictionary | entries | rows |
|---|---|---|
| `m68000-vectors` | 34 | 126 |
| `m6809-vectors` | 7 | 99 |
| `v30-vectors` | 5 | 52 |

## scry-core, the chips both servers share

### Sound chips

7 dictionaries, 59 entries, 331 rows.

| dictionary | entries | rows |
|---|---|---|
| `saa1099` | 8 | 43 |
| `saa1099-device` | 1 | 7 |
| `sn76496` | 8 | 31 |
| `sn76496-device` | 1 | 9 |
| `ym3812` | 14 | 80 |
| `ymf262` | 25 | 118 |
| `ymopl-device` | 2 | 43 |

### DMA and interrupt controllers

5 dictionaries, 31 entries, 362 rows.

| dictionary | entries | rows |
|---|---|---|
| `am9517a` | 13 | 91 |
| `am9517a-device` | 1 | 73 |
| `pic8259` | 4 | 49 |
| `pic8259-commands` | 12 | 61 |
| `pic8259-device` | 1 | 88 |

### Timers

2 dictionaries, 3 entries, 169 rows.

| dictionary | entries | rows |
|---|---|---|
| `pit8253` | 2 | 91 |
| `pit8253-device` | 1 | 78 |

### Serial ports

2 dictionaries, 9 entries, 154 rows.

| dictionary | entries | rows |
|---|---|---|
| `ins8250` | 8 | 136 |
| `ins8250-device` | 1 | 18 |

### Real-time clock

2 dictionaries, 16 entries, 175 rows.

| dictionary | entries | rows |
|---|---|---|
| `mc146818` | 15 | 163 |
| `mc146818-device` | 1 | 12 |

### Video controller

2 dictionaries, 22 entries, 214 rows.

| dictionary | entries | rows |
|---|---|---|
| `mc6845` | 21 | 197 |
| `mc6845-device` | 1 | 17 |

### CPUs

1 dictionaries, 9 entries, 53 rows.

| dictionary | entries | rows |
|---|---|---|
| `z80-vectors` | 9 | 53 |

## Documents

Each capture in `documents/`, grouped by the machine it serves. The origin is the
official page it was downloaded from; the dictionaries are the ones whose rows quote it.

### DOSBox-X, the DOS PC and its boards (24 documents)

| document | origin | dictionaries |
|---|---|---|
| `82077SL.raw.txt` | https://bitsavers.org/components/intel/_dataSheets/290410-001_82077SL_Floppy_Disk_Controller_May91.pdf | `fdc` |
| `ATA-ATAPI-1.raw.txt` | https://archive.org/download/SCSISpecificationDocumentsATAATAPI/ATA_ATAPI/AT%20Attachment%20Interface%20for%20Disk%20Drives%20Revision%204c.pdf | `ide` |
| `CS4231A.raw.txt` | https://bitsavers.org/components/crystalSemiconductor/_dataSheets/CS4231A.pdf | `wss` |
| `CyberMan3D-SWIFT.raw.txt` | https://bitsavers.org/pdf/logitech/cyberman/CyberMan_3D_SWIFT_Supplement_Ver_1.0_upd_199401.pdf | `int33` |
| `DB02-C_S3_86C928_GUI_Accelerator_Sep92.raw.txt` | https://bitsavers.org/components/s3/DB02-C_S3_86C928_GUI_Accelerator_Sep92.pdf | `vga_s3` |
| `DisneySoundSource-PG.raw.txt` | https://archive.org/details/dss-programmers-guide | `disney` |
| `EMU8KPGM.raw.txt` | https://raw.githubusercontent.com/qb40/sound-blaster-awe32/master/DOC/EMU8KPGM.PDF | `sblaster` |
| `GUS-Lowlevel-Toolkit-222.raw.txt` | https://archive.org/details/gusdk-222 | `gus` |
| `IBM-PCXT-TechnicalReference.raw.txt` | https://archive.org/download/IBMPCXTTechnicalReference1502237/IBM%20PC_XT%20Technical%20Reference%201502237.pdf | `gameport` |
| `IBM-PS1-Technical-Reference-57F1970.raw.txt` | http://ftp.oldskool.org/pub/drivers/IBM/PS1/Technical%20Reference%20for%20PS1%20Computer%20-%20PN%2057F1970.pdf | `ps1_sound` |
| `IMFC-TechnicalReference.raw.txt` | https://archive.org/download/ibm-pc-music-feature-technical-reference/IMFTechnicalReference_text.pdf | `imfc` |
| `MOS6581.raw.txt` | https://archive.org/download/mos_6581_sid_preliminary_october_1982/mos_6581_sid_preliminary_october_1982.pdf | `innova` |
| `MPU401-TRM.raw.txt` | https://web.archive.org/web/20230106160700if_/ftp://ftp.oldskool.org/pub/drivers/Roland/MPU-401%20technical%20reference%20manual.pdf | `mpu401`, `mpu401-commands` |
| `PASTECH-DeveloperToolkitReference.raw.txt` | https://www.symphoniae.com/soundcard/MediaVision/SDK/PASSDK_201.zip | `pas` |
| `PS2-HITR-Common-Interfaces-Oct90.raw.txt` | https://ftp.mirrorservice.org/sites/www.bitsavers.org/pdf/ibm/pc/ps2/84F9735_PS2_Hardware_Interface_Technical_Reference_Common_Interfaces_Oct90.pdf | `vgfx` |
| `PS2-HITR.raw.txt` | https://bitsavers.org/pdf/ibm/pc/ps2/Personal_System_2_Hardware_Interface_Technical_Reference_May88.pdf | `kbc8042` |
| `PS2-Video-Subsystems.raw.txt` | https://bitsavers.org/pdf/ibm/pc/ps2/42G2193_PS2_Hardware_Interface_Technical_Reference_Video_Subsystems_Sep92.pdf | `vattr`, `vcrtc`, `vdac`, `vmisc`, `vother`, `vseq` |
| `PVGA1A.raw.txt` | http://bitsavers.trailing-edge.com/components/westernDigital/_dataBooks/1991_SystemLogic_Imaging_Storage/19_PVGA1A.pdf | `vga_paradise` |
| `S3-Trio64.raw.txt` | https://bitsavers.org/components/s3/DB014-B_Trio32_Trio64_Graphics_Accelerators_Mar1995.pdf | `vga_s3`, `vga_xga` |
| `S3-Trio64VPlus.raw.txt` | https://bitsavers.org/components/s3/DB018-A_Trio64V+_Integrated_Graphics_Video_Accelerator_Jul95.pdf | `vga_xga` |
| `S3-ViRGE.raw.txt` | https://bitsavers.org/components/s3/DB019-B_ViRGE_Integrated_3D_Accelerator_Aug1996.pdf | `vga_xga` |
| `SBHWPG.raw.txt` | https://www.phatcode.net/downloads.php?id=243&action=get&file=sbhwpg.pdf | `sblaster`, `sblaster-commands` |
| `Tandy1000SL-Technical-Reference.raw.txt` | http://ftp.oldskool.org/pub/tvdog/tandy1000/documents/sltech.zip | `tandy`, `tandy-palette`, `vother` |
| `Tseng-ET4000-Graphics-Controller-1990.raw.txt` | https://bitsavers.trailing-edge.com/components/tsengLabs/Tseng_Labs_ET4000_Graphics_Controller_1990.pdf | `vga_tseng` |

### MAME, the arcade and console machines (32 documents)

| document | origin | dictionaries |
|---|---|---|
| `8251A.raw.txt` | https://mark-ogden.uk/files/intel/publications/205222-002%208251A%20Programmable%20Communication%20Interface-Nov86.pdf | `i8251`, `i8251-commands`, `i8251-device` |
| `8255A.raw.txt` | https://mark-ogden.uk/files/intel/publications/231308-003%208255_8255A-5%20Programmable%20Peripheral%20Interface-Aug91.pdf | none |
| `82C55A.raw.txt` | https://www.profesores.frc.utn.edu.ar/electronica/tecnicasdigitalesii/Practicos/PlacaIO8bit/82c55.pdf | `i8255`, `i8255-commands`, `i8255-device` |
| `AY-3-8910.raw.txt` | https://archive.org/download/GI_AY-3-8910_Feb-1979/GI_AY-3-8910_Feb-1979_text.pdf | `ay8910`, `ay8910-device` |
| `Atari-400-800-Technical-Reference-Notes.raw.txt` | https://bitsavers.org/pdf/atari/400_800/CO16555_Atari_Home_Computer_Technical_Reference_Notes_1982.pdf | `pokey` |
| `ES5505.raw.txt` | https://drive.google.com/uc?export=download&id=1O-qBbXW9oKCTsWpCb22k8ClBph7wQIql | `es5505` |
| `ES5506.raw.txt` | https://archive.org/download/es5506_copy/es5506_copy_text.pdf | `es5506` |
| `HD44780.raw.txt` | https://www.sparkfun.com/datasheets/LCD/HD44780.pdf | `hd44780` |
| `MC68000UM.raw.txt` | https://www.nxp.com/docs/en/reference-manual/MC68000UM.pdf | `m68000-vectors` |
| `MC6809PM.raw.txt` | https://archive.org/download/mc6809mc6809e8bitmicroprocessorprogrammingmanualmotorolainc.1981/MC6809-MC6809E%208-Bit%20Microprocessor%20Programming%20Manual%20%28Motorola%20Inc.%29%201981.pdf | `m6809-vectors` |
| `MC6821.raw.txt` | https://git.applefritter.com/Apple-1-HW/RC6502-Apple-1-Replica/raw/branch/master/documentation/datasheets/MC6821.pdf | `6821pia-device`, `pia6821` |
| `MC6850.raw.txt` | https://docs.ampnuts.ru/eevblog.docs/Tektronix/TLA_Ensoniq/Datasheets/MC6850.pdf | `6850acia-device`, `acia6850` |
| `MC68681.raw.txt` | https://bitsavers.mirrorservice.org/components/motorola/68000/MC68681_Dual_Asynchronous_Receiver_Transmitter_DUART_Sep85.pdf | `mc68681`, `mc68681-commands`, `mc68681-device` |
| `NEC-DSP-Speech-1992.raw.txt` | https://bitsavers.org/components/nec/_dataBooks/1992_NEC_DSP_and_Speech_Processor_Products.pdf | `upd7759`, `upd7759-device` |
| `OKI-VoiceSynthesis-1994.raw.txt` | https://bitsavers.org/components/oki/_dataBooks/1994_OKI_Voice_Synthesis_ICs.pdf | `msm5205`, `msm5205-device`, `okim6295`, `okim6295-commands`, `okim6295-device` |
| `RF5C68A.raw.txt` | https://wiki.console5.com/tw/images/2/22/RF5C68A.pdf | `rf5c68` |
| `SCC-UserManual-1992.raw.txt` | https://ftp.mirrorservice.org/sites/www.bitsavers.org/components/zilog/_dataBooks/SCC_Users_Manual_1992.pdf | `z80scc`, `z80scc-commands`, `z80scc-device`, `z80scc-ports` |
| `SCSP-UserManual-1994.raw.txt` | https://antime.kapsi.fi/sega/files/ST-077-R2-052594.pdf | `scsp` |
| `SegaMk3-SRM.raw.txt` | https://segaretro.org/images/d/d6/SoftwareReferenceManualForSegaMarkIIIEU.pdf | `sega315_5124`, `sega315_5124-device`, `sega315_5124-regs` |
| `TMS9918.raw.txt` | https://www.bitsavers.org/components/ti/TMS9900/TMS9918A_TMS9928A_TMS9929A_Video_Display_Processors_Data_Manual_Nov82.pdf | `tms9928a` |
| `UM0081.raw.txt` | https://www.zilog.com/docs/z80/um0081.pdf | `z80sio`, `z80sio-commands`, `z80sio-device`, `z80sio-ports` |
| `V20V30UM.raw.txt` | https://archive.org/download/bitsavers_necV20V30U_11351331/V20_V30_Users_Manual_Oct86.pdf | `v30-vectors` |
| `V9938.raw.txt` | http://map.grauw.nl/resources/video/v9938/v9938.xhtml | `v9938` |
| `XR68C681.raw.txt` | https://www.maxlinear.com/ds/xr68c681v210.pdf | `mc68681-commands` |
| `YM2149.raw.txt` | https://bitsavers.org/components/yamaha/YM2149_199209.pdf | `ay8910-device` |
| `YM2151.raw.txt` | https://archive.org/download/yamaha-ym2151-technical-reference/YM2151%20User%20Manual_text.pdf | `ym2151`, `ymopm-device` |
| `YM2203.raw.txt` | https://bitsavers.org/components/yamaha/YM2203_198911.pdf | `ym2203`, `ymopn-device` |
| `YM2608.raw.txt` | https://csclub.uwaterloo.ca/~pbarfuss/YM2608J_Translated.PDF | `ym2608`, `ymopn-device` |
| `YM2610.raw.txt` | https://www.ajworld.net/neogeodev/ym2610am_en.html | `ym2610` |
| `YM3438.raw.txt` | https://archive.org/download/yamaha-chip-jpn/YM3438.pdf | `ym2612` |
| `YM3526.raw.txt` | https://archive.org/download/yamaha_ym3526_OPL/yamaha_ym3526_OPL_text.pdf | `ym3526`, `ym3526-device` |
| `uPD4990A.raw.txt` | https://www.renesas.com/en/document/dst/upd4990a-data-sheet | `upd1990a`, `upd1990a-commands`, `upd1990a-device` |

### scry-core, the chips both servers share (12 documents)

| document | origin | dictionaries |
|---|---|---|
| `8237A.raw.txt` | https://pdos.csail.mit.edu/6.828/2005/readings/hardware/8237A.pdf | `am9517a`, `am9517a-device` |
| `8254.raw.txt` | https://www.scs.stanford.edu/10wi-cs140/pintos/specs/8254.pdf | `pit8253`, `pit8253-device`, `speaker` |
| `8259A.raw.txt` | https://pdos.csail.mit.edu/6.828/2005/readings/hardware/8259A.pdf | `pic8259`, `pic8259-commands`, `pic8259-device` |
| `INS8250.raw.txt` | https://datasheet4u.com/pdf/1529856/INS8250-B.pdf | `ins8250`, `ins8250-device` |
| `MC146818A.raw.txt` | https://www.scs.stanford.edu/22wi-cs212/pintos/specs/mc146818a.pdf | `mc146818`, `mc146818-device` |
| `MC6845.raw.txt` | https://cdn.hackaday.io/files/1670897148735776/6845.pdf | `mc6845`, `mc6845-device`, `vother` |
| `SAA1099.raw.txt` | https://www.worldofsam.org/sites/default/files/dl-02/493200_DS.pdf | `cms`, `saa1099`, `saa1099-device` |
| `SN76494.raw.txt` | https://www.vgmpf.com/Wiki/images/9/9c/SN76494_-_Manual.pdf | `sn76496`, `sn76496-device`, `tandy` |
| `SY6545.raw.txt` | https://vgamuseum.info/images/doc/misc/synertek_sy6545.pdf | `mc6845` |
| `YM3812.raw.txt` | https://archive.org/download/YamahaYM3812ApplicationManual/Yamaha%20YM3812%20Application%20Manual_text.pdf | `ym3812`, `ymopl-device` |
| `YMF262.raw.txt` | https://bitsavers.org/components/yamaha/YMF262_199411.pdf | `ymf262`, `ymopl-device` |
| `z80cpu_um.raw.txt` | http://www.z80.info/zip/z80cpu_um.pdf | `z80-vectors` |
