# Recording the seed-packing room

The take used FloorPlan Plus 2.0 from `FP20.iso`, in a private copy of the workshop Windows for Workgroups 3.11 guest. The Windows VGA driver gives a 640 by 480 screen. The application is maximized. DOSBox-X runs inside `tools/box` and `tools/sandbox`, with no network, on hidden display :1510.

## Guest preparation

1. In the box, put the Windows directory in `~/work/floorplan-plus/c`, the three CD files in `cdd`, and create `c/T` for the exports.
2. Run `session.sh install` in the box. Install to `C:\FP2` and decline the optional Acrobat Reader installation. Run `session.sh restart` to boot straight into FloorPlan Plus.
3. Start with an untitled drawing, a one-foot visible grid with Snap on, a view scale of one inch to eight feet, and **Auto wall dimensioning** and **Display reference distance** checked in Options. Leave the default Wall, Door, Window, Line and text styles. The script displays the status strip, then switches it to help prompts.
4. For PostScript output, set the Apple LaserWriter driver in the guest to the `FILE:` port. In `WIN.INI`, the default device and its matching `[devices]` and `[PrinterPorts]` entries need the same port. The take used the driver that was already installed in the guest.

## Take and cut

- From the host, run `python3 narrate.py WORK` with a writable host working directory. It reads `plan/script.tsv` and writes the narration WAV and timing file. `plan/timing.tsv` records the take's timing in 30 fps frames.
- From the box, run `take.sh`. It records one continuing application-window capture in `raw/take.mkv` and records the timing offset in `raw/clock.tsv`. `FP_REHEARSE=1 FP_NAME=TRYROOM take.sh` runs the same controls without the narrated holds, using a disposable drawing name and saving scene stills.
- After saving, run `exports.sh` from the box with the drawing open. The native drawing is `c/FP2/SEEDROOM.FP2`, and the exports are `c/T/SEEDROOM.*`. Restart, reopen the native drawing, and save the guest-window image for the native preview. Use `session.sh stop` when done.
- From the host, run `python3 cut.py TAKE CLOCK WORK OUTPUT`. Use the raw take and clock from the box and the host work directory with the narration. The cut follows the timed script and uses crops of the same capture for close views.
- Run `previews.sh DATA WORK` on the exported files to recreate their inspection images. The DXF preview uses its emitted entities and preserves the negative Y coordinates. ImageMagick opens the WMF and Ghostscript opens the PostScript.
