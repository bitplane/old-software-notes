# How to run and drive 3D Landscape 1.0 (working notes)

## What it needs
Windows 3.1 in DOSBox-X (`machine=svga_s3`, 32 MB, 486, 60000 cycles; `tools/work.conf`), display driver "Super VGA (800x600, 16 colors)".
The program wants 256 colours and says so at every start ("Too Few Colors: 16", press Return).

## Install (already done in the work folder)
Extract all five `DISK0n.IMG` into ONE folder (`floppy`), mount it as A:, File > Run `A:\SETUP.EXE`, Continue, keep `C:\BTW`, Continue (about 10 minutes).
If it stops at 71% with "Could not open the file named: 'C:\~MSSTFQF.T\LDCMPBMP.EXE'", `chmod u+w` that folder on the host and Retry.

## Start, drive, stop
    export OC_W=$HOME/tmp/oc-try-landscape-3d-btw OC_DISP=2738 OC_WORKSHOP=/path/to/oldcad-data
    tools/start.sh 25                 # Xvfb + DOSBox-X + Windows, mouse captured
    tools/g.py dclick 218 235 : sleep 25       # icon "3D Landscape" in group Books That Work
    tools/g.py click 104 230 : sleep 15        # the "Designer" leaf on the title window
    tools/g.py key Return                      # OK on "Too Few Colors: 16"
    tools/g.py shot NAME              # -> $OC_W/shots/NAME.png, guest screen 800x600
    tools/stop.sh [all]
Coordinates are guest pixels. `g.py`: click/rclick/dclick x y, drag x1 y1 x2 y2, key, type, sleep, shot; separate commands with `:`.
Quitting the Designer opens the How-To Guide (its Exit button is about 582,256). Then File > Exit Windows in Program Manager, or just stop DOSBox-X.

## Positions in the Designer (800x600, window maximised)
- View buttons: Top View 46,68; 3D View 27,110; Slope 63,110. How-To Guide 131,66. Zoom In 113,110; Zoom Out 148,110.
- Materials Estimator 27,158; Plant Selector 66,158; Shadow Caster 104,158; Growth Over Time 144,158.
- Tabs (x about 146): Lot y=201, House 223, Trees 246, Shrubs 269, Plants 292, Project 315, Struct 338, Utility 361, Other 384, Tools 407.
- Icons on a tab, left to right and down: x=50 / 101; y=207, 250, 293, 336, 379.
- Canvas about x 214..751, y 70..500 = the whole plot at first zoom.
- `tools/place.py TAB ITEMS` places several tools in a grid; `tools/save.sh NAME` does File > Save As.

## Traps when scripting
- Return (Enter) is "Inspect Item" for the selected object, not only OK.
- Escape does not close the Save As dialog: click Cancel (576,254).
- A window, door or garage door dropped away from a house gives "No house is close enough to attach this item to."
- Press `alt+f` then the underlined letter for menus; Ctrl+N asks "Save changes before opening new file?" (y / n).

## 256 colours (works only partly; everything above and the test drawings are in 16)
Tried: `SVGA256.DR_` and `VDDSVGA.38_` from a Windows for Workgroups 3.11 setup folder (`WFWSETUP`, in the work folder of another job, try-3d-home-architect), expanded with `tools/kwaj.py` (KWAJ, needs libmspack); `VGADIB.3G_` from WINSET with `msexpand`. All three into WINDOWS\SYSTEM; SYSTEM.INI: `display.drv=svga256.drv`, `386grabber=vgadib.3gr`, `display=vddsvga.386`, `[svga256.drv]` `resolution=2` `dpi=96`; DOSBox-X `machine=svga_et4000`.
Result: Windows and the program start in 256 colours, no warning, but the Designer's plot background is not repainted (leftovers of earlier windows show through). `machine=svga_paradise` gave a black screen.

## Second round
- `tools/open.sh NAME` opens a drawing (answers No to the save question). The Open box is slow to come up.
- One script per menu: view-menu.sh, edit-menu.sh (both on a drawing "mixed"), slope-menu.sh (saves dig1 and smooth1, ends unsaved), inspectors.sh (needs `cancel.py`: numpy, Pillow), plants.sh (Plant Selector open), howto.sh. They assume the positions above and the first zoom.
- Menu items by pixel: Edit (64,31) Cut 55, Delete 109, Select All 134, Mark 170; View (107,31) 3D 73, Zoom Out 134, Fit 152, Foliage 177, Utilities 195, Tools 213, Labels 231, Shadows 249, Coverage 266; File (23,31) Revert 127, Print Setup 170.
- Slope view: Dig 53,219; Fill 53,266; Smooth 53,314; heights x 102 (+3' 237, -3' 328); Tilt 91,376 / 43,390 / 134,390 / 91,405; Reset 91,440.

## Sandbox
`tools/start.sh` runs DOSBox-X through the workshop's `tools/sandbox --display N $OC_W -- dosbox-x ...`: only the work folder is writable, no real home, no network. Xvfb, xdotool and import run outside on the same display. `tools/stop.sh` stops the sandbox process, which ends DOSBox-X. Tested 29 Dec.
The sandbox ends when its parent does, so start.sh runs it under a waiting `bash -c`; dosbox.pid is that shell.
