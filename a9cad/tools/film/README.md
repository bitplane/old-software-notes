# Reproduce the A9CAD film

Run the old program only inside the workshop box, with the network-disabled sandbox and display :1540. The box sees the work folder as `~/work/a9cad`; from the host it is under `~/tmp/oldcad-box`. The host workspace `~/work/a9cad` holds the narration and editing intermediates.

1. Run `session.sh display`, then `session.sh setup` inside the box. In the maker installer, dismiss the missing cleanup DLL message, accept the agreement, and finish installation. Run `session.sh start` and maximize the A9CAD window inside the 1152 × 648 Wine desktop. Keep the properties and command panes visible.
2. Rehearse in a fresh drawing with `python3 draft.py all`. The section arguments let you run just one part; each section starts from the previous one's final drawing state.
3. Start a fresh drawing for `record.sh take-01.mkv` in the box. The script records the A9CAD window with the moving pointer while `draft.py --live` follows the narration timing. The Save As scene uses the basename `Bell Rope Guide Plate`.
4. Use View > Regen and Zoom Out to frame the finished plate. In the box, capture `closing-frame.png` with `import -window root` and run `record.sh take-end.mkv closing` for the final pointer moves.
5. On the host, use `narrate.py WORK/narration`. Run `cut.sh WORK CAPTURE CLOSING OPENING OUTPUT.mp4` with the main capture, final capture and finishing screenshot.
6. Save the DXF with File > Save As and export the EMF with File > Export to EMF. Photograph the DWG and DXF reopened in A9CAD with Zoom Extends and Regen. Headless LibreOffice Draw can render the EMF to PNG. Use `verify.py` on the drawing folder.
7. Run `session.sh stop` in the box to end this job's Wine, window manager, and X server. Leave the shared container running.

## Private display box used for this take

The shared Podman image was still running its one-time ownership remap. The job-local `private-box.sh` starts the hidden X server and its automation in a network-disabled box. The old program itself starts with the workshop's `tools/sandbox` in a sibling namespace, with only the socket for :1540 attached. The recording is written to `WORK/box/`. The Wine prefix is in `WORK/wineprefix/`.

Start `private-box.sh display` in a persistent session. Run `private-box.sh setup` in a second session and finish the installer, then run `private-box.sh start` there. Submit display actions as consecutively numbered shell scripts under `WORK/box/commands/`, beginning with `001.sh`. The box runs each script with DISPLAY set to :1540 and writes a matching `.log` and `.status`. Submit scripts by renaming a finished temporary file into place. For an unattended film capture, start `record.sh` in the display worker with `setsid` and all three standard streams redirected.

Exit A9CAD, run `session.sh stop` through the display worker, and detach the socket with `private-box.sh detach`. A fresh private display worker expects an empty command folder.
