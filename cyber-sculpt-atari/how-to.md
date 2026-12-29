# Running Cyber Sculpt 1.0 (Atari ST) here

Everything runs in the box. Display :139 only, work folder `~/work/cyber-sculpt-atari` (inside: `~/tmp/oc-...`).
Scripts are in `notes/tools/`.

    tools/box bash tools/start.sh        # boots straight into the program ("desk" = GEM desktop)
    tools/box bash tools/d.sh home c:287,232 w:6 s:main   # "Reserve stereo buffers?" No
    tools/box bash tools/stop.sh all

- `start.sh` unpacks `original/sculpt.zip` into `$W/c` (the ST's drive C:) on the first run. Hatari, mono ST, 4 MB, EmuTOS 1.4 US.
- `d.sh` (drive.py): `home`, `c:X,Y` click, `m:` move, `g:` drag, `p:` long press (template and path points), `r:` right button,
  `k:` key, `t:` text, `w:` wait, `s:name` screenshot. Positions are ST pixels (640 x 400). Shots in `$W/run/shots`.
  Run `home` once after each start, or the pointer is somewhere else than the script thinks.
- Menus drop when the pointer is over the title: File 87,8; Tools 139,8; Object 199,8.
- Text field in a dialog: click, `w:1`, `k:Escape` (empties it), `w:1`, `t:...`. Without the waits keys are lost.
- Alert boxes: the button with the heavy border answers Return.
- In the save/load file box press Esc before typing a name: it keeps the last one.
- **Selecting in the editors: hold Control** (`kd:Control_L w:1 g:240,120,285,285 w:2 ku:Control_L`). `kd:`/`ku:` hold and release a key,
  `rg:` drags with the right button (both added by the second agent).
- Clicking outside the screen (y > 400) puts the pointer out of step: run `home` again.
- Tools menu rows: 3D Editor 160,27, Spin 160,59 (opens the Spin template editor), Primitives 160,125. In the template editor:
  Load 420,336, Save 534,336.
- Disassembly, if a hidden control must be found: the program is one 68000 .PRG (28-byte header, then 202930 bytes of code);
  `m68k-linux-gnu-objdump -D -b binary -m m68k:68000` on the code. The input routine near offset 0x71a0 holds the Control check.
- The dialogs "Detach Selected Faces" and "Attach objects:" are modal and ignore Escape: click Cancel. Return presses the action.
- After a restart give the start-up box 6-8 s before the next click; a script run through `tools/box timeout` should stay under about 170 s.
