# Running Campus Draft and ZZ-Draft for the workshop

The working directory is `~/work/campus-draft-atari`. In it, `c-de/` and `c-fr/` are writable GEMDOS C: drives. The emulator is Hatari 2.6.1 with EmuTOS 1.4, Atari ST, 4 MiB ST-RAM and the 640×400 monochrome monitor. Both editors require monochrome. The two releases identify themselves on the Atari menu as [Campus Draft by Technobox GmbH, April 1988](screens/de-about.png) and [ZZ-DRAFT v1.0, published by Human Technologies, April 1988](screens/fr-about.png).

Run `./prepare.sh` from this notes directory to build fresh drives in an empty `CAMPUS_WORK` directory. It unpacks the two German LZH archives and the original French floppy into separate directories. The German file pairs are `DRAFT.PRG` with `DRAFT.RSC`, and `OUTPUT.PRG` with `OUTPUT.RSC`. The French editor uses `ZZ_DRAFT.PRG` with `ZZ_DRAFT.RSC`. The French root includes its own Output 1.2, `OUTPUT.SET`, `SLM804.SYS`, and `TRACE.SYS`. Keep each PRG with its own same-named RSC. French disk extraction requires `MTOOLS_SKIP_CHECK=1` because mtools otherwise complains about the media bytes `f7/f9`. The script uses the repository's Hatari and mtools build and the workshop EmuTOS 1.4 ROM.

The archived French `CONTROL.ACC` and `DESKTOP.INF` are present in the unpacked material. Booting the French extracted drive with them present got as far as a white screen and an EmuTOS bus error at address `00400000`. A fresh setup that omitted both from C: launched the editor and Output. The working original-image copy remains in `fr/ZZDRAFT.ST`. The French `LISEZ.MOI` says that in November 1988 the same folder layout was consolidated onto one double-sided 3½-inch disk. It lists optional electrical/electronic, logic, hydropneumatic, mechanical and building libraries, and requires at least 1 MB for dot-matrix printing of PLT in Output.

## Start a session and drive it

From this notes directory, launch in a terminal or a persistent command session.

```sh
./launch.sh de
CAMPUS_DISPLAY=1551 ./launch.sh fr
CAMPUS_PROGRAM=OUTPUT.PRG ./launch.sh de
CAMPUS_DISPLAY=1551 CAMPUS_PROGRAM=OUTPUT.PRG ./launch.sh fr
```

Start one program per hidden display. The default is `:1550`, with `:1550` through `:1559` accepted. Wait for the application menu, usually about 10 seconds after a cold start. `CAMPUS_NO_AUTO=1` gives the EmuTOS desktop, where you can open C: and double-click a PRG. Add Hatari switches after the edition argument if needed. `CAMPUS_ROM` overrides the ROM. The editor and Output both start directly from C:. When a run is done, use `./drive.py k:Alt_R+q` on its display, or interrupt the foreground launcher. The launcher exits and stops the Xvfb and Hatari children it started. The launcher records its three PIDs in `pids-N`, leaves diagnostic logs in `hatari-N.log` and `xvfb-N.log`, and places any captured screenshots in `shots/`.

`drive.py` adapts the workshop Atari mouse/keyboard driver to the job displays and work directory. The 640×400 framebuffer is at the top left. Hatari receives relative mouse motion. Start with `home` after a new launch, and use it again if modal dialogs desynchronize the X and Atari positions. `m:X,Y` hovers, `c:X,Y` left-clicks, `c:X,Y,3` right-clicks, `d:X,Y` double-clicks, `g:X,Y,X,Y` drags, `k:Return` sends a key, `t:TEXT` types text, `w:1.5` waits for rendering, and `s:NAME` captures `shots/NAME.png`. Some dialogs fill in slowly. Use `w:1.3` before capturing file selectors. At a drawing point prompt, type `x=20,y=30` and press Return to enter the point. The `(a)` prompt uses sheet coordinates, and `(r)` uses offsets from the preceding point. Use Escape to clear the prefilled name in the EmuTOS selector, then type a full Atari filename such as `COORD.DRA`. The Atari menus drop when hovered. Move within the menu heading before descending to an item to keep the correct menu open.

## Repeat the original line test

Start the appropriate editor and then run:

```sh
./drive.py home m:75,9 w:.3 c:77,43 w:1.2 t:LINEDE c:351,205 c:386,232 w:1.6
./drive.py c:24,94 c:250,165 c:510,280 c:510,280,3
./drive.py m:75,9 w:.3 c:100,91 w:1.4 c:218,361 w:1.5 s:de-save-result
./drive.py m:75,9 w:.3 c:100,106 w:1.4 c:218,361 w:1.5 s:de-plot-result
```

For French, set `CAMPUS_DISPLAY=1551` on all drive commands and use the name `LINEFR`. The selector will ask about replacement if the files already exist. Pick a fresh 8.3 name when repeating. The procedure creates a native A5 drawing on active layer 1 with one solid segment. `Datei > Sichern als` or `Fichier > Sauve .DRA` writes the drawing. `Datei > Plotdatei` or `Fichier > Sauve .PLT` writes an output file. The two pairs are byte-for-byte identical for the same drawing, regardless of the internal name shown in the saving status. The files are in [testdata](../testdata/README.md).

Quit the emulator, restart it, open `Datei > Laden` or `Fichier > Charge`, and double-click the saved DRA. In EmuTOS's `ITEM SELECTOR`, double-click directories to enter them, use the parent icon at the left of the file mask to go up, and double-click a file to open it. The commands `./drive.py home m:75,9 w:.3 c:77,59 w:1.4` open the load selector. The list row changes with the drive contents. The save and reopen were confirmed in both editors after fully closing the Hatari processes. Use Enter to dismiss the two About dialogs if clicking their OK area does not close them.

## Preview a PLT

Launch the German `OUTPUT.PRG`. The title in the active window is `Campus Output`. Double-click the blank first numbered row near `180,63`, then double-click the PLT in the selector. Click the monitor icon at `47,248`, then select the `SCREEN.SYS` driver at the root of C:. The output view displays a rectangular page boundary and the plotted line. Return closes the preview. Both original drawing files were successfully previewed using German Campus Output. To reproduce the French PLT preview, copy the saved `LINEFR.PLT` into `c-de/` and open it there.

French Output 1.2 can queue its own PLT. The French disk lacks `SCREEN.SYS`, and loading the German `SCREEN.SYS` in French Output produced [System Error!](screens/fr-output-german-screen-error.png). Use the successful German preview to inspect French PLT until a matching French screen driver is available. The French plotter and laser drivers are separate from this preview path.

## Reference material

The archive sets contain program and resource files, German and French example drawings, library files and Output drivers. There is no German manual or help file in these archives. The GEM Desk menu runs the About dialog and has room for installed desk accessories. The French disk's short `LISEZ.MOI` was read above. The contemporary [Campus Draft review in ST-Computer, July 1988](https://stcarchiv.de/st-computer/1988/07/campus-draft) covers the five toolbar sections, pen widths and styles, nine layers, symbols, hatching, dimensioning, and printer/plotter/laser use. It reports that Campus CAD 1.3 reads Campus Draft drawings and libraries. Its text is secondary evidence alongside the resources and the menus observed here.

The finish stage used `CAMPUS_WORK` set to its own folder and displays 1558-1559; `--printer FILE` after the edition argument of `launch.sh` captures what Campus Output prints. Quitting a program from its menu leaves Hatari running: stop it too.

## Scripting notes from the one-of-each drawings (January 2027)

- Move down from the menu title before moving sideways (`m:head,9 m:head,27 m:x,27`), or a neighbouring menu opens.
- In the symbol list hold the button (`down w:.4 up`); a short click is not taken. Activate the library again after **Neu**.
- A typed second point at symbol placement and definition is relative to the first.
- Text with umlauts: start Hatari with `etos512de.img`; the US keys `' ; [` then give ä ö ü (Shift for capitals, Shift+3 for §). Type `x=30,y=40` with `=` as Shift+0.
- **Datei > Blatt information** (the fourth button, at 98,35) shows the open drawing's name: check it before a screenshot.
