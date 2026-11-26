# counts, slice dx-bios-01

Entries written: 28 of 28 (int13: 21, int15: 7). Not written: none.

## int13: 21 entries
rows by party: {'doc': 322, 'dosbox-x': 175}
verdicts: {'note:place': 21, 'note:differs': 79, 'note:absent': 50, 'note:extra': 25, 'closure agrees (rows)': 120, 'closure unfollowed (rows)': 15}

## int15: 7 entries
rows by party: {'doc': 53, 'dosbox-x': 31}
verdicts: {'note:place': 7, 'note:extra': 4, 'closure agrees (rows)': 21, 'closure unfollowed (rows)': 2, 'note:absent': 17, 'note:differs': 3}

## total
rows by party: {'doc': 375, 'dosbox-x': 206}
verdicts: {'note:place': 28, 'note:differs': 82, 'note:absent': 67, 'note:extra': 29, 'closure agrees (rows)': 141, 'closure unfollowed (rows)': 17}

## callees added or changed
- CHANGED dosbox-x:CALLBACK_SCF shared:ibm-pc:call:0x21 -> writes
- ADDED dosbox-x:CALLBACK_SIF writes
- ADDED dosbox-x:driveInactive open
- ADDED dosbox-x:GetDosDriveNumber none:accessor
- ADDED dosbox-x:IDE_ResetDiskByBIOS engine
- ADDED dosbox-x:IDE_BIOS_DiskAccess engine
- ADDED dosbox-x:INT13_IsIDEHardDisk none:accessor
- ADDED dosbox-x:FLOPPY_INT13_Reset engine
- ADDED dosbox-x:INT13_ReadSectors open
- ADDED dosbox-x:floppyDPT_sector_size none:accessor
- ADDED dosbox-x:IDE_EmuINT13DiskReadByBIOS engine
- ADDED dosbox-x:INT13_IDEAccessCHS engine
- ADDED dosbox-x:FLOPPY_INT13_Access engine
- ADDED dosbox-x:INT13_IsFloppyDrive none:accessor
- ADDED dosbox-x:Read_Sector engine
- ADDED dosbox-x:getSectSize none:accessor
- ADDED dosbox-x:fill none:libc
- ADDED dosbox-x:size none:libc
- ADDED dosbox-x:data none:libc
- ADDED dosbox-x:diskio_delay engine
- CHANGED dosbox-x:real_writeb none:accessor -> writes
- CHANGED dosbox-x:real_writew none:accessor -> writes
- ADDED dosbox-x:Write_Sector engine
- ADDED dosbox-x:CPU_SetSegGeneral writes
- ADDED dosbox-x:Get_Geometry engine
- ADDED dosbox-x:GetBiosType engine
- ADDED dosbox-x:Get_Reserved_Cylinders engine
- ADDED dosbox-x:INT13_ExtendedReadSectors open
- ADDED dosbox-x:INT13_ReadElToritoSectors engine
- ADDED dosbox-x:ReadDiskAddressPacket open
- ADDED dosbox-x:INT13_SetTransferredSectorCount open
- ADDED dosbox-x:INT13_FloppyAccessLBA engine
- ADDED dosbox-x:Read_AbsoluteSector engine
- ADDED dosbox-x:IDE_EmuINT13DiskReadByBIOS_LBA engine
- ADDED dosbox-x:real_readd none:accessor
- ADDED dosbox-x:real_writed writes
- ADDED dosbox-x:cbegin none:libc
- ADDED dosbox-x:Write_AbsoluteSector engine
- ADDED dosbox-x:IDE_GetPhysGeometry engine
- ADDED dosbox-x:getLBA none:accessor
- ADDED dosbox-x:phys_writeb writes
- ADDED dosbox-x:phys_writew writes
- ADDED dosbox-x:phys_writed writes
- ADDED dosbox-x:MEM_A20_Enable engine
- ADDED dosbox-x:MEM_A20_Enabled none:accessor
- ADDED dosbox-x:CALLBACK_SZF writes

## documents
None added or found missing: int13 and int15 entries are official (Ralf Brown's list, INTERRUP.B and INTERRUP.C), except 0x15/0x24 (source: emulator, searched filled).
