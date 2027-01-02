# Running Mini-CAD in the box

Hatari, colour ST, **medium resolution** (`--monitor rgb --tos-res med`), 4 MB, EmuTOS 1.4 US, C: a host folder, `--auto C:\B200.PRG`. The program starts by itself; allow about 10 s. It never writes a file.

```
export N=569 HOLD=0.01                       # display; press length for the + and - buttons
tools/box bash programs/mini-cad-atari/new/notes/tools/start.sh 569
tools/box python3 -B programs/mini-cad-atari/new/notes/tools/mc.py home zylon cls GX=20 GY=20 GZ=10 cubus s:cube
tools/box bash programs/mini-cad-atari/new/notes/tools/stop.sh all
```
(`tools/box` does not pass `export` on: put the lines in a script and run that in the box.) Work folder `~/work/mini-cad-atari` (setting `W`), shots in `run/shots`.

- `tools/mc.py`: buttons by name, values set exactly (`MX=-60`), pictures; waits until the program is ready again, with fast forward (Hatari command fifo `run/cmd`).
- `tools/drive.py`: the mouse and keyboard underneath. Run `home` first. Pictures are 640x400 (the 640x200 screen with lines doubled).
- `tools/readv.py` + `glyphs.json`: reads the nine values off a picture.
- The small square at the bottom left (picture 30,370) is **white when the program waits for a click**, dark while it works.
- A `+`/`-` button repeats while held (about 18 a second at 8 MHz); a scripted press of 0.01 s gives usually one step, sometimes two: `mc.py NAME=value` reads back and corrects.
- The emulator spins at full speed: end every script with `kill -STOP -- -$(cat $W/run/hatari.pid)` and start the next with `kill -CONT`.
