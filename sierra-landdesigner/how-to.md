# Running Sierra LandDesigner 3D 7.0

**Use Windows 98 SE in QEMU, not Wine.** Wine 11 runs it and saves, but does not draw the Start/Site/Design/Finish
tabs or the bottom object toolbar, so nothing can be drawn (`../try.md`, `try/`). In Windows 98 everything shows.

## Start, drive, stop
Work folder `~/work/sierra-landdesigner` (in the box). The ready machine is `WORK/vm/disk.qcow2`, an overlay
on `oc-try-my-pattern-designer/vm/base.qcow2` with the program installed. Disc 1 is `WORK/disc/3DLCUSTCD1.ISO`;
`WORK/xfer/` (read-only disk D:) holds `win98/` cabinet files and `mouse.reg`.

    B=<workshop>/tools/box; T=<workshop>/programs/sierra-landdesigner/new/notes/tools
    $B env SHOP=<workshop> sh $T/start-vm.sh          # wait ~2 min for the logon box
    $B sh $T/do.sh "keys esc" "wait 40"               # Esc, not Enter, at the logon box
    $B sh $T/do.sh "keys ctrl-esc" "wait 3" "keys r" "wait 5" "type C:\Sierra\Land3D\ld3d.exe" "keys ret" "wait 60"
    $B sh $T/do.sh "keys ret" "wait 30"               # first-run note about 3D acceleration
    $B sh $T/do.sh "shot /full/path/name.png"         # screen is 1024x768, 16-bit
    $B sh $T/stop-vm.sh                               # Start > Shut Down

QEMU runs inside `tools/sandbox` with no network and no window; it is driven through its monitor. The guest is slow
(TCG only): wait 5-10 s after a click, 20 s after New/Open/Save, 30-60 s for program start and tab changes.
`do.sh` commands: `click X Y`, `dblclick X Y`, `rclick X Y`, `drag X1 Y1 X2 Y2`, `keys ctrl-s`, `type TEXT`, `wait N`.

## Getting files out: a floppy
    $B sh -c 'mformat -C -i ~/work/sierra-landdesigner/vm/floppy.img -f 1440 ::'
    $B sh $T/do.sh "change floppy0 /full/path/vm/floppy.img raw"      # again after every QEMU start
Save As in the program: type `A:\name` (the name box is already selected). Copy out with `mcopy -i floppy.img ::name.3dl .`

## Screen positions (1024x768, maximised)
- Menu bar y=28: File 14, Edit 43, Features 84, View 128, Design Guide 183, Help 238.
- Tabs y=54: Start 35, Site 143, Design 272, Finish 383. Design sub-tabs y=74: Hardscape 38, Structures 126,
  Plants 197, Gardens 266, Irrigation 344, Dynamic F/X 434.
- Over the plan, y=99: 3D 242, Top 335, zoom in 369, zoom out 397, Visible Layers 469, Note 537, Ruler 570,
  Drag Select 602.
- Bottom toolbar: category buttons y=655 (Hardscape 115, sub-category 197, third 265); thumbnails y=695
  (x=115, 171, 227, 283, 335); Search Plants 37,680, Objects 37,703; **Draw Type** 990,695.
- Draw Type fly-out: lines: multi-line 915,682, single line 915,712; areas: rectangle 916,531, polygon 916,555,
  circle 916,578, free form 916,601.
- Start screen: Start a New Design 620,293; Designer Gardens Library 620,342; Open a Saved Design 620,391.
- Plan of a new design: the lot is the square from 385,147 to 842,604 (100 ft, so 1 pixel is about 0.219 ft).

## Building the machine again
1. Make `disc/` (copy of disc 1) and `xfer/` (`win98/*.CAB` etc. from the workshop's Windows 98 files, and `mouse.reg`
   from `programs/dress-shop-4/new/notes/tools/`). `start-vm.sh` makes the overlay and attaches the CD (E:) and xfer (D:).
2. At the logon box press Esc. Windows finds new hardware: press Enter through every wizard (answer `D:\WIN98` if asked).
   The restart at the end may hang on the splash: quit QEMU and start again.
3. `regedit /s D:\mouse.reg` (turns pointer acceleration off, from the next boot; until then clicks land twice as far).
   `control desk.cpl,,3`: High Color, 1024 x 768, "apply without restarting", Yes.
4. Run `E:\s3dl\Setup.exe`: Next, Yes (licence), Next (`C:\Sierra\Land3D`), OK, **Register Later**, OK (DirectX is new
   enough), **No** (Indeo video), untick "Display Read Me", Next, Finish. No serial number. If the registration window
   drops behind the setup background, click its taskbar button.
5. Shut down and start again. No restart, key or trial limit was seen; the CD was left in throughout.

## More notes
- A: stops working if the floppy image is swapped or ejected while Windows runs. Save to `C:\name` instead and, after
  `stop-vm.sh`: `qemu-img convert -O raw vm/disk.qcow2 c.raw; mcopy -i c.raw@@32256 ::name.3dl .`
- Work folder: run the scripts with `LD_WORK=<real path of the work folder>`; the overlay records the base disk's real path.
- On a busy machine allow 45-60 s for tab changes and dialogs; pointer moves can be lost (check points while drawing).
- Ctrl+O does nothing on the Lot Wizard (the screen a new design starts on): click the Design tab first.
- Save As over an existing name asks to replace it, with **No** as the default: send `y`.
- Finer test drawings were scripted with `d2/make.py` and `d2/s*.py` in the work folder `oc-data-sierra-landdesigner`
  (open a base file, check the title bar, do the step, save, copy off the floppy): about 100 s a drawing.
- Accented text: put a cp1252 text file in `xfer/` before QEMU starts, copy it in Notepad from D:, paste.
