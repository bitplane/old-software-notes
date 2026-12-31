# First CADD 1.0 (Atari ST): how to run it

Hatari (mono ST, 640x400, 4 MB, EmuTOS 1.4 US) in the box, C: a host folder. No clock, key, password or protection.

    tools/box bash programs/first-cadd-atari/new/notes/tools/start.sh        # [desk] = GEM desktop only
    tools/box bash programs/first-cadd-atari/new/notes/tools/d.sh home k:space w:3 t:NAME k:Return w:3 t:Y w:5 s:main
    tools/box bash programs/first-cadd-atari/new/notes/tools/stop.sh all

Work folder `~/work/first-cadd-atari` (inside the box): `c/FCADD` is the installed program and where drawings land, `run/shots` the screenshots. `start.sh` unpacks the zip on the first run (`stx2st.py`, then `mcopy`). Display :138.

## Driving
`drive.py` (through `d.sh`; commands at its top). Positions are Atari screen pixels. Run `home` once after each start.
- Commands: two letters at `ENTER A COMMAND >>>`, no Return (`t:SL w:1`).
- **Exact points:** `p:X,Y` types `MO`, `X,Y`, Return (inches from the origin, bottom left). Works at every point prompt and window corner. Not at Y/N, name or number prompts: there the letters go into the answer.
- At the *command* prompt `p:` only moves the last point; it draws nothing. Mouse clicks there (`c:X,Y`) draw line segments while the pen is down. Type `PU` to lift it.
- One `SL` with two typed points draws one segment. Repeat `SL` for the next.
- Cancel a prompt with `k:Escape` or by BackSpace and re-answering.
- Saving: `SD`, name, Return (.DWG); `SA`, name, Return (.TXT). If the file exists it asks `FILE EXISTS, OVERWRITE OR RENAME (O/R) >>`: answer it, or the next command letters go into it.
- Clear the drawing: `ED`, `Y` (no Return: at Y/N prompts a Return is taken as a point pick).
- Text (`TP`): the first use of each letter loads it from the font; type a letter every 1.2 s or keys get lost.
- After `SA` wait several seconds (more for text or hundreds of objects) before `ED`. `SA` on an empty drawing after `ED` can hang: restart.
- Reopening a set: C: = a second folder holding the finished files; check each by saving it as ASCII again and comparing.

- Menu: `c:600,Y,3` (right button) picks the entry at height Y; a left click there only places a point. A full-page print takes about 3 minutes.
- Desktop only (`start.sh desk`): `d:197,45` opens C:, `d:63,162` FCADD, `c:311,110` full size; CONVDWG.TTP's icon moves as files are added (7 per row, by name).
