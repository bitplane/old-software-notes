# Film tools (RPCEmu, RISC OS 5, 960x540)
Work folder `W`: `rpc/` and `root/` as in the explore set-up (`notes/tools/setup.sh`), `tools/` (these), `script.txt`, `voice/`.
In `rpc/hostfs/mdf,004` a 960x540 mode (pixel_rate 42850, h 96,144,0,960,0,64, v 4,18,0,540,0,3); the boot task sets it and starts RiscCAD.
1. Host: `W=... SHOP=... tools/voices.sh`.
2. Box: `tools/box env W=... SHOP=... bash W/tools/run.sh` boots, arranges the windows (`boot.sh`), records (`take.py`; `REHEARSE=1` gives a picture per step).
3. Host: `W=... python tools/cut.py OUT.mp4`.
Selecting needs the snap set to None and a click exactly on the line. Area fill only takes a group, and its window first opens off the top.
