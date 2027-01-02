# Mini-CAD guide: what is not covered by a try

- Monochrome / high resolution: not tried; the guide only says to use medium resolution.
- A real TOS ROM: not tried (EmuTOS 1.4 only). The wireframe-ball bus error (3 times of 3) may be EmuTOS's alone.
- Alternate+Help screen print on a real ST: not tried, left out of the guide.
- Drawing times: only the box was timed (20, 20, 10: about 12 s at 8 MHz, Hatari).
- From the source or `b.o` only: three-sided tube at `GZ` 12, edge pass after every button, `kantof`/`kanton` ending wireframe, wireframe not clipped to the area, depth slant 0.3, `Neu MP` limit of depth -200..200, `kugel`/`zyl`/`cubus` demos' mode changes.
- `GZ` 10 and 18 tubes were seen only once (`shots/tube-gz-10-18-12.png`): GZ 10 shows an open part, GZ 18 nothing.
- The source comments suggest that two angle changes such as 1 and 3 might loop (float steps); 1 and 3 finished normally, so the guide only quotes the manual.
- Year: nothing in the program shows one. 1986 is the date of all 18 files on the CD "Atari Forever 1" (5 Feb 1986), which may be an unset ST clock.
- `S100.C` (100x100) is older than the program (200x200); `K.C`, `C.C`, `Z.C` agreed with what was seen.
