# Vector 1.55 and !VectDemo: how to run them
By Jonathan Marten for 4Mation (the !Help / Read files). **26-bit programs: they need RISC OS 3.x or 4, not RISC OS 5.** On RISC OS 5.30, !Vector 1.55 stops with "Module 'VectorUtil' is not 32-bit compatible" (after "Application may have gone wrong..."). On **RISC OS 4.02** both run.

## Setting up
- As in `programs/procad-plus/new/notes/how-to.md` (RPCEmu 0.9.5 from `programs/3d-editor/setup`, in the box), with a second folder `rpc4/`: same `rpc.cfg` and `cmos.ram`, `roms/riscos` = RISC OS 4.02 ROM (4,194,304 bytes, sha256 73a7adbf8e07...), `hostfs/` without a `!Boot`.
- ROM: archive.org item `RISC-OS-ROM-collection`, file `ROMS.rar`, member `ROMS/1. Major/ROM402` (unpack with `unar`; 7z cannot).
- `original/vector.zip` (Acorn zip: file types are in the extra fields) holds !VectDemo, InfoFiles, KeyStrip, Library. `original/vecdemo155.bin` is a Spark archive (`nspark -x -T`): !Vector, InfoFiles, !System, Read. Put them in `hostfs/Vec/Demo` and `hostfs/Vec/V155`.
- `RPC=rpc4 bash tools/start.sh`. At "Machine startup has not completed successfully: 'File '@.!Boot' not found'" click **Cancel**. Desktop is 640x480.
- For 800x600: copy a monitor file (ProCAD+'s `MonitorDef/Acorn/AKF85_CB`) to `hostfs/mdf,004`; F12, `LoadModeFile HostFS::HostFS.$.mdf`, `WimpMode X800 Y600 C256`, then Return on the empty line.
- F12: `Filer_Run HostFS::HostFS.$.Vec.V155.!System` (sets System$Path), then `Filer_Run ...Vec.V155.!Vector` or `...Vec.Demo.!VectDemo`. One of the two per boot (we restarted between them). Click the icon bar icon for a new drawing.
- The demo's !Help asks for a `!4M Fonts` folder (font Montclair); it is not in our copy.

## Second session (Sonnet, 29 December)
Work folder `~/tmp/oldcad-box/oc-learn-vector-riscos` (copy of `rpc4/` and `root/`), display 188. `tools/start.sh`, wait 30 s, `tools/setup.sh` (1024x768, runs !System and !Vector; `APP=Demo.!VectDemo` for the old one), `tools/stop.sh all`; all in the box. Copies are in `notes/tools`. Both versions can run at once. Toggle-size makes the window fill the screen; tool rows are then at y=104+22k, columns x=142/164. Shift-F12 brings the icon bar in front. Click unfilled shapes exactly on the line.
