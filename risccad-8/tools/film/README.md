# Film tools (RPCEmu, RISC OS 4.02, 1280x1024)
Work folder `W` (also WORK): `rpc4/` and `root/` as in the explore set-up (`notes/how-to.md`), `tools/` (these), `script.txt`, `voice/`.
`rpc4/hostfs/mdf,004` needs a 1280x1024 mode; `start.sh` writes the boot file. Speak each line of `script.txt` into `voice/ID.wav`.
1. Box: `tools/box env W=... SHOP=... bash W/tools/run.sh` boots, opens a blank drawing at 66%, records (`take.py`; `REHEARSE=1` for a dry run with pictures).
2. Host: `W=... python tools/cut.py OUT.mp4` (camera moves, click rings, hurries long quiet stretches).

Things that cost time: the Library window does not list a new symbol in an already open list until *Root*; at 720 lines the Layers and
Area fill windows open with their top off the screen; two clicks close together become a double click (wait over a second);
a window selection also takes lines that only cross the box.
