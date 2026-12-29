# Running Flexidraw 5.5 in the box (VICE 3.9 x64sc)

Work folder `~/work/flexidraw-c64` (inside the box `~/tmp/oc-...`; set FLEXW to use another).
Put in it: `scripts/` (copy of `tools/` here), `roms/` (four VICE ROMs: kernal-901227-03, basic-901226-01,
chargen-901225-01, dos1541-325302-01+901229-05), `disks/s1.g64`, `s2.g64` (copies of the two zipped G64 sides)
and a data disk (`c1541 -format "fdtest,01" d64 test.d64`). Display 148.

    tools/box bash $W/scripts/start.sh                 # autostarts side 1
    tools/box bash $W/scripts/dv.sh warp w:25 warp     # wait for the System Menu
    tools/box bash $W/scripts/dv.sh k:Return warp w:20 warp              # Draw Picture
    tools/box bash $W/scripts/dv.sh k:Down k:Down k:Down k:Return warp w:25 warp   # Light Pen
    tools/box bash $W/scripts/dv.sh c:361:294 warp w:4 warp              # touch the calibration line
    tools/box bash $W/scripts/quit.sh                  # Alt+Q, never kill after a save

- `drive.sh`: keys, mouse (= light pen) and screenshots. `dv.sh`: same plus C64 coordinates:
  `P:x:y` touch canvas pixel, `M:row` touch menu word (row 0-12), `D:x1:y1:x2:y2` drag.
  C64 pixel (x,y) is screenshot pixel (60+1.875x, 94+2y). Canvas is x 0-271, menu x 272-319.
- `sk.sh KEY`: Shift+KEY. `sk.sh F7` = F8 (filer), `sk.sh Home` = CLR (wipes the page).
- `lib.sh` (source it in the box): `clear_`, `two x1 y1 x2 y2` (cross at point 1, arrow at point 2),
  `save NAME`, `load NAME` through the filer.
- Attach another disk to drive 8: `attach.sh /home/user/tmp/oc-JOB/disks/test.d64` (Alt+8).
- Left-arrow key of the C64 = host End. RUN/STOP = Escape. CLR/HOME = Home. Warp = Alt+W.
- `render_sheet.py OUT.png FILE...` draws saved picture files (PRG with load address) as a sheet.
- Printing to a file: `export EXTRA="-device4 1 -iecdevice4 -pr4drv raw -pr4output text -pr4txtdev 0 -prtxtdev1 $W/print.raw"`
  before start.sh. The stored printer (Set Preferences) must be Commodore 1525/801 for `render_1525.py`.
- Keep each `tools/box` call under 170 s (longer ones get moved to the background). A boot takes about 80 s.
- Longer steps: `run_in_background`, with `tools/box timeout 590`. `tools/quiet.sh` (source it) waits with warp on until the drive is quiet; a timeout inside it leaves warp on. `tools/pp.sh`: pen helpers for Pen Palette.
- A save needs 30 s or more before the next key; `lib.sh` `save` waits less, so add `w:25` and check the disk listing.
- `attach.sh` now types into the dialog's location bar (ctrl+L) and says if the dialog is still open.
