# Starting UltraDesign 1.0

The two original disk images booted Workbench with both volumes mounted. Running from the extracted copies on virtual hard drives made repeated starts faster. The working setup used FS-UAE, an emulated A1200 with 8 MiB fast memory, and the workshop Kickstart 3.1 ROM. The display was hidden and the emulator was offline. The copy showed V1.0(44)-F. Starting, drawing, saving and loading required no key in this test.

Mount the first disk's extracted contents as a bootable `UD_Disk1` volume, the second as `UD_Disk2`, and an empty output volume as `Test`. Keep the drawing, fonts, dialogs and other companion files with the two disk trees. In the working copy, the startup sequence runs SetPatch, opens Workbench, sets the stack to 50000, changes to `UD_Disk1:` and starts `UltraDesign`. The original startup and configuration stay with the original media. In the copied `ultradesign.config`, set `DRAWING_DRAWER/Test:` and `LIBRARY_DRAWER/Test:` to keep new files apart from the supplied drawings.

The program runs its `LOAD_DIALOG` command file on startup. To reproduce a fixture, copy its `.uucm` to the output volume, set `LOAD_DIALOG/Test:line-a.uucm` or the matching name in the copied configuration, and start the program. Save As from the drawing screen when the title display has finished. For an interactive run, use the original `LOAD_DIALOG` setting.

The Amiga reset chord is Control plus both Amiga keys. Leave time for startup before loading a saved drawing. Confirm the load by the title bar message and the geometry on the drawing screen.

## CADVerter

Run `CADVerter` with `UD_Disk2:` as the current directory. The first-disk startup can run it in place of UltraDesign by changing the last two lines to `CD UD_Disk2:` and `CADVerter`. The utility has its own copy of `ultradesign.config` on the second disk. Set its drawing, DXF, picture and hatch drawers to the output volume for the file requesters.

The converter can write a DXF even when the drawing is empty. Wait for the file to appear after the requester closes. A failed hatch-library conversion on a plain bracket left a four-byte temporary file. The tile with separate `Boundary` and `Hatch` layers in the `Tile` group wrote a 352-byte hatch library.

## Making drawings from command files (January 2027)

Scripts are in `tools/drawings/`. In a work folder
`~/work/ultradesign` put copies of both disks as `UD_Disk1/` and
`UD_Disk2/`, an empty `Test/`, the scripts in `scripts/`, `drive.py` in
`amiga/`. In `ultradesign.config` set `DRAWING_DRAWER` and `LIBRARY_DRAWER`
to `Test:` and `LOAD_DIALOG` to `Test:boot.uucm`, which holds the unit lines,
the bounds and `save blank.uvw/view`. Run in the box, display 479:
`start.sh draw`, `console.sh` (key **W** opens the console on Workbench),
then `batch.sh b1 LASTNAME`. `gen.py` writes the command files into
`UD_Disk1/Dialog/`. Files saved by name land in `UD_Disk1/`.

- Start the program with `Run >NIL: UltraDesign` then `EndCLI >NIL:`, as
  `start.sh` does. A shell window left behind it prints on every load, and it
  can take the keys meant for the console.
- Drawing-screen shortcuts work after a click in the drawing (left, then right
  to abort the line). Alt is FS-UAE's own modifier: Alt+W turns on warp.
- Loading a drawing drops the library in use; use **Libraries → Use Library**
  again before inserting.
- Insertion Setup switches (X-Flip, Y-Flip) stay on until clicked again.
- FS-UAE does not notice files moved on the host while it runs. A later save
  under the same name leaves only `(ucad-temporary).uvw`. Restart first.
