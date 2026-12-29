# Running My Pattern Designer 1.05 (demo)

## What the files are
- `original/MPD_Demo.exe` is **not the program**. It is an 8-minute narrated RoboDemo (Flash) movie. It plays in wine.
- The program is in `../downloads/MPD_1_05_update.exe` (InstallShield; Wayback source in `../downloads/SOURCES.md`).
  The update holds the whole engine, pages and 95 .pat files, but lacks some help pictures, toolbar art and the launcher.
  The maker's full demo installer (MPD.exe, ~47 MB) is archived only as a 404.
- Manuals: `../downloads/MPD-manual-2007.pdf`, `-2012.pdf`. Text copies: `WORK/help/`.

## What did not work
- wine: the program is HTML + JScript pages driving COM objects in `MyPatLib.dll`. No Internet Explorer there. (Wine is only used to unpack the installer.)
- Windows 98 with its own IE 5.0: runs, but drop-down menus are clipped where the drawing iframe starts. **Use IE 6 SP1.**
- Opening `Catalog.htm` renamed to `.hta`: "top.rand - Object doesn't support this property". Use IE kiosk (`-k`).
- KVM: "SHELL32.DLL file is linked to missing export SHLWAPI.DLL" at every boot. Use `accel=tcg`.
- `regsvr32 MyPatLib.dll`: "DllRegisterServer failed 0x80040154". Import `tools/MPD.REG` instead.

## Start, drive, stop
`WORK` = `$HOME/tmp/oc-try-my-pattern-designer`. The ready machine is `WORK/vm/disk.qcow2`
(spare copy of the finished stage-1 machine: `vm/disk-ready.qcow2`). It is an overlay on `vm/base.qcow2`.

    cd programs/my-pattern-designer/new/notes/tools
    sh start-vm.sh                       # wait ~2.5 min for the login box
    sh do.sh "keys esc" "wait 130"       # Esc, NOT Enter, at the login box
    sh do.sh "keys ctrl-esc" "keys r" "wait 5" "type C:\\MPD.BAT" "keys ret" "wait 90"
    sh shot.sh now                       # WORK/shots/now.png, screen 1024x768
    sh do.sh "click 51 11" "wait 6"      # File menu
    sh do.sh "keys alt-f4" "wait 10"     # close the program (File > Quit asks, then does nothing)
    sh stop-vm.sh                        # Start > Shut Down

No window is opened and there is no network. The guest is slow (no KVM): wait 5 s after a menu click,
15-30 s after anything that redraws, and look at the screenshot before going on.

Menu bar x positions (y=11): File 51, Size 153, Catalog 255, Options 357, Help 459. Items are 25 px apart from y=32.

## Building the machine again
1. Start from any Windows 98 SE disk image (I copied the workshop's no-network one) and have its `win98` cabs ready
   for the new-hardware wizard.
2. In a folder `xfer/` put `MPD/` (the installed 1.05 folder: run the update under wine in a throwaway prefix),
   the IE 6 SP1 CD files in `IE6/`, and everything from `tools/*.BAT`, `*.REG`. `start-vm.sh` shows it as `D:`.
3. In Windows: run `D:\IE6\ie6setup.exe`, Typical; let it restart. If the restart hangs at the splash, quit QEMU and boot again.
4. Run `D:\SETUP.BAT` (copies the program, registers it, sets mouse and 1024x768, puts `C:\MPD.BAT`, copies data folders).
   SETUP.BAT as written was assembled from the steps I ran one at a time; it has not been run whole.

## Traps
- **Current folder is the Desktop.** IE ignores the `cd` in MPD.BAT, and the program uses relative paths.
  Saves go to `C:\WINDOWS\Desktop\MyMeasurements`, settings to `Desktop\MPDSettings.txt`.
  Without `Desktop\MyPatterns` the Fit Test radio buttons **silently do nothing**. `tools/DATA.BAT` copies
  MyPatterns, MyFabrics and MPDAlias.txt there (already done on `disk.qcow2`).
- No printer is installed: Page Setup only says so.
- Toolbar y=40: printer x=33, scale 75, grid 121, measure 168, sloper 213, view 260. Clicking an icon steps to the next value.
- The start-up splash goes away on a click or on choosing a menu.
- Never press Alt+F4 on the bare desktop: it opens Shut Down.
- A dialog drawn by the page (light blue box) is closed with its own Done button. Done may ask to save measurements:
  OK opens Save As, Cancel keeps the change without saving.
- Saving measurements: Save > OK on "Saving file ..." > Save As box > Save button at (374,212).
  A `/` in the set name becomes `_`.
- Missing pictures show as a red X (model panel, some help). That is the update lacking them, not a setup fault.
- Files into the guest: put them in `xfer/` and restart, or swap a floppy live:
  `sh do.sh "change floppy0 fat:floppy:/full/dir raw read-only"` (A:). Repeat the command after changing the folder.
- Files out (tested): shut down, `qemu-img convert -O raw vm/disk.qcow2 x.raw`, then take the FAT partition from sector 63
  (`dd if=x.raw of=p.fat bs=512 skip=63`) and `7z x p.fat` in a new empty folder.

## Added by the second Explore agent (2026-12-28)
- The guest (vm/disk.qcow2) now has a printer "Apple Color LW 12/660 PS" on FILE:. Print to `C:\OUT\name.ps`, not to
  a floppy (a swapped floppy fails). After shutdown `~/work/my-pattern-designer/scripts/getout.sh` copies C:\OUT,
  MyMeasurements and the settings to `out/guest2`. Other helpers there: a.sh (commands + screenshot), pr.sh (print
  selected pages to a file; Select All first if there are several), openmea.sh (load a set), fit.sh.
- tools/mon.py: right click fixed (QEMU button 2, was sending the middle button).
- Restart Windows every hour or so: after about 20 prints it ran out of system resources.
- Ghostscript could not read .ps files in the shared folder (permission denied): render from a copy under ~/tmp.

## Catalog menus and the toolbar (third Explore agent, 2026-12-29)
- Catalog lists vanish a few seconds after the pointer leaves them, also while the pointer travels there from a
  screen corner. Move only relatively, inside the lists: `~/work/my-pattern-designer/scripts/walk.py PREFIX
  BODY_Y Y1 Y2 ...` (body 32/57/82/107; items 25 px apart; first item of list k at y = 82+20*(k-1), x = 305+90*(k-1)).
- tools/mon.py: pointer moves slowed down (the busy guest dropped moves and clicks landed far off).
- Toolbar arrows (y=44): scale x=94, grid 132, measurements 178, reference 224, view 270; search arrow (440,37).

## Added by the Write stage (2026-12-29)
- **Simpler way to build the machine:** `../downloads/MPD_1_05_update.exe` installs inside Windows 98 SE + IE 6 by
  itself (tested on a copy of the disk with the hand-copied program and its registry keys removed). No wine unpacking
  and no `MPD.REG` needed. It installs to `C:\Program Files\My Pattern Designer\MPD`; open `Catalog.htm` there.
  Then copy `mypatterns` to `Desktop\MyPatterns` (and `myfabrics`, `MPDAlias.txt`), as `tools/DATA.BAT` does.
- Opened that way the program has the ordinary IE window round it: menu bar y=128, items 25 px apart from y=149
  (kiosk mode: y=11 and 32). Size gets an extra "Complete Chart" item after Import Measurements has been run, which
  shifts Fit Test and Load down by one.
- The Measurement Wizard reopens in the Advanced view if that was last used. Don't click where "Advanced >>" was: in
  the Advanced view that spot is the Hips 3% radio button.
