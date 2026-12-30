# Film tools (RPCEmu, RISC OS 4.02, AutoSketch's own 640x480 screen)

Work folder `W`: `rpc4/` and `root/` as in `../../notes/how-to.md`, `tools/` (these), `script.txt`, `voice/`, `shots/`.
`rpc4/hostfs/Yard/` has empty `SKD DXF BAK SLD PLT SPRITE` folders and a copy of the program's `SHX` fonts; `hostfs/GO,feb` does `Dir` there.
`Resources/SketchCfg` holds the answers: mouse, mode 27, white background, HP 7475, plot to file.

1. Host: `W=... SHOP=... tools/voices.sh`.
2. In the box: `W=... SHOP=... bash W/tools/run.sh` (display :383, about 6 minutes).
3. On the host: `W=... python tools/cut.py OUT.mp4`.

- `au.py`: menus, drawing coordinates and typed points for AutoSketch, on top of `acorn.py`.
- The screen grab has **no pointer**, so `acorn.py` logs where it is and `cut.py` draws it.
- The `white` background comes out light grey (192) in this emulator.
