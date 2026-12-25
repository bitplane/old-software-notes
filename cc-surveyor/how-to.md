# CC-SURVeyor 4: how to work it

CC-SURVeyor is a land-surveying program for MS-DOS by CIVILcomp. We used the shareware version, CC-COGO and CC-PLOT of 13 December 1990, unchanged and with the real date.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from its manual.
- The feature table is `features.md`, counts and film length are in `size.md`, the files are in `format.md`, and our test surveys are in `drawings/`. The film's words are in `film-script.txt`, and how it was made is in `film-steps.md`.
- The guide for users is `docs/cc-surveyor.md` in `oldcad`. It has the commands and the traps in general. This page has what a film maker needs on top.

## 1. Terms and limits

- `README.NOW`, 1 January 1991: the program may be used, copied and passed on, as long as copies have all the files and the fee for a disc isn't over $20. Registering cost $200 for CC-COGO, $100 for each other part, $400 for all four.
- **It saves, and it exports DXF, HPGL and DM/PL.** All 17 surveys were opened again after a restart, and the plots were the same, dot for dot.
- 99 points in a file. Point number 100 wasn't accepted: the program put the question again.
- No notice, no time limit, no key and no counter showed up in many starts on one day.
- CC-BALance and CC-CONTour aren't in it. So there's no balancing of a traverse and no making of contours.

Where it came from: `cad063.zip`, 331,472 bytes, on the CAD Tools CD-ROM on DiscMaster (item 6432, `programs/cad063.zip`).

## 2. Setting up in DOSBox-X

1. `CC.EXE` is a self-extracting ARJ file. Running it in DOSBox-X ended in "Illegal Unhandled Interrupt 6" without end, and a log of several GB. Unpack it with `7z x` instead: 11 files, 857,509 bytes. 7-Zip gives one warning.
2. Put the files in one folder, and make another for the surveys. No installing is needed.
3. `COGO` or `PLOT` starts it. A speed of 25000 cycles was fast enough.
4. Set the paths in Settings and save them with View/save. They go into `COGO.INI` and `PLOT.INI`.
5. The printer can be a file (`parallel1=file`). With the Printer toggle on, everything that is worked out is then there as text. That's the best record of a session.
6. **The mouse works only when DOSBox-X doesn't lock it** (`autolock=false`, `mouse_emulation=always`). Locked, the block stayed where it was. It's a block the size of a letter. Keys are quicker anyway.

## 3. The screen

- The menus and questions are a text screen of 80 by 25 letters, 720x400 dots. The plot is 640x480. **The picture changes size each time F10 is pressed.** A film has to cope with that.
- The box in the middle fills up with results, cyan and blue on black. Its title is the name of the survey.
- The three lines under it hold the questions. The answers so far stay there until the command starts again.
- The bar at the bottom shows the toggles, the command, the current point and the layer, in its colour.
- A letter opens a menu, a capital letter moves the bar to an item, and Return starts it. Grey items can't be used yet.

## 4. A piece of work, step by step

This is the practice piece, `drawings/practice.ccc`: a field divided in two equal parts.

1. Settings > Toggles: Lines and Printer on.
2. Cogo > Traverse. Point 1, 1000, 1000. Then for each side: angle code, angle, distance, next number. The last one gets number 6.
3. F10 to look. Escape.
4. Cogo > Inverse from 6 to 1: the field closes to 0.09 ft.
5. Cogo > Area, then Cogo > Inverse 1 2 3 4 5 1, then F4: 115159.6 square feet.
6. The same for 1 2 3 1: 38948.2. Half of the field less that is 18631.59.
7. Road/lot > area/Rotate: from 1, bearing end 3, along the bearing from 3 to 4, area 18631.59, new point 7. The program kept 18631.9 of that number, because its field has seven places, so 7 is 0.0015 ft out.
8. The area of 1 7 4 5 1 comes to 57579.5. Our own sum for exactly half is 57579.8.
9. Utility > Station line from 1 to 7, every 50 ft: posts 20 to 27.
10. Utility > Radial stakeout from 1 with 2 as backsight: the angle to turn and the distance for point 7.
11. Settings > Change layer and linetYpes. File > Save.

## 5. What else we learned

- After a wrong answer the same question comes again, mostly without a message.
- Existing numbers aren't overwritten without asking. Deleting and changing points don't ask.
- **Merge overwrites points with the same numbers, without asking.** Points 1, 2, 3 and 6 were replaced by those of the other survey, and point 7, which it didn't have, stayed (one try).
- Edit > reNumber can keep the old points, which makes a copy, but without lines.
- A scale factor of 2 in Rotate/translate asks if you're sure.
- `Tee inter`, `Cross inter` and `cul De sac` draw their curves but no straight lines.
- Heights are right to 0.001. One printed height differed from ours by 0.0001.
- Cogo > Traverse with a curve of 200 degrees gives right points. Going back over it with Inverse says 160 degrees to the other side. For 180 degrees, Inverse prints nonsense for the tangent, `% 243780.6244D+06`.
- Vertical curve asks for the elevation, the curve length, then the two grades. Swapping them gives nonsense without a warning.
- Modules > Plot in COGO starts CC-PLOT with the survey. Going back with Modules > Cogo and Escape at the question about saving ended at the DOS prompt, both times.
- Plot files get the name of the survey, and go to the program's folder, not to the survey's.
- Where the survey lies on the sheet follows the frame shown in Origin/plot size. Zoom out there first to see all of the frame.
- F10 keeps the view of the last look, also after zooming. Home shows everything again.
- Layer display switches layers off, separately in COGO and in PLOT. A layer that's off in PLOT is left out of the DXF too.
- The title screen has a person's name and address on it. Leave it out of a film.
- While it saves or asks for a file name, the program shows the folder's path in a grey box at the bottom left. Plot to File doesn't.
- File > Capacity says how many points the copy can hold: 99 here.
- The DXF was read back with a script of ours, and all points were right.

## 6. Not tried

Angle codes 6, 8 and 9, the 0.1 second setting, File > Dos command, sheet sizes B to E and a user's own size, Pause for pen chg, the IBM printers, the /E and /V options **[read only]**, printing on real paper, and surveys near the limit of 99 points.
