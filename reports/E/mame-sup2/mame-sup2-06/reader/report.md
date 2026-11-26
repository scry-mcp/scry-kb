SLICE mame-sup2-06

- Rows read: 27
- Closures read: 8
- Verdicts: `ok` 31, `agrees-no` 1, `unfollowed-no` 3

Every line that is not `ok`:

```
z80scc-commands	z80scc:command:0x130	agrees mame 3	agrees-no	1810-1811 step the pointer whenever the FIFO is non-empty, with no WR1 mode condition and no show of the special-condition hold; that lock is in data_read at 2386-2399
z80scc-commands	z80scc:command:0x240..0x27F	unfollowed mame 2	unfollowed-no	2025 calls the channel's own reset: device_t::reset (src/emu/device.cpp:346) runs z80scc_channel::device_reset at z80scc.cpp:1125, so the line does establish the row
z80scc-commands	z80scc:command:0x280..0x2BF	unfollowed mame 2	unfollowed-no	2029 calls m_chanA->reset(), the same device_t::reset running z80scc_channel::device_reset at 1125, so the line establishes the row
z80scc-commands	z80scc:command:0x2C0..0x2FF	unfollowed mame 2	unfollowed-no	2039 and 2046 call m_uart->reset(), the device's device_t::reset, which runs the channels' device_reset (1125) and the hard-reset values of device_reset_after_children (502), so it is the hardware reset
```