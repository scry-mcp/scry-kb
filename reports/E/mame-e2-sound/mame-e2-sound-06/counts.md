# rf5c68: what the slice holds

Entries written: 9 of 9 listed.
- rf5c68:register:0x00:write (envelope)
- rf5c68:register:0x01:write (pan)
- rf5c68:register:0x02:write (FDL)
- rf5c68:register:0x03:write (FDH)
- rf5c68:register:0x04:write (LSL)
- rf5c68:register:0x05:write (LSH)
- rf5c68:register:0x06:write (ST)
- rf5c68:register:0x07:write (control reg)
- rf5c68:register:0x08:write (channel on/off reg)

Entries not written: none. No key was merged: each of the nine listed keys is its own entry.

Rows by party: doc 37, mame 5 (3 `extra`, 2 `differs`). 42 rows, 72 quotes.

Verdicts by class: agrees 14, all agreeing; no `differs`, `absent` or `unfollowed` verdict. The two `differs` are notes on the control register's access row, not verdicts, because that row's subject is `is`.

Other closures: decode 9 (the `switch (offset)` line of each entry's case), layout 8, electrical 1 (the RAMC1B/RAMC2B pin note).

Callees added or changed: none. `m_stream->update()` and the sample-end callback do not lie in any entry's case body.

Official lines: 160 declared, 157 owned by an entry, 3 closed in the dictionary (the page header inside the FDL/PAN page), 0 owned by none.

Documents: found and added one, RF5C68A (Ricoh datasheet EK-013-8811). Capture `RF5C68A.raw.txt` made with `pdftotext -raw` 26.10.0 from the PDF kept as `RF5C68A.pdf`; the row is in the lane's `knowledge_index/datasheets.json` with the console5 copy as its URL and the Wayback snapshot as its archive. None left to OCR.
