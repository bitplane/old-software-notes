# X-CAD Professional 1.0 (X-CAD 3000): start, drive, stop

FS-UAE, A1200, Kickstart 3.1, 8 MiB fast, NTSC. No dongle, nothing patched. Scripts in `tools/`.

    J=~/work/JOB/amiga      # copy tools/* there
    tools/box timeout 60 bash $J/setup.sh          # once: one folder per disk (run from the workshop folder)
    tools/box timeout 60 bash $J/run.sh 568        # 2D program, drives XCAD3000: and XCAD3000-2: to -5:
    tools/box timeout 170 env XD=568 bash $J/step.sh '@draw line:x 1 15 x 4 16 ' Return shot:a
    tools/box timeout 60 bash $J/stop-all.sh

- `step.sh` continues the emulator, runs `drive.py`, pauses it. Pictures land in `$J/shots/`, 1024x768; the Amiga
  picture is the 960x720 at +32+24. Points given to `drive.py` are points **in that cropped picture**.
- `drive.py`: `@text`, key names, `X,Y,1` click, `down:3` / `up:3` (3D menus), `sleep:N`, `shot:NAME`.
- **3D program:** in your copy of `sys/s/startup-sequence` replace the last line `XCAD.NTSC` by `cd XCAD3000-3:`
  and `xcad3d ntsc colours 8` (what icon `3D_HI-8col-NTSC` does), then `run.sh`. Allow 20 s more.
- Unpacking: `python3 -I adf.py DISK.adf OUTDIR` reads all seven images. Disks 3 and 6 are now whole. Disk 6 has
  four damaged files (`Maths_co-pro/glib.68881`, `XCad-Utils/DXFSETUP`, `HPint_to_SER`, `dynamic.iff`).
- Help: disk 5, `XCdoc/` (plain text, one file per command; `INDEX` gives manual section numbers). It covers 2D only.
