# Running MiniCad+ 1.0 (Macintosh) in the box

Basilisk II, Quadra 650 ROM, System 7.5.3, 8-bit colour; files and checksums as in the workshop's Mac notes. Work folder
`~/work/minicad-mac-1`, display 395 (both named in the tools). Every command below goes through `tools/box`.

## Once
1. `dl/`: BasiliskII-x86_64.AppImage, Quadra-650.rom, System753.dsk; extracted AppImage in `emu/b2`.
2. Original: `unar` the .hqx, then the .sit: five DiskCopy 4.2 images; `dc42.py` turns each into a raw HFS image, `emu/mc1.dsk`..`mc5.dsk`
   (program, program 2, System Disk, Template 1, Template 2). Ready ones are in the work folder's `emu/`. Copy the tools to `scripts/`.
3. `build.sh` makes `emu/boot.dsk` (+ `emu/prefs`) with `:MiniCAD`: **program from disk 2**, templates, a few samples.

**Disk 1's program is infected with the nVIR virus** (`nVIR` resources and `CODE 256`; disk 2's has none; the other CODE is identical).
Use disk 2 only. (`oc-try-mac-two`'s boot disk has the disk-1 copy in its `:MiniCAD`: don't run that one.)

## Each session
- `timeout 90 bash scripts/start.sh` boots to the Finder and pauses the emulator. After an unclean stop: Return.
- `bash scripts/act.sh SHOT ACTION...` (actions at the top of the script; coordinates of the 640x480 Mac screen; picture in `shots/SHOT.png`).
  `mi:TITLEX,N` picks menu item N (separators count). Title x: File 52, Edit 90, Tool 128, == 162, Text 197, Page 240, △ 274, Color 308,
  Fill 348, // 378, ⌘ 402, § 425. Submenus: `ms:52,10,180,1` (Export > PICT), `ms:274,7,440,4` (3D View > Front).
- Start the program: `c:599,66 cmd:o s:3 t:MiniCAD s:1 cmd:o s:5 c:178,191 cmd:o s:15`. New drawing: `mi:52,1`.
- End: `quit.sh` (answer "Save changes?"), then `shutdown.sh`; `stop.sh all` at the very end. Screenshot before shutdown.
- First launch of a fresh install asks Customer Name, Company, Address, Phone (no serial). Type something neutral, OK.

## Traps
- **Never stop the emulator with MiniCad open.** We did once (stuck at a save dialog); the next launch said "This application is an
  invalid copy." Running `build.sh` again (fresh from the original) cured it. The boot disk left now may be in that state: rebuild.
- Close (Cmd-W) and Quit ask "Save changes to X?" even straight after saving. No = (235,197), Yes = (235,165).
- A polyline in progress takes menu clicks as points; finish with a double click (`xdotool click --repeat 2 --delay 200 1` worked
  where `dc:` did not).
- After a "Create ..." dialog left on "Next Click", the next click anywhere places the object, even over the tool palette.
- Fill pattern and line weight stay set for later objects and new drawings.
- Keep one box call under about 170 s (six drawings are too many). A killed script leaves dialogs up, and the next typing lands in them.
- `act.sh`: `dbl:X,Y` is the double click the Mac takes (`dc:` often misses; check the dialog is up before typing). Option key = `kd:Super_L ... ku:Super_L`.
  `mi:`/`ms:` move straight down first, so that an open submenu does not catch the pointer. A box call over 170 s is cut off.

## Many drawings at once: write them as text
File > Import > Text runs a MiniPascal program: the language that Export > Text writes. All 244 drawings in `testdata/fine` were made like that, about 20 s each on three Macs side by side.
- `tools/gen.py DIR` writes the texts (Mac line ends, one per drawing). Plain statements are enough, without a PROCEDURE. Menu commands work too: `DoMenu(MClipSurf,NoKey);`, and `SelectObj(Name:'ONE')` after `NameObject('ONE')`. A mistake gives
  "A MiniPascal error has occurred" and a file `Error Output`. Colours, patterns, arrowheads and text settings stay from the drawing before: set them all first.
- `tools/drv.py N boot | make NAMES | open NAMES | do ACTIONS | stop` drives Mac number N (display 395 + N, folder `iN` in the work folder with its own disk and shared folder `iN/xfer`). `make`: new, import, extra mouse actions from `post/NAME`, save, export text and PICT,
  close; `tools/pack.py` then collects data fork, MacBinary and exports in `out/`. `open`: opens again and takes a picture. The paths at the top need changing for another work folder. Never boot a Mac while a run on it is still going.
- Saving to the "Unix" volume (Basilisk's shared folder) puts the resource fork in `.rsrc/NAME` and the type in `.finf/NAME`; without them the program says "Resource Manager error!".
- MiniCad gets short of memory after about 15 drawings: raise its size in Get Info (SIZE resource) to 7000 K and give the emulator 32 MB.
- Placing a dimension by click: select the object, Tool > Dimension, move, wait a second, click. The pointer lags; clicks sent straight after a jump land short.
