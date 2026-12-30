# Film tools for Acorn RISC OS programs in RPCEmu

A work folder `W` holds `rpc4/` (the emulator with RISC OS 4.02), `root/` (its Qt libraries), `tools/` (these), `script.txt` and `voice/`.
Add the 960x540 mode below to `rpc4/hostfs/mdf,004`: the screen is then exactly half of 1920x1080.

    startmode
    mode_name:
    x_res:960
    y_res:540
    pixel_rate:42850
    h_timings:96,144,0,960,0,64
    v_timings:4,18,0,540,0,3
    sync_pol:0
    endmode

1. `SHOP=<workshop> tools/voices.sh` on the host speaks `script.txt`.
2. In the box, `SHOP=<workshop> bash W/tools/take.sh` boots afresh, starts the program and records the screen with ffmpeg (`raw.mkv`, `take.json`).
3. On the host, `cut.py OUT.mp4` adds the camera, click rings, the finished drawing at both ends and the voice. It lists overlaps and quiet stretches.

- `start.sh`, `stop.sh [all]`: display (DN, default 366) and one boxed emulator. `setup.sh`: screen mode, `!System`, the program (`APP=`).
- `acorn.py`: pointer and keys in RISC OS screen pixels, at a human pace (`c:` Select, `a:` Adjust, `n:` Menu). Use it for any Acorn film.
- `draw.py`, `take.py`, `cut.py`: this film's drawing, cues and cut. Copy and change them.

Traps: to take two objects, click the upper one, then Adjust the lower. Colour, size and other boxes open round the pointer, so call them from one
parked spot (`PARK`). Typed RGB figures count only after the caret has left the field (Down arrow). RPCEmu ran smoothly enough for a live recording.
