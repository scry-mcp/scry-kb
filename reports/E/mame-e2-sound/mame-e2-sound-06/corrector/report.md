He terminado. El informe va en inglés porque el mandato fija ese idioma para el mensaje final.

**SLICE** mame-e2-sound-06 (rf5c68)

**FIXED** 1
- `rf5c68:register:0x07:write` row 8: the unconditional "the bank value from bits 3 to 0" is now "sets bit 7 as the sounding state, bit 6 as the mode, and bits 3 to 0 as the bank value the mode routes", which is what its own quotes 543-545 say and what MAME's 256-260 do.

**KEPT** 2, each with its line:
- `rf5c68:register:0x07:write` "agrees mame 3" — row 3 is a row about what a stored bit is for: `docs/new-emulator.md:440-442` closes it on the store and leaves the reading code to the document. rf5c68.cpp:256 stores bit 7 in `m_enable`; the reader's own pointer, rf5c68.cpp:122-126, is the reading code outside the entry. The same shape was read `ok` one slice earlier: `mame-e2-sound-01/reader/reader.tsv`, pokey 0x08 "agrees mame 2" ("1060 store carries D7 into m_AUDCTL; the bit's use is outside the entry, as the row says stored").
- `rf5c68:register:0x07:write` "agrees mame 6" — same rule; rf5c68.cpp:257-258 store bits 2 to 0 in `m_cbank`, and the reader's own pointer, rf5c68.cpp:217, is the reading code outside the entry.

**CHECK** rf5c68: `rows check --partial` rc=0 (TOTAL entries 9, items 184, open 0, faults 0).

**ALSO CHANGED** none. I re-read every other `agrees`, `unfollowed` and negation of the nine entries against the reader's three complaints: the other `agrees` cite the store their row names (226, 230, 234, 238, 242, 246, 250, 257-260, 259-260, 264-266, 264-269), the two `differs` cite whole bodies (279-282, 289-293), and 0x06's negation cites the only branch where the address is set (251-252).

**QUESTIONS**
1. The two KEPT are a reading question, not a check question: the reader applied the general `agrees` test (`docs/new-emulator.md:444`) without the specific rule for a stored bit (`docs/new-emulator.md:440-442`) that the writer followed and that the pokey reader accepted. If the coordinator rules the general test wins, both rows lose their purpose clause and become "bit 7 is stored as the sounding enable" and "bits 2 to 0 are stored as the channel bank", and the entries keep their evidence without the document's meaning.