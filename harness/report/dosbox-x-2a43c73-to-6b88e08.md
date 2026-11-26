# Restamp dosbox-x: 2a43c7335 -> 6b88e08b9

- date: 2026-11-26
- pin: `2a43c7335efd91f87bf5582245abdd5b3f18d5d4`
- new ref: `6b88e08b9`
- tree: `$KB_TREES/dosbox-x-presence`
- files: 87
- quotes: 9779 examined; 9628 unchanged, 143 moved, 8 changed
- reopen: 1 dictionaries, 4 rows need a reader
- faults: 0

A moved line keeps its digest: rewrite its `lines` and no reader is needed. A changed line reopens its part and a person reads the row again.

## Which need a person

| dictionary | moved | changed |
|---|---|---|
| dx/knowledge_rows/int21.json | 143 | 8 |

## dx/knowledge_rows/int21.json

### ibm-pc:call:0x21/0x0F row 9 (place): The INT 21h handler reaches it by its case 0x0f, and DOS_FCBOpen opens the file.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2162` -> `2143`

### ibm-pc:call:0x21/0x0F row 10 (does): A name with a wildcard is first resolved by FCB find first, and the first match is the file opened.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2168-2179` -> `2149-2160`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2180-2182` -> `2161-2163`

### ibm-pc:call:0x21/0x0F row 11 (does): A file already open under the same name is shared: its reference count is raised and the FCB takes its handle.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2193-2199` -> `2174-2180`

### ibm-pc:call:0x21/0x0F row 12 (does): A failed open calls SetSeqData on the FCB with 0xFF and 0.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2170-2173` -> `2151-2154`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2187-2190` -> `2168-2171`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2201-2204` -> `2182-2185`

### ibm-pc:call:0x21/0x10 row 6 (place): The INT 21h handler reaches it by its case 0x10, and DOS_FCBClose closes the file.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2209` -> `2190`

### ibm-pc:call:0x21/0x11 row 13 (place): The INT 21h handler reaches it by its case 0x11, and DOS_FCBFindFirst searches.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2221` -> `2202`

### ibm-pc:call:0x21/0x11 row 15 (does): The search runs with the DTA pointed at a private temporary area, and the caller's DTA is restored afterwards.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2223` -> `2204`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2228` -> `2209`

### ibm-pc:call:0x21/0x12 row 7 (place): The INT 21h handler reaches it by its case 0x12, and DOS_FCBFindNext searches.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2233` -> `2214`

### ibm-pc:call:0x21/0x12 row 8 (does): The search runs with the DTA pointed at a private temporary area, and the caller's DTA is restored afterwards.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2235` -> `2216`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2237` -> `2218`

### ibm-pc:call:0x21/0x14 row 11 (place): The INT 21h handler reaches it by its case 0x14, and DOS_FCBRead reads the record.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2242` -> `2223`

### ibm-pc:call:0x21/0x14 row 12 (out AL): The record is copied by one MEM_BlockWrite to the DTA linear address plus the record number times the record size.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2265` -> `2246`

### ibm-pc:call:0x21/0x14 row 13 (out AL): FCB_READ_NODATA is returned when the read gets no bytes, and also when the reopen of a closed FCB, the seek or the read fails.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2247` -> `2228`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2257` -> `2238`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2259-2260` -> `2240-2241`

### ibm-pc:call:0x21/0x14 row 14 (does): A handle that is invalid or no longer open makes the call open the FCB again first.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2246-2250` -> `2227-2231`

### ibm-pc:call:0x21/0x14 row 15 (does): A record size of 0 in the FCB is taken as 128 and stored back.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2251-2254` -> `2232-2235`

### ibm-pc:call:0x21/0x15 row 10 (place): The INT 21h handler reaches it by its case 0x15, and DOS_FCBWrite writes the record.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2272` -> `2253`

### ibm-pc:call:0x21/0x15 row 11 (out AL): FCB_ERR_WRITE is returned when the closed-handle test passes and the reopen fails, or when the seek or the write call fails.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2276-2277` -> `2257-2258`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2287` -> `2268`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2290` -> `2271`

### ibm-pc:call:0x21/0x15 row 12 (out AL): The record is read from the DTA's linear address plus record number times record size, so a record crossing the segment end is read on past it.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2288` -> `2269`

### ibm-pc:call:0x21/0x15 row 14 (in DS:DX): The FCB is addressed by DS:DX, and one whose handle is invalid or no longer open is opened again first, instead of being required open.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2276-2280` -> `2257-2261`

### ibm-pc:call:0x21/0x15 row 15 (does): A record size of 0 in the FCB is taken as 128 and stored back.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2281-2284` -> `2262-2265`

### ibm-pc:call:0x21/0x15 row 16 (does): The file size in the FCB grows when the write passes its end, and the file date and time are set from the DOS date and the BIOS tick count.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2291-2301` -> `2272-2282`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2302-2304` -> `2283-2285`

### ibm-pc:call:0x21/0x16 row 8 (place): The INT 21h handler reaches it by its case 0x16, and DOS_FCBCreate creates the file.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2144` -> `2125`

### ibm-pc:call:0x21/0x16 row 9 (does): The FCB's attribute is passed on to the create or, with the volume bit, to the drive's FileCreate, but an attribute of 0 becomes archive.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2147-2149` -> `2128-2130`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2151-2154` -> `2132-2135`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2157` -> `2138`

### ibm-pc:call:0x21/0x16 row 10 (does): On success the FCB takes the handle of the new file.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2158` -> `2139`

### ibm-pc:call:0x21/0x1B row 11 (place): The INT 21h handler reaches it by its case 0x1b, and DOS_GetAllocationInfo with drive 0, which takes the default drive from DOS_GetDefaultDrive, is given pointers to AL, CX and DX.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2699-2701` -> `2680-2682`

### ibm-pc:call:0x21/0x1B row 12 (out DS:BX): DS:BX is set to an entry of the dos.tables.mediaid table, at the drive number times dos.tables.dpb_size.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2708-2709` -> `2689-2690`

### ibm-pc:call:0x21/0x1B row 13 (out AL): When the drive number is not below DOS_DRIVES or no drive is mounted there, the DOS error is set to invalid drive and AL is set to 0xFF.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2702-2705` -> `2683-2686`

### ibm-pc:call:0x21/0x1C row 13 (out DS:BX): DS:BX is set to an entry of the dos.tables.mediaid table, at the drive number times dos.tables.dpb_size.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2708-2709` -> `2689-2690`

### ibm-pc:call:0x21/0x21 row 11 (place): The INT 21h handler reaches it by its case 0x21, and DOS_FCBRandomRead reads one record.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2341` -> `2322`

### ibm-pc:call:0x21/0x21 row 12 (does): The records are read one by one by DOS_FCBRead, stopping at the first status other than success, and that status is returned.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2359-2362` -> `2340-2343`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2370` -> `2351`

### ibm-pc:call:0x21/0x21 row 13 (does): A partial read counts as one more record, and the count of records is stored through numRec.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2363-2364` -> `2344-2345`

### ibm-pc:call:0x21/0x22 row 11 (place): The INT 21h handler reaches it by its case 0x22, and DOS_FCBRandomWrite writes one record.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2373` -> `2354`

### ibm-pc:call:0x21/0x22 row 12 (does): The records are written one by one by DOS_FCBWrite, stopping at the first status other than success, and numRec is set to the count written.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2385-2392` -> `2366-2373`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2401` -> `2382`

### ibm-pc:call:0x21/0x22 row 13 (does): With numRec equal to 0 the call DOS_FCBIncreaseSize is made instead of writing records.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2385` -> `2366`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2393-2395` -> `2374-2376`

### ibm-pc:call:0x21/0x23 row 9 (place): The INT 21h handler reaches it by its case 0x23, and DOS_FCBGetFileSize finds the size.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2404` -> `2385`

### ibm-pc:call:0x21/0x23 row 10 (out AL): AL is 0xFF whenever DOS_OpenFile fails on the name taken from the FCB and opened for reading, whatever the reason, a missing file included.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2407-2408` -> `2388-2389`

### ibm-pc:call:0x21/0x23 row 11 (does): The size is found by opening the file for reading, seeking to its end and closing it again.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2408-2411` -> `2389-2392`

### ibm-pc:call:0x21/0x23 row 12 (does): A record size of 0 in the FCB is taken as 128.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2413-2415` -> `2394-2396`

### ibm-pc:call:0x21/0x24 row 6 (place): The INT 21h handler reaches it by its case 0x24, and DOS_FCBSetRandomRecord sets the record.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2680` -> `2661`

### ibm-pc:call:0x21/0x24 row 7 (does): The random record number is the current block times 128 plus the current record, stored in the FCB; the record size is not read.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2680-2685` -> `2661-2666`

### ibm-pc:call:0x21/0x29 row 17 (place): The INT 21h handler reaches it by its case 0x29, and FCB_Parsename parses the string copied from DS:SI.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1949` -> `1930`

### ibm-pc:call:0x21/0x29 row 18 (out AL): AL is 0xFF when the drive character passes isvalid but is not a letter of a mounted drive; a character failing isvalid skips the drive without setting 0xFF.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1994-2003` -> `1975-1984`

### ibm-pc:call:0x21/0x29 row 19 (does): When the PARSE_DFLT_DRIVE bit of AL is clear the first byte of the FCB buffer is zeroed, which invalidates an extended FCB.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1952-1955` -> `1933-1936`

### ibm-pc:call:0x21/0x29 row 20 (does): The current name of the FCB is read first, its drive converted to a number and the ends of its name and extension set to zero.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1976-1979` -> `1957-1960`

### ibm-pc:call:0x21/0x29 row 21 (does): Leading spaces and tabs are skipped.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1981` -> `1962`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1991` -> `1972`

### ibm-pc:call:0x21/0x29 row 22 (does): A name starting with a period is parsed as an extension only; an invalid first character skips name and extension, and no period after the name skips the extension.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2007` -> `1988`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2010` -> `1991`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2047` -> `2028`

### ibm-pc:call:0x21/0x29 row 23 (does): With PC-98 or a DBCS code page, a lead byte is copied to name or extension without upper-casing, and stored again at the next index if from 32 to 126.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2016-2027` -> `1997-2008`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2054-2065` -> `2035-2046`

### ibm-pc:call:0x21/0x29 row 24 (does): The current block and record size fields of the FCB are cleared after the name is saved.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2090` -> `2071`

### ibm-pc:call:0x21/0x29 row 25 (does): An invalid character ends the name or extension being copied and pads it; parsing goes on to the extension after a period, then saves the FCB.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `2036-2040` -> `2017-2021`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2047` -> `2028`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2074-2078` -> `2055-2059`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `2089` -> `2070`

### ibm-pc:call:0x21/0x36 row 14 (when): The function tries the 0x7FFF8000-byte cap when the DOS version is 7.10 or later and the drive gives 32-bit allocation info; otherwise it asks the drive's AllocationInfo.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1783-1786` -> `1764-1767`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1752-1753` -> `1733-1734`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1760-1770` -> `1741-1751`

### ibm-pc:call:0x21/0x36 row 15 (out AX): AX is also FFFFh when the AllocationInfo of a valid drive fails.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1789-1792` -> `1770-1773`

### ibm-pc:call:0x21/0x3C row 5 (in CX): A CX with bit 4 (directory) set is refused with error 0x05 access denied.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1313-1316` -> `1294-1297`

### ibm-pc:call:0x21/0x3C row 13 (out CF=1): AX is the DOS error code left behind, which can also be 0x02 file not found.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1328-1329` -> `1309-1310`

### ibm-pc:call:0x21/0x3C row 14 (does): A name that is a device is opened for reading instead of created.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1267-1270` -> `1248-1251`

### ibm-pc:call:0x21/0x3C row 15 (does): A name that cannot be made into a full path makes the call fail.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1275` -> `1256`

### ibm-pc:call:0x21/0x3C row 16 (does): Trailing dots and spaces of the full name are removed first.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1286` -> `1267`

### ibm-pc:call:0x21/0x3C row 17 (does): A free slot of the file table is searched for; a full table fails with 0x04.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1296-1303` -> `1277-1284`

### ibm-pc:call:0x21/0x3C row 18 (does): The handle comes from the process's own table, and a full one fails with 0x04.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1307-1309` -> `1288-1290`

### ibm-pc:call:0x21/0x3C row 19 (does): A failed create by the drive that is not access denied or write protected is 0x03 or 0x02.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1327-1330` -> `1308-1311`

### ibm-pc:call:0x21/0x3D row 25 (does): A directory or volume-label name fails with 0x05 access denied.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1354-1358` -> `1335-1339`

### ibm-pc:call:0x21/0x3D row 26 (when): A failed open of a file that exists gives error 0x05 whenever the mode is not read only.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1421-1422` -> `1402-1403`

### ibm-pc:call:0x21/0x3D row 27 (when): With the share option on, a failed open of an existing file on a local directory drive also gives 0x05.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1421` -> `1402`

### ibm-pc:call:0x21/0x3D row 29 (does): A name that is a device opens that device instead of a file.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1392-1396` -> `1373-1377`

### ibm-pc:call:0x21/0x3D row 30 (does): A free slot of the file table is searched for; a full table fails with 0x04.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1374-1383` -> `1355-1364`

### ibm-pc:call:0x21/0x3D row 31 (does): The handle comes from the process's own table, and a full one fails with 0x04.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1385-1389` -> `1366-1370`

### ibm-pc:call:0x21/0x3D row 32 (does): The error code is cleared before the drive opens the file and restored after; error 0x0C from the drive ends the open with that code.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1407-1408` -> `1388-1389`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1411-1412` -> `1392-1393`

### ibm-pc:call:0x21/0x3D row 33 (does): A name that cannot be made into a full path makes the call fail.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1364` -> `1345`

### ibm-pc:call:0x21/0x3D row 34 (does): When that 0x05 test fails, the error is 0x03 if the path does not exist and 0x02 otherwise.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1424-1425` -> `1405-1406`

### ibm-pc:call:0x21/0x3D row 37 (does): A successful open adds a reference to the file, stores its slot in the process table unless it is an FCB open, and records the drive.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1415-1417` -> `1396-1398`

### ibm-pc:call:0x21/0x3E row 13 (out CF=1): A handle beyond the table or with no open file fails with 0x06.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1202-1205` -> `1183-1186`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1214-1216` -> `1195-1197`

### ibm-pc:call:0x21/0x3E row 14 (does): The file's table entry is freed when its last reference goes, except the console, aux and printer entries.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1225-1226` -> `1206-1207`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1228-1235` -> `1209-1216`

### ibm-pc:call:0x21/0x3E row 15 (out AX): On success AL is set to the reference count the file had before the close.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1235` -> `1216`

### ibm-pc:call:0x21/0x3F row 16 (out CF=1): An invalid or closed handle sets error 0x06.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1096-1098` -> `1077-1079`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1101-1103` -> `1082-1084`

### ibm-pc:call:0x21/0x40 row 16 (when): The result of a zero-byte write comes straight from the drive and is returned as is.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1153-1154` -> `1134-1135`

### ibm-pc:call:0x21/0x40 row 20 (out CF=1): An invalid or closed handle sets error 0x06.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1132-1134` -> `1113-1115`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1137-1139` -> `1118-1120`

### ibm-pc:call:0x21/0x40 row 23 (does): A write while the guest OS is running ends the emulator with an error.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1122` -> `1103`

### ibm-pc:call:0x21/0x41 row 13 (out CF=1): A failed delete can also return 0x13 write protected, which the drive left.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1584` -> `1565`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1588` -> `1569`

### ibm-pc:call:0x21/0x41 row 14 (when): The call sets short-name mode, and the find-loop delete for wildcard names is taken only when that mode is off.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1526` -> `1507`

### ibm-pc:call:0x21/0x41 row 16 (does): A device name fails with 0x05 access denied.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1491-1494` -> `1472-1475`

### ibm-pc:call:0x21/0x41 row 17 (does): A name that cannot be made into a full path makes the call fail.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1495` -> `1476`

### ibm-pc:call:0x21/0x41 row 18 (does): A read-only file cannot be deleted: the delete fails with 0x05, unless the name has wildcards.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1513-1521` -> `1494-1502`

### ibm-pc:call:0x21/0x41 row 19 (does): The drive's own delete decides the result.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1523` -> `1504`

### ibm-pc:call:0x21/0x41 row 20 (does): With long names on and not forced short, a wildcard name tries to delete each non-directory match of a find loop, and succeeds if at least one is removed.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1526-1537` -> `1507-1518`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1538-1549` -> `1519-1530`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1550-1561` -> `1531-1542`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1562-1573` -> `1543-1554`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1574-1585` -> `1555-1566`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1586-1590` -> `1567-1571`

### ibm-pc:call:0x21/0x42 row 15 (out CF=1): An invalid or closed handle sets error 0x06.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1159-1161` -> `1140-1142`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1169-1171` -> `1150-1152`

### ibm-pc:call:0x21/0x4E row 22 (when): A search for exactly attribute 0x08, except on a CD-ROM, goes down the volume-label path.

- changed `dosbox-x:src/dos/dos_files.cpp` lines `940`
  old:
  ```
  	if (attr == DOS_ATTR_VOLUME && !DOS_SearchIsOnCD(search)) {
  ```
  new:
  ```
  	if (attr == DOS_ATTR_VOLUME) {
  ```
- moved `dosbox-x:src/dos/dos_files.cpp` lines `983` -> `972`

### ibm-pc:call:0x21/0x4E row 23 (when): The test for exactly attribute 0x08 comes before the device check, so such a search with a device name is a label search.

- changed `dosbox-x:src/dos/dos_files.cpp` lines `940`
  old:
  ```
  	if (attr == DOS_ATTR_VOLUME && !DOS_SearchIsOnCD(search)) {
  ```
  new:
  ```
  	if (attr == DOS_ATTR_VOLUME) {
  ```
- moved `dosbox-x:src/dos/dos_files.cpp` lines `988-990` -> `977-979`

### ibm-pc:call:0x21/0x4E row 24 (when): The date and time of a device name are left at zero, with a note to use the current ones.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1042-1043` -> `1023-1024`

### ibm-pc:call:0x21/0x4E row 25 (when): A device name returns DOS_ATTR_DEVICE as the attribute, with size, date and time all zero, not the current time.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1043` -> `1024`

### ibm-pc:call:0x21/0x4E row 29 (when): The path is checked part by part before the search, and a bad part gives the path-not-found or no-more-files error.

- changed `dosbox-x:src/dos/dos_files.cpp` lines `860-871`
  old:
  ```
  uint16_t DOS_FindFirstPathError(const char * search) {
  	if (strchr(search,'"')) return DOSERR_PATH_NOT_FOUND;
  	const char * p=search;
  	uint8_t drive=DOS_GetDefaultDrive();
  	if (p[0] && p[1]==':') {
  		drive=(p[0] | 0x20)-'a';
  		p+=2;
  		if (!*p) return DOSERR_PATH_NOT_FOUND;
  	}
  	if (drive>=DOS_DRIVES || !Drives[drive]) return 0;
  	const bool on_cd=DOS_SearchIsOnCD(search);
  
  ```
  new:
  ```
  uint16_t DOS_FindFirstPathError(const char * search) {
  	if (strchr(search,'"')) return DOSERR_PATH_NOT_FOUND;
  	const char * p=search;
  	uint8_t drive=DOS_GetDefaultDrive();
  	if (p[0] && p[1]==':') {
  		drive=(p[0] | 0x20)-'a';
  		p+=2;
  		if (!*p) return DOSERR_PATH_NOT_FOUND;
  	}
  	if (drive>=DOS_DRIVES || !Drives[drive]) return 0;
  
  ```
- moved `dosbox-x:src/dos/dos_files.cpp` lines `872-883` -> `862-873`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `884-895` -> `874-885`
- changed `dosbox-x:src/dos/dos_files.cpp` lines `896-907`
  old:
  ```
  			if (!ch && c>p && !on_cd) return depth==0 ? DOSERR_NO_MORE_FILES : DOSERR_PATH_NOT_FOUND;
  		} else if (*start==' ') {
  			return DOSERR_PATH_NOT_FOUND;
  		} else {
  			size_t dots=0;
  			const char * dot=NULL;
  			for (const char * d=start;d<c;d++) if (*d=='.') { dots++; if (!dot) dot=d; }
  			if (dots==len) {
  				if (len>2) return DOSERR_PATH_NOT_FOUND;
  				if (len==2 && --depth<0) return DOSERR_PATH_NOT_FOUND;
  				dots_last=true;
  			} else {
  ```
  new:
  ```
  			if (!ch && c>p) return depth==0 ? DOSERR_NO_MORE_FILES : DOSERR_PATH_NOT_FOUND;
  		} else if (*start==' ') {
  			return DOSERR_PATH_NOT_FOUND;
  		} else {
  			size_t dots=0;
  			const char * dot=NULL;
  			for (const char * d=start;d<c;d++) if (*d=='.') { dots++; if (!dot) dot=d; }
  			if (dots==len) {
  				if (len>2) return DOSERR_PATH_NOT_FOUND;
  				if (len==2 && --depth<0) return DOSERR_PATH_NOT_FOUND;
  				dots_last=true;
  			} else {
  ```
- moved `dosbox-x:src/dos/dos_files.cpp` lines `908-919` -> `898-909`
- changed `dosbox-x:src/dos/dos_files.cpp` lines `920-923`
  old:
  ```
  	}
  	if (dots_last && depth==0 && !on_cd) return DOSERR_NO_MORE_FILES;
  	return 0;
  }
  ```
  new:
  ```
  	}
  	if (dots_last && depth==0) return DOSERR_NO_MORE_FILES;
  	return 0;
  }
  ```

### ibm-pc:call:0x21/0x4E row 30 (does): A volume search takes an optional drive, the label is the root's, and a name of dots or a missing directory fails.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `941-952` -> `930-941`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `953-964` -> `942-953`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `965-975` -> `954-964`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `976-982` -> `965-971`

### ibm-pc:call:0x21/0x4E row 31 (does): The search is split into a directory and a pattern; a trailing backslash fails with 0x12 unless it is the root with the volume-label attribute, and CD-ROM names are special.

- changed `dosbox-x:src/dos/dos_files.cpp` lines `926-937`
  old:
  ```
  bool DOS_FindFirst(const char * search,uint16_t attr,bool fcb_findfirst) {
  	ReplaceCurrentFindSnapshot();
  	LOG(LOG_FILES,LOG_NORMAL)("file search attributes %X name %s",attr,search);
  	DOS_DTA dta(dos.dta());
  	uint8_t drive;char fullsearch[DOS_PATHLENGTH];
  	char dir[DOS_PATHLENGTH];char pattern[DOS_PATHLENGTH];
  	size_t len = strlen(search);
  	const bool cd_dir = len && check_last_split_char(search, len, '\\') && DOS_SearchIsOnCD(search);
  	if(len && check_last_split_char(search, len, '\\') && !( (len > 2) && (search[len - 2] == ':') && (attr == DOS_ATTR_VOLUME) ) && !cd_dir) { 
  		//Dark Forces installer, but c:\ is alright for volume labels(exclusively set)
  		DOS_SetError(DOSERR_NO_MORE_FILES);
  		return false;
  ```
  new:
  ```
  bool DOS_FindFirst(const char * search,uint16_t attr,bool fcb_findfirst) {
  	ReplaceCurrentFindSnapshot();
  	LOG(LOG_FILES,LOG_NORMAL)("file search attributes %X name %s",attr,search);
  	DOS_DTA dta(dos.dta());
  	uint8_t drive;char fullsearch[DOS_PATHLENGTH];
  	char dir[DOS_PATHLENGTH];char pattern[DOS_PATHLENGTH];
  	size_t len = strlen(search);
  	if(len && check_last_split_char(search, len, '\\') && !( (len > 2) && (search[len - 2] == ':') && (attr == DOS_ATTR_VOLUME) )) { 
  		//Dark Forces installer, but c:\ is alright for volume labels(exclusively set)
  		DOS_SetError(DOSERR_NO_MORE_FILES);
  		return false;
  ```
- moved `dosbox-x:src/dos/dos_files.cpp` lines `988-994` -> `977-983`
- changed `dosbox-x:src/dos/dos_files.cpp` lines `1005-1012`
  old:
  ```
  	if (cd_dir) {
  		/* MSCDEX reads "X\" as directory X and no entry in it: only the label can follow */
  		if (attr != DOS_ATTR_VOLUME) {
  			DOS_SetError(Drives[drive]->TestDir(fullsearch) ? DOSERR_NO_MORE_FILES : DOSERR_FILE_NOT_FOUND);
  			return false;
  		}
  		strcpy(dir,fullsearch);
  		pattern[0]=0;
  ```
  new:
  ```
  	if (!find_last) {	/*No dir */
  ```
- changed `dosbox-x:src/dos/dos_files.cpp` lines `1013-1020`
  old:
  ```
  	} else if (!find_last) {	/*No dir */
  		strcpy(pattern,fullsearch);
  		dir[0]=0;
  	} else {
  		*find_last=0;
  		strcpy(pattern,find_last+1);
  		strcpy(dir,fullsearch);
  	}
  ```
  new:
  ```
  	if (!find_last) {	/*No dir */
  		strcpy(pattern,fullsearch);
  		dir[0]=0;
  	} else {
  		*find_last=0;
  		strcpy(pattern,find_last+1);
  		strcpy(dir,fullsearch);
  	}
  ```

### ibm-pc:call:0x21/0x4E row 32 (does): An FCB search of the CHKDSK program drops the directory attribute; the drive and the search fields of the DTA are set up.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1028-1033` -> `1009-1014`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1035-1037` -> `1016-1018`

### ibm-pc:call:0x21/0x4E row 33 (does): The search is remembered for FindNext in a snapshot, with the drive and a wildcard flag.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `927` -> `917`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1054-1055` -> `1035-1036`

### ibm-pc:call:0x21/0x5A row 6 (out CF=1): On failure CF is set and AX is the DOS error code the create left, which can also be 0x02 file not found.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1328-1329` -> `1309-1310`

### ibm-pc:call:0x21/0x5A row 13 (in CX): The file is always created with attribute 0x00, whatever CX holds.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1885-1896` -> `1866-1877`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1897-1908` -> `1878-1889`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1909-1915` -> `1890-1896`

### ibm-pc:call:0x21/0x5A row 14 (when): The name is eight random letters A to Z.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1906-1907` -> `1887-1888`

### ibm-pc:call:0x21/0x5A row 15 (when): A failing create returns false at once with the error code left set.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1913` -> `1894`

### ibm-pc:call:0x21/0x5A row 17 (when): The error code is cleared before the create and restored on success.

- moved `dosbox-x:src/dos/dos_files.cpp` lines `1899` -> `1880`
- moved `dosbox-x:src/dos/dos_files.cpp` lines `1914` -> `1895`
