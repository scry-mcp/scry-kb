SLICE dx-g8-vother-02 (dictionary vother): rows read 94, closures read 8. Verdicts: ok 98, agrees-no 2, over 1, vs 1.

Not ok:

- vother:register:0x03, agrees dosbox-x row 2 — agrees-no. The cited line 87 (`vga_other.cpp`) stores `val & 0xf`, but nothing shows the row's "writing zero provides no HS"; that effect is at `src/hardware/vga_draw.cpp:7668` (`hrend = hrstart + vga.other.hsyncw`).
- vother:register:0x09, agrees dosbox-x row 2 — agrees-no. The quote `vga_other.cpp 111-113` includes the resize at line 112, effect the row does not state and no extra note covers, unlike R0, R1, R4, R5 and R6 where it is a separate note.
- vother:register:0x1C, row 3 — over. `vga_other.cpp 281-288` resets the palette index only inside `if (hercCard == HERC_InColor)`; a non-InColor read goes to `unhandled`/`LOG` at 290-291 without the reset, though both reach `return ~0` at 293.
- vother:register:0x10..0x1F, row 4 — vs. The sentence matches `vga_other.cpp 992-995` but its subject, a CPU write selecting a palette location, is what official row 2 (`Tandy1000SL-Technical-Reference.raw.txt 835-837`) speaks of; the `agrees` on row 2 already cites the same lines, so `extra` is the wrong class.