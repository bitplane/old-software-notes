# Running Volumes in the box
Work folder: ~/work/cpc-volumes (Caprice32 kit copied into kit/, vol.cdt). Scripts are in notes/tools/.
- Caprice32: `tools/box timeout 150 bash $W/go.sh` starts a 464, loads the tape (100 s). Then `. env.sh` in the box: `fast Right` (SHIFT+arrow), `slow Right`, `tap space`, `ans 360`. The first SHIFT press after focusing lost its SHIFT: send one spare.
- MAME (much faster, and it records tape): `bash mame/start.sh` then `bash mame/m.sh 'LUA'`; helpers in drive.lua: load_program(), pt(x,y), view(angles or nil, sweep, meridians), light(scale, amb, lamp, "x,y,z", secs), rec(wav), stoprec(), snap(name). Set CX,CY=10,30 before pt after each RUN.
- Tape to files: `tape2cdt.py rec.wav out.cdt outdir`; picture: `scr2png.py IMAGE out.png 80`.
- Never run MAME while typing into Caprice32 on the same display: MAME takes the keys.
