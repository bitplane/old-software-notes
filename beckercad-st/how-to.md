# Running BeckerCAD ST in the workshop

Both the Abacus US-1.29 and 1.2 copies run in Hatari 2.6.1 with the US English EmuTOS 1.4 ROM, an ST with 4 MB, and the monochrome ST High 640 × 400 screen. The program starts with a blank `NEW.CAD` page and icon bar 1. The cabinet's copy of the publisher's manual is in the private job work folder as `reference/manual.pdf`, with OCR for searching in `reference/manual-search.txt`. Cite pages from the scan, using the PDF page markers in the OCR to find them.

## Start and stop

Run from the repository. The version argument is `129` for US-1.29 and `12` for 1.2.

```sh
p=programs/beckercad-st/new/notes/tools
"$p/prepare.sh"
"$p/start.sh" 129 1570
```

Run the launcher in a separate shell and leave it running. Wait for the blank BeckerCAD editing screen, roughly 12–20 seconds after Hatari opens. The script sets up Xvfb, starts Hatari and positions the window at (0, 0). Each version has its own C: and B:. The 1.2 images use MSA compression and 10 sectors per track. Hatari can mount the original MSA on A: directly, and the preparation script uses Hatari's `hmsa` to make raw copies for extracting files. US-1.29 arrives as three raw ST images. The script reads the local Hatari/EmuTOS bundle under `programs/cad-3d/setup` and the local mtools bundle under `shared/screening/cad-screen-3`.

The allocated display range is 1570–1579. Multiple simultaneous runs of the same version need distinct work copies to keep their writable disk images independent. If needed, set `BECKERCAD_WORK` to a distinct copy or subdirectory of the assigned work folder for both preparation and launch. The launcher defaults to `C:\BCAD.PRG`. `BECKERCAD_AUTO='C:\VF_EDIT.PRG'` or `BECKERCAD_AUTO='C:\BC_OUT.PRG'` selects an auxiliary program. `BECKERCAD_MONITOR=rgb` and `BECKERCAD_ROM=/path/to/file.img` allow alternate machine tests.

Stop the launched session by pressing Hatari's Right Alt+Q shortcut on its own display. The launcher then waits for its Hatari process and stops its own Xvfb. A graceful Hatari quit flushes the B: disk image. The PID printed by the launcher is local to that launcher process namespace when running in the sandbox. The shortcut can target the session across tool invocations via its unique hidden X display.

```sh
DISPLAY=:1570 xdotool key Alt_R+q
```

## Input and screen captures

`input.py NUMBER` accepts screen coordinates in 640 × 400 pixels. Use `home` once after the editor appears if the pointers disagree. Hatari consumes relative mouse input and clips large one-off movements. The helper sends short steps and waits before triggering a click. Move into a GEM menu from below its heading, wait, then move down to the desired item. Wait for the item to invert before clicking. After changing a drive or starting a save, give the selector at least two seconds to populate.

```sh
p=programs/beckercad-st/new/notes/tools
"$p/input.py" 1570 home c:428,353 w:.4 m:190,100 w:.3 b:1 \
  m:360,215 w:.3 b:1 m:553,306 s:/data/tmp/oc-try-beckercad-st/line.png
"$p/input.py" 1570 k:Control_L+semicolon
```

`m:X,Y` moves, `c:X,Y` moves and left clicks, `c:X,Y,3` moves and right clicks, `b:1` clicks at the current pointer, `k:Return` presses a key, `t:TEXT` types text, `w:SECONDS` pauses and `s:PATH.png` captures the emulator rectangle. Window coordinates and mouse travel are for default monochrome mode.

## Files and restart test

- A: is the original program disk extracted from its ZIP. The archive members are read-only and the launcher uses Hatari's automatic floppy protection.
- C: is `$BECKERCAD_WORK/v129/c` or `v12/c`, with the system, library and auxiliary contents merged. It supplies `BCAD.PRG`, `B_CAD.RSC`, `CADFONTS`, symbols, samples, macro and plotter files. C: reads work. A US-1.29 native save to the workshop's GEMDOS C: reported “Insufficient memory available on the selected disk to save the graphic data!” With the same program, saving to the writable FAT12 floppy B: succeeded.
- B: is `$BECKERCAD_WORK/v129/drawings.st` or `v12/drawings.st`, a private writable 720 KB image. The expected free space before the first save is 728,064 bytes. The launcher creates it once with `hmsa … DS`. Copy files out with mtools after Hatari has quit.

Draw a line with icon bar 1, top-row diagonal tool at (428, 353). Click the two endpoints and leave the page with the mouse. Choose **File → Save as…**, click drive **B**, then click **Selection** after the list has finished loading. Press Escape to clear the field, type the name including `.CAD`, and press Return. A name typed without an extension in 1.2 produced a real extensionless file. The title bar displayed the saved path. Exit and wait for the B: image to flush.

```sh
mtools=shared/screening/cad-screen-3/root/usr/bin/mtools
disk="$HOME/tmp/oc-try-beckercad-st/v129/drawings.st"
"$mtools" -c mdir -i "$disk" ::
"$mtools" -c mcopy -i "$disk" ::LINE129.CAD /data/tmp/oc-try-beckercad-st/LINE129.CAD
```

Restart the emulator from the launcher. At the fresh blank page, use **File → Open** or **Ctrl+;**, choose **B:**, single-click the file and press Return once. If asked to discard a drawing, confirm only after the old drawing is saved. The factory-style empty page opens the selector directly. Capture the reopened drawing with the cursor outside the page. See the two single-line files and screenshot pairs in [testdata](../testdata/README.md).

## Auxiliary disks and reference files

The two auxiliary disks supply byte-matching `BC_OUT.PRG`, `VF_EDIT.PRG`, `AUTO/GDOS1_1.PRG`, `ASSIGN.SYS` and `README2.DOC`. Preparation moves the copied `AUTO` directory beside the guest C: drive as `gdos-auto`, leaving the editor boot independent. The auxiliary README says GDOS must be loaded before BC_OUT, with the supplied Epson FX-80-compatible driver under `PRINTER.SYS` and `META.SYS` registered as device 31. It specifies **Print → Metafile** to write `GEMFILE.GEM`. Enable the guest AUTO folder from `gdos-auto` for an independent output test and preserve the writer's output on B: if necessary. These output instructions come from the disk readme and need to be checked in the running accessory.

The system-disk `README` differs by version. The 1.2 note documents the numeric keypad Enter color timing toggle. The US-1.29 note also lists Escape and Shift+Escape crosshair behavior, line-width rendering in zoom mode, Shift+Tab, pen widths 0–4, numeric-keypad line styles, the active-layer marker and fractional inch/foot displays.
