# Slice core-board1-02 (AM9517A / 8237A): counts

Dictionaries: am9517a-device (1 entry), am9517a (13 entries). Documents: Intel 8237A data sheet
(8237A.raw.txt, already in the document table; the bit layouts of the Command, Mode and Request
registers are figures that are not in its text layer).

## Entries written (14 of the 20 listed; the other 6 listed keys are merged into ranged entries)

- chip:device:am9517a
- am9517a:register:0x00..0x07 (replaces the listed 0x00, 0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07)
- am9517a:register:0x08:read (listed 0x08 status)
- am9517a:register:0x08:write (listed 0x08 command)
- am9517a:register:0x09:write, 0x0A:write, 0x0B:write, 0x0C:write, 0x0E:write, 0x0F:write
- am9517a:register:0x0D:write (listed 0x0D master clear), am9517a:register:0x0D:read (listed 0x0D temporary register)
- am9517a:register:0x09..0x0C:read and am9517a:register:0x0E..0x0F:read: new; the datasheet marks these reads Illegal (the listed 0x0F "mask readback" lives in the second one)

Not written: none.

## Rows by party (doc / mame / dosbox-x)

- am9517a-device: 47 / 4 / 16
- am9517a: 68 / 8 / 14

## Emulator notes by class

- am9517a-device: mame differs 3, extra 1; dosbox-x differs 4, absent 11, extra 1
- am9517a: mame differs 3, extra 5; dosbox-x differs 5, absent 4, extra 5

## Verdicts on doc rows whose subject is not `is` (one class per row and emulator)

- am9517a-device: mame agrees 20, differs 3; dosbox-x agrees 8, differs 4, absent 11
- am9517a: mame agrees 27, differs 3; dosbox-x agrees 21, differs 5, absent 4
- doc rows on `is` (no verdict owed): 24 in the device, 38 in the registers

## Callees added to callees.json (decision)

- dosbox-x:DMA_BlockRead4KB	engine
- dosbox-x:DMA_BlockWrite4KB	writes
- dosbox-x:DoCallBack	engine
- dosbox-x:GetChannel	none:accessor
- dosbox-x:GetFileName	engine
- dosbox-x:MIN	none:macro
- dosbox-x:page_bank_increment	engine
- dosbox-x:psp	engine
- dosbox-x:psp_mcb	engine
- dosbox-x:ReachedTC	open
- dosbox-x:Set128KMode	engine
- dosbox-x:SetMask	open
- dosbox-x:UpdateEMSMapping	engine
- mame:device_reset	open
- mame:device_reset	open:soft_reset (replaces my own earlier open)
- mame:dma_advance	open
- mame:dma_read	open
- mame:dma_write	open
- mame:end_of_process	open
- mame:get_state1	engine
- mame:is_request_active	engine
- mame:is_software_request_active	engine
- mame:m_in_ior_cb	engine
- mame:m_in_memr_cb	engine
- mame:m_out_eop_cb	engine
- mame:m_out_iow_cb	writes
- mame:m_out_memw_cb	writes
- mame:mask_channel	open
- mame:set_dack	engine
- mame:set_eop	engine
- mame:set_eop	open (replaces my own earlier engine)
- mame:set_hreq	engine
- mame:set_mask_register	open
- mame:soft_reset	open
- mame:suspend_until_trigger	engine
- mame:transfer_size	engine
- mame:trigger	engine

Two of my own earlier decisions were changed while writing (both mine, none of the other slice): mame:device_reset open -> open:soft_reset, mame:set_eop engine -> open.

## Documents

Found: none new (8237A.raw.txt was in the table). Added: none. NEEDS-OCR: none.
